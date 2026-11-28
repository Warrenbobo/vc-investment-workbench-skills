#!/usr/bin/env python3
"""Validate a visual-design-template HTML package without third-party dependencies."""
from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

VD_ID = re.compile(r"^VD-\d{3,}$")
URL_RE = re.compile(r"url\(\s*(['\"]?)(.*?)\1\s*\)", re.IGNORECASE)


class TemplateParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.archetypes: list[dict] = []
        self.refs: list[tuple[str, str, str]] = []
        self.external_stylesheets: list[str] = []
        self.external_scripts: list[str] = []
        self.logo_tokens = 0
        self.html_seen = False
        self.title_seen = False
        self._current_archetype = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag.lower() == "html":
            self.html_seen = True
        if tag.lower() == "title":
            self.title_seen = True
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        archetype_id = attrs.get("data-archetype-id")
        if archetype_id:
            item = {
                "id": archetype_id,
                "occurrence_count": attrs.get("data-occurrence-count"),
                "logo_treatment": attrs.get("data-logo-treatment"),
                "tag": tag,
            }
            self.archetypes.append(item)
        if tag.lower() in {"img", "source", "video", "audio", "iframe", "embed", "object"} and attrs.get("src"):
            self.refs.append(("src", attrs["src"], tag))
        if tag.lower() in {"link"} and attrs.get("href"):
            rel = (attrs.get("rel") or "").lower()
            if "stylesheet" in rel:
                self.external_stylesheets.append(attrs["href"])
            self.refs.append(("href", attrs["href"], tag))
        if tag.lower() == "script" and attrs.get("src"):
            self.external_scripts.append(attrs["src"])
            self.refs.append(("src", attrs["src"], tag))
        for attr in ("srcset",):
            if attrs.get(attr):
                # srcset candidates are comma-separated; keep the URL token only.
                for candidate in attrs[attr].split(","):
                    url = candidate.strip().split()[0] if candidate.strip() else ""
                    if url:
                        self.refs.append((attr, url, tag))

    def handle_data(self, data):
        if "[LOGO]" in data:
            self.logo_tokens += data.count("[LOGO]")


def is_remote_or_prohibited(value: str) -> bool:
    value = value.strip()
    if not value or value.startswith("#") or value.startswith("data:"):
        return False
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc:
        return True
    if value.startswith(("/", "\\")):
        return True
    if re.match(r"^[A-Za-z]:", value):
        return True
    return False


def resolve_local_ref(html_dir: Path, value: str):
    value = value.strip()
    if not value or value.startswith("#") or value.startswith("data:"):
        return None, None
    parsed = urlsplit(value)
    raw_path = unquote(parsed.path)
    if not raw_path:
        return None, None
    pure = PurePosixPath(raw_path.replace("\\", "/"))
    if pure.is_absolute() or re.match(r"^[A-Za-z]:", raw_path):
        return None, "absolute path is prohibited"
    target = (html_dir / Path(*pure.parts)).resolve()
    root = html_dir.resolve()
    try:
        target.relative_to(root)
    except ValueError:
        return None, "path escapes the template package root"
    return target, None


