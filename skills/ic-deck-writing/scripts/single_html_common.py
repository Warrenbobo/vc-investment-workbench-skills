"""Helpers for validating frontend-slides-compatible single-HTML presentations.

Uses only Python's standard library. This module does not author slide content or design.
"""
from __future__ import annotations

import hashlib
from html.parser import HTMLParser
from dataclasses import dataclass
from pathlib import Path
from typing import List
from urllib.parse import unquote, urlsplit
import re

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(value: str) -> str:
    return sha256_bytes(value.encode("utf-8"))


@dataclass(frozen=True)
class Slide:
    start: int
    end: int
    start_tag_end: int
    tag: str
    source_id: str | None


class SlideScanner(HTMLParser):
    def __init__(self, content: str):
        super().__init__(convert_charrefs=False)
        self.content = content
        self.line_starts = [0]
        for match in re.finditer("\\n", content):
            self.line_starts.append(match.end())
        self.stack: list[tuple[str, int, int, bool, str | None]] = []
        self.slides: list[Slide] = []

    def _at(self) -> int:
        line, col = self.getpos()
        return self.line_starts[line - 1] + col

    def handle_starttag(self, tag, attrs):
        start = self._at()
        end = start + len(self.get_starttag_text() or "")
        attributes = dict(attrs)
        is_slide = "slide" in (attributes.get("class") or "").split()
        if tag not in VOID:
            self.stack.append((tag, start, end, is_slide, attributes.get("data-slide-id")))

    def handle_startendtag(self, tag, attrs):
        return

    def handle_endtag(self, tag):
        idx = next((i for i in range(len(self.stack) - 1, -1, -1) if self.stack[i][0] == tag), None)
        if idx is None:
            return
        entry = self.stack[idx]
        self.stack = self.stack[:idx]
        if entry[3]:
            close_start = self._at()
            close_end = self.content.find(">", close_start)
            if close_end < 0:
                raise ValueError("Unclosed .slide end tag")
            self.slides.append(Slide(entry[1], close_end + 1, entry[2], tag, entry[4]))


def find_slides(html: str) -> List[Slide]:
    scanner = SlideScanner(html)
    scanner.feed(html)
    scanner.close()
    slides = sorted(scanner.slides, key=lambda slide: slide.start)
    if not slides:
        raise ValueError("No elements with CSS class 'slide' found")
    for first, second in zip(slides, slides[1:]):
        if first.end > second.start:
            raise ValueError("Nested/overlapping .slide elements cannot be validated safely")
    return slides


def slide_content_sha256(html: str) -> str:
    """Hash the serialized .slide fragments in order for accidental-edit detection."""
    slides = find_slides(html)
    return sha256_text("\n".join(html[slide.start:slide.end] for slide in slides))


def set_slide_identity(fragment: str, slide_id: str) -> str:
    """Add a stable ID without changing slide content or visual classes."""
    match = re.match(r"(<[a-zA-Z][\w:-]*\b)([^>]*)(>)", fragment, flags=re.S)
    if not match:
        raise ValueError("Slide fragment lacks an opening tag")
    start, attrs, end = match.groups()
    id_match = re.search(r'\bdata-slide-id\s*=\s*(["\'])(.*?)\1', attrs, flags=re.S)
    if id_match and id_match.group(2) != slide_id:
        raise ValueError(f"Rendered slide ID {id_match.group(2)!r} conflicts with approved ID {slide_id!r}")
    if not id_match:
        attrs += ' data-slide-id="' + slide_id + '"'
    return start + attrs + end + fragment[match.end():]


def replace_slide_identities(html: str, slide_specs: list[dict]) -> str:
    detected = find_slides(html)
    if len(detected) != len(slide_specs):
        raise ValueError(f"Renderer output has {len(detected)} slides; approved spec has {len(slide_specs)}")
    parts = []
    previous = 0
    for found, desc in zip(detected, slide_specs):
        parts.append(html[previous:found.start])
        parts.append(set_slide_identity(html[found.start:found.end], desc["slide_id"]))
        previous = found.end
    parts.append(html[previous:])
    result = "".join(parts)
    verified = find_slides(result)
    if any(slide.source_id != spec["slide_id"] for slide, spec in zip(verified, slide_specs)):
        raise ValueError("Could not attach approved stable slide IDs")
    return result


