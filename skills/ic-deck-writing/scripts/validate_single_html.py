#!/usr/bin/env python3
"""Mandatory static validation for a frontend-slides-compatible single-HTML deck."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys

from single_html_common import (
    external_resource_issues,
    find_slides,
    meta_value,
    sha256_bytes,
    slide_content_sha256,
    validate_local_assets,
    viewport_css_exact_issue,
)
from assemble_single_html import require_design_spec


def validate(project_dir: Path, design_spec_path: Path, viewport_css_path: Path,
             pagination_design_doc: Path | None = None) -> list[str]:
    errors: list[str] = []
    if not project_dir.is_dir():
        return [f"Presentation directory does not exist: {project_dir}"]
    html_file = project_dir / "presentation.html"
    if not html_file.is_file():
        return ["Missing presentation.html"]
    allowed_root = {"presentation.html", "assets"}
    unexpected = sorted(item.name for item in project_dir.iterdir() if item.name not in allowed_root)
    if unexpected:
        errors.append("Single-file layout has unexpected root entries: " + ", ".join(unexpected))
    html_files = list(project_dir.rglob("*.html"))
    if set(html_files) != {html_file}:
        errors.append("Final project must contain exactly one HTML file (presentation.html)")
    for ext in ("*.css", "*.js", "*.mjs"):
        found = list(project_dir.rglob(ext))
        if found:
            errors.append("Code must be inline in presentation.html; found sidecar code files: " + ", ".join(str(x.relative_to(project_dir)) for x in found))

    try:
        html = html_file.read_text(encoding="utf-8")
        slides = find_slides(html)
    except (OSError, UnicodeError, ValueError) as exc:
        return errors + [f"Cannot parse presentation HTML: {exc}"]

    errors.extend("Resource policy: " + issue for issue in external_resource_issues(html))
    errors.extend(validate_local_assets(html, project_dir))
    css_issue = viewport_css_exact_issue(html, viewport_css_path)
    if css_issue:
        errors.append(css_issue)

    ids = [slide.source_id for slide in slides]
    if any(not slide_id for slide_id in ids):
        errors.append("Every .slide must have a stable data-slide-id")
    if len(set(ids)) != len(ids):
        errors.append("Duplicate data-slide-id values")

    version = meta_value(html, "ic-deck-spec-version")
    digest = meta_value(html, "ic-deck-spec-sha256")
    status = meta_value(html, "ic-deck-spec-status")
    slide_count = meta_value(html, "ic-deck-slide-count")
    content_digest = meta_value(html, "ic-deck-rendered-slide-content-sha256")
    css_digest = meta_value(html, "ic-deck-viewport-base-css-sha256")
    if not all((version, digest, status, slide_count, content_digest, css_digest)):
        errors.append("Missing canonical spec metadata (version/hash/status/slide-count/content-fingerprint/viewport-CSS-hash)")
    else:
        if status not in {"approved", "explicitly_skipped"}:
            errors.append("Embedded spec status must be approved or explicitly_skipped")
        if not slide_count.isdigit() or int(slide_count) != len(slides):
            errors.append("Embedded slide-count metadata differs from actual .slide count")
        if content_digest != slide_content_sha256(html):
            errors.append("Rendered slide-content fingerprint differs from embedded metadata (possible manual edit)")
        try:
            if css_digest != sha256_bytes(viewport_css_path.read_bytes()):
                errors.append("Embedded viewport-base.css SHA-256 differs from installed source")
        except OSError as exc:
            errors.append(f"Cannot hash installed viewport-base.css: {exc}")

    lowered = html.lower()
    for marker, description in (
        ("deck-viewport", "viewport wrapper"),
        ("deck-stage", "fixed presentation stage"),
        ("1920", "1920px stage width"),
        ("1080", "1080px stage height"),
        ("prefers-reduced-motion", "reduced-motion support"),
        (".active", "active-slide state"),
        (".visible", "visible-slide state"),
    ):
        if marker not in lowered:
            errors.append(f"Missing frontend-slides feature marker: {description} ({marker})")
    if "<style" not in lowered:
        errors.append("CSS must be inline in a <style> block")
    if "<script" not in lowered:
        errors.append("Presentation controller must be inline in a <script> block")

    try:
        spec, raw_spec, spec_version, spec_status = require_design_spec(design_spec_path, pagination_design_doc)
        if version != spec_version:
            errors.append("Embedded spec version does not match supplied canonical spec")
        if digest != sha256_bytes(raw_spec):
            errors.append("Embedded spec SHA-256 does not match supplied canonical spec")
        if status != spec_status:
            errors.append("Embedded spec status does not match canonical spec approval state")
        expected_ids = [item["slide_id"] for item in spec["slides"]]
        if ids != expected_ids:
            errors.append("Rendered slide IDs/order differ from canonical spec")
        if len(slides) != len(spec["slides"]):
            errors.append("Rendered slide count differs from canonical spec")
        legacy_version = meta_value(html, "ic-deck-approved-spec-version")
        legacy_digest = meta_value(html, "ic-deck-approved-spec-sha256")
        if spec_status == "approved":
            if legacy_version != spec_version or legacy_digest != sha256_bytes(raw_spec):
                errors.append("Approved spec legacy metadata aliases are missing or inconsistent")
            design = spec["pagination_design"]
            if meta_value(html, "ic-deck-pagination-design-version") != design["version"]:
                errors.append("Embedded Pagination Design Document version is missing or inconsistent")
            if meta_value(html, "ic-deck-pagination-design-sha256") != design["sha256"]:
                errors.append("Embedded Pagination Design Document SHA-256 is missing or inconsistent")
        else:
            if legacy_version or legacy_digest:
                errors.append("Explicitly skipped spec must not carry approved-spec legacy aliases")
            if meta_value(html, "ic-deck-pagination-design-version") or meta_value(html, "ic-deck-pagination-design-sha256"):
                errors.append("Explicitly skipped spec must not claim an approved Pagination Design Document")
    except (OSError, UnicodeError, ValueError, json.JSONDecodeError, KeyError, TypeError) as exc:
        errors.append(f"Cannot validate against canonical design spec: {exc}")

    assets_dir = project_dir / "assets"
    if assets_dir.exists():
        if not assets_dir.is_dir():
            errors.append("assets must be a directory containing images only")
        else:
            for path in assets_dir.rglob("*"):
                if path.is_symlink():
                    errors.append(f"Asset symlink is not permitted: {path.relative_to(project_dir)}")
                elif path.is_file() and path.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".avif"}:
                    errors.append(f"Only image assets may be outside presentation.html: {path.relative_to(project_dir)}")
    return sorted(set(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_dir", type=Path, help="Directory containing presentation.html and optional assets/")
    parser.add_argument("--design-spec", "--approved-spec", dest="design_spec", required=True, type=Path, help="Canonical slide design spec JSON")
    parser.add_argument("--viewport-base-css", required=True, type=Path, help="Exact current frontend-slides/viewport-base.css source")
    parser.add_argument("--pagination-design-doc", type=Path, help="Exact approved Pagination Design Document Markdown; required for approved state")
    args = parser.parse_args()
    errors = validate(args.project_dir, args.design_spec, args.viewport_base_css, args.pagination_design_doc)
    if errors:
        for issue in errors:
            print("FAIL:", issue)
        return 1
    print("PASS: single HTML layout, truthful spec state, exact viewport CSS, slide IDs, local assets and static resource checks")
    print("NOTE: This does not prove factual correctness or replace browser screenshot QA.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