def validate(html_path: Path) -> dict:
    errors, warnings = [], []
    if not html_path.exists() or not html_path.is_file():
        return {"status": "FAIL", "errors": [f"HTML file not found: {html_path}"], "warnings": []}
    try:
        raw = html_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raw = html_path.read_text(encoding="utf-8-sig", errors="replace")
        warnings.append("HTML was not clean UTF-8; replacement decoding was used.")

    parser = TemplateParser()
    try:
        parser.feed(raw)
        parser.close()
    except Exception as exc:  # HTMLParser is tolerant, but retain any parser exception.
        errors.append(f"HTML parse error: {exc}")

    if not raw.lstrip().lower().startswith("<!doctype html>"):
        errors.append("Missing HTML5 doctype.")
    if not parser.html_seen:
        errors.append("Missing <html> root element.")
    if "<style" not in raw.lower():
        errors.append("No inline <style> block found.")
    if parser.external_stylesheets:
        errors.append("External stylesheet link(s) found: " + ", ".join(parser.external_stylesheets))
    if parser.external_scripts:
        errors.append("External script source(s) found: " + ", ".join(parser.external_scripts))

    # Find CSS url(...) references in inline styles and style attributes.
    css_refs = [m.group(2).strip() for m in URL_RE.finditer(raw)]
    for ref in css_refs:
        parser.refs.append(("css-url", ref, "style"))

    duplicate_ids = sorted({x for x in parser.ids if parser.ids.count(x) > 1})
    if duplicate_ids:
        errors.append("Duplicate HTML id(s): " + ", ".join(duplicate_ids))

    archetype_ids = [a["id"] for a in parser.archetypes]
    invalid_ids = [x for x in archetype_ids if not VD_ID.match(x)]
    if invalid_ids:
        errors.append("Invalid archetype ID(s); expected VD-NNN: " + ", ".join(invalid_ids))
    duplicate_archetypes = sorted({x for x in archetype_ids if archetype_ids.count(x) > 1})
    if duplicate_archetypes:
        errors.append("Duplicate data-archetype-id value(s): " + ", ".join(duplicate_archetypes))

    for item in parser.archetypes:
        try:
            count = int(item["occurrence_count"])
        except (TypeError, ValueError):
            count = None
        if count is None or count < 2:
            errors.append(f"{item['id']} must declare data-occurrence-count >= 2.")
        if item["logo_treatment"] != "placeholder":
            errors.append(f"{item['id']} must use data-logo-treatment=placeholder in the neutral base.")

    zero_declared = bool(re.search(r"zero_qualifying_archetypes", raw, re.IGNORECASE))
    if not parser.archetypes and not zero_declared:
        errors.append("No archetype canvas found. If zero qualify, explicitly declare zero_qualifying_archetypes in the document metadata.")
    if parser.archetypes and parser.logo_tokens == 0:
        # A deck may legitimately have no logo slot. Warn rather than fail.
        warnings.append("No visible [LOGO] token found; confirm whether the source deck has no logo slot or the placeholder is missing.")

    asset_results = []
    for kind, ref, tag in parser.refs:
        if is_remote_or_prohibited(ref):
            errors.append(f"Prohibited external/absolute reference ({tag} {kind}): {ref}")
            continue
        target, problem = resolve_local_ref(html_path.parent, ref)
        if problem:
            errors.append(f"Invalid asset path ({tag} {kind}) {ref}: {problem}")
        elif target is not None:
            exists = target.exists() and target.is_file()
            asset_results.append({"reference": ref, "exists": exists})
            if not exists:
                errors.append(f"Referenced local asset does not exist: {ref}")

    # Check CSS and HTML for machine-specific paths and common remote dependencies.
    if re.search(r"(?:[A-Za-z]:\\|file://|/mnt/data/|/Users/|/home/)", raw):
        errors.append("Machine-specific absolute path pattern found in HTML.")
    if re.search(r"@import\s+(?:url\()?\s*[\"']?(?:https?:)?//", raw, re.IGNORECASE):
        errors.append("External CSS @import detected.")

    # Inspect text-based local assets (especially SVG) for remote dependencies.
    for item in asset_results:
        target = (html_path.parent / item["reference"]).resolve()
        if target.suffix.lower() not in {".svg", ".css", ".js", ".html", ".xml"}:
            continue
        try:
            asset_text = target.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if re.search(r"(?:href|src)\s*=\s*[\"']\s*(?:https?:)?//", asset_text, re.IGNORECASE) or URL_RE.search(asset_text):
            # url(...) in an SVG may be a local fragment or local file; inspect only remote/absolute values.
            for match in URL_RE.finditer(asset_text):
                ref = match.group(2).strip()
                if is_remote_or_prohibited(ref):
                    errors.append(f"Prohibited external reference inside asset {item['reference']}: {ref}")
            for match in re.finditer(r"(?:href|src)\s*=\s*[\"']([^\"']+)", asset_text, re.IGNORECASE):
                ref = match.group(1).strip()
                if is_remote_or_prohibited(ref):
                    errors.append(f"Prohibited external reference inside asset {item['reference']}: {ref}")

    return {
        "status": "PASS" if not errors else "FAIL",
        "html": str(html_path),
        "archetype_count": len(parser.archetypes),
        "archetype_ids": archetype_ids,
        "asset_reference_count": len(asset_results),
        "errors": errors,
        "warnings": warnings,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("html", type=Path, help="Path to visual_design_template.html")
    ap.add_argument("--json", dest="json_path", type=Path, help="Optional JSON report path")
    args = ap.parse_args()
    result = validate(args.html)
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    print(rendered)
    if args.json_path:
        args.json_path.write_text(rendered + "\n", encoding="utf-8")
    sys.exit(0 if result["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