def external_resource_issues(html: str) -> list[str]:
    """Flag network-dependent code/resources and common egress mechanisms.

    Local image paths under assets/ and data URIs are permitted. This is a static
    heuristic, not a proof that arbitrary JavaScript cannot access the network.
    """
    issues: list[str] = []

    def remote(value: str) -> bool:
        value = value.strip().strip("\"'")
        return value.startswith(("http://", "https://", "//", "file:", "ftp:"))

    class ResourceScanner(HTMLParser):
        def handle_starttag(self, tag, attrs):
            attr = dict(attrs)
            if tag == "script" and attr.get("src") and not attr["src"].startswith("data:"):
                issues.append(f"External script must be inline: {attr['src'][:120]}")
            if tag in ("iframe", "embed", "object", "video", "audio", "source"):
                for key in ("src", "data", "poster"):
                    value = attr.get(key)
                    if value and not value.startswith("data:"):
                        issues.append(f"External/non-image media element <{tag}> {key}: {value[:120]}")
            if tag == "img":
                value = attr.get("src")
                if value and remote(value):
                    issues.append(f"Remote image is not permitted: {value[:120]}")
                srcset = attr.get("srcset", "")
                for entry in srcset.split(","):
                    candidate = entry.strip().split(" ")[0] if entry.strip() else ""
                    if candidate and remote(candidate):
                        issues.append(f"Remote srcset image is not permitted: {candidate[:120]}")
            if tag == "link":
                rel = (attr.get("rel") or "").lower()
                href = attr.get("href")
                if rel in ("stylesheet", "preload", "modulepreload", "preconnect", "dns-prefetch", "icon") and href and not href.startswith("data:"):
                    issues.append(f"Stylesheet/font/preload/icon link must be inline or embedded: {href[:120]}")
            if tag == "meta" and (attr.get("http-equiv") or "").lower() == "refresh":
                issues.append("HTML meta refresh is not permitted")
            if tag == "form":
                issues.append("HTML forms are not permitted in the final presentation")

    ResourceScanner().feed(html)

    for match in re.finditer(r"url\(\s*([\"']?)([^\"')]+)\1\s*\)", html, re.I):
        value = match.group(2).strip()
        if remote(value):
            issues.append("Remote CSS url() is not permitted: " + value[:120])
    if re.search(r"@import\s+(?:url\s*\()?\s*[\"']?(?!data:)", html, re.I):
        issues.append("CSS @import must be embedded or removed")

    for label, pattern in (
        ("fetch", r"\bfetch\s*\("),
        ("XMLHttpRequest", r"\bXMLHttpRequest\b"),
        ("WebSocket/EventSource", r"\b(?:WebSocket|EventSource)\s*\("),
        ("sendBeacon", r"\bsendBeacon\s*\("),
        ("service worker", r"\bserviceWorker\s*\."),
        ("dynamic script loading", r"\bcreateElement\s*\(\s*['\"]script['\"]"),
        ("scripted image beacon", r"\bnew\s+Image\s*\("),
        ("importScripts", r"\bimportScripts\s*\("),
    ):
        if re.search(pattern, html, re.I):
            issues.append(f"Potential network-capable JavaScript: {label}")
    return sorted(set(issues))


def local_asset_references(html: str) -> list[str]:
    """Return non-data, non-anchor local image/CSS URL references."""
    refs: set[str] = set()

    class AssetScanner(HTMLParser):
        def handle_starttag(self, tag, attrs):
            attr = dict(attrs)
            if tag == "img" and attr.get("src"):
                refs.add(attr["src"])
            if tag == "img" and attr.get("srcset"):
                for entry in attr["srcset"].split(","):
                    candidate = entry.strip().split(" ")[0] if entry.strip() else ""
                    if candidate:
                        refs.add(candidate)

    AssetScanner().feed(html)
    for match in re.finditer(r"url\(\s*([\"']?)([^\"')]+)\1\s*\)", html, re.I):
        refs.add(match.group(2).strip())

    result = []
    for value in refs:
        value = value.strip().strip("\"'")
        if not value or value.startswith(("data:", "#")):
            continue
        parts = urlsplit(value)
        if parts.scheme or parts.netloc:
            continue  # remote dependencies are reported by external_resource_issues
        path = unquote(parts.path)
        if path:
            result.append(path)
    return sorted(set(result))


def validate_local_assets(html: str, project_root: Path) -> list[str]:
    errors: list[str] = []
    root = project_root.resolve()
    for raw in local_asset_references(html):
        path = Path(raw)
        if path.is_absolute() or ".." in path.parts or not raw.startswith("assets/"):
            errors.append(f"Local visual asset must use a safe assets/ relative path: {raw}")
            continue
        target = (root / path).resolve()
        try:
            target.relative_to(root)
        except ValueError:
            errors.append(f"Asset path escapes presentation folder: {raw}")
            continue
        if not target.is_file():
            errors.append(f"Referenced local asset is missing: {raw}")
        elif target.suffix.lower() not in IMAGE_SUFFIXES:
            errors.append(f"Only image files may be external to the single HTML code file: {raw}")
        elif target.is_symlink():
            errors.append(f"Asset symlink is not permitted: {raw}")
    return errors


def meta_value(html: str, name: str) -> str | None:
    pattern = r'<meta\b(?=[^>]*\bname\s*=\s*(["\'])' + re.escape(name) + r'\1)[^>]*\bcontent\s*=\s*(["\'])(.*?)\2[^>]*>'
    match = re.search(pattern, html, re.I | re.S)
    return match.group(3) if match else None


def viewport_css_exact_issue(html: str, viewport_css_path: Path) -> str | None:
    """Require the exact, unnormalized source CSS string inside one inline style block."""
    try:
        required_css = viewport_css_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return f"Cannot read installed viewport-base.css: {exc}"
    if not required_css:
        return "Installed viewport-base.css is empty"
    style_blocks = re.findall(r"<style\b[^>]*>(.*?)</style\s*>", html, flags=re.I | re.S)
    if not any(required_css in block for block in style_blocks):
        return "The exact full installed viewport-base.css text is not present verbatim in any inline <style> block"
    return None
