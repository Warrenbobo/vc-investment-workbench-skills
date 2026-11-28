#!/usr/bin/env python3
"""Mandatory finalizer for a frontend-slides-rendered single-HTML deck.

It validates the canonical spec state, exact installed viewport-base.css inclusion,
slide identity/count, local assets and common network-resource hazards. It never writes
or edits investment content.
"""
from __future__ import annotations
import argparse
import html as html_lib
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile

from single_html_common import (
    IMAGE_SUFFIXES,
    external_resource_issues,
    find_slides,
    replace_slide_identities,
    sha256_bytes,
    slide_content_sha256,
    validate_local_assets,
    viewport_css_exact_issue,
)


def require_design_spec(path: Path, pagination_design_doc: Path | None = None) -> tuple[dict, bytes, str, str]:
    raw = path.read_bytes()
    obj = json.loads(raw)
    if not isinstance(obj, dict):
        raise ValueError("Canonical design spec must be a JSON object")
    version = obj.get("spec_version") or obj.get("approved_spec_version")
    if not version:
        raise ValueError("Missing spec_version")
    approval = obj.get("approval", {})
    if not isinstance(approval, dict):
        raise ValueError("approval must be an object")
    status = approval.get("status")
    if status == "approved":
        if not approval.get("approved_by") or not approval.get("approved_at"):
            raise ValueError("Approved state requires explicit approved_by and approved_at")
        design = obj.get("pagination_design")
        if not isinstance(design, dict) or not design.get("version") or not design.get("sha256"):
            raise ValueError("Approved state requires Pagination Design Document version and SHA-256")
        if pagination_design_doc is None or not pagination_design_doc.is_file():
            raise ValueError("Approved state requires --pagination-design-doc with the exact approved Markdown document")
        actual_design_hash = sha256_bytes(pagination_design_doc.read_bytes())
        if actual_design_hash != design["sha256"]:
            raise ValueError("Pagination Design Document SHA-256 differs from the canonical spec")
    elif status == "explicitly_skipped":
        if not approval.get("skipped_by") or not approval.get("skipped_at") or not approval.get("explicit_user_instruction"):
            raise ValueError("Explicitly skipped state requires skipped_by, skipped_at and exact explicit_user_instruction")
        if approval.get("skipped_scope") != "pagination_design_document_and_user_review":
            raise ValueError("Explicitly skipped state must declare the pagination-design/user-review waiver scope")
        if obj.get("pagination_design") not in (None, {}):
            raise ValueError("Explicitly skipped state must not claim an approved Pagination Design Document")
    else:
        raise ValueError("Rendering requires approval.status 'approved' or 'explicitly_skipped'; pending/draft is blocked")

    slides = obj.get("slides")
    if not isinstance(slides, list) or not slides:
        raise ValueError("Canonical design spec must have a non-empty slides list")
    ids = []
    for position, slide in enumerate(slides, 1):
        if not isinstance(slide, dict) or not re.fullmatch(r"SL-\d{3,}", str(slide.get("slide_id", ""))):
            raise ValueError(f"Bad slide_id at position {position}")
        if slide.get("position") != position:
            raise ValueError(f"Slide position must be sequential starting at 1: position {position}")
        ids.append(slide["slide_id"])
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate canonical slide IDs")
    return obj, raw, str(version), status


def _embed_metadata(html: str, version: str, digest: str, status: str, slide_count: int,
                    slide_digest: str, css_digest: str, design: dict | None) -> str:
    if re.search(r"</head\s*>", html, re.I) is None:
        raise ValueError("Rendered HTML has no closing </head> tag")
    names = (
        "ic-deck-spec-version", "ic-deck-spec-sha256", "ic-deck-spec-status",
        "ic-deck-slide-count", "ic-deck-rendered-slide-content-sha256",
        "ic-deck-viewport-base-css-sha256", "ic-deck-pagination-design-version",
        "ic-deck-pagination-design-sha256", "ic-deck-approved-spec-version",
        "ic-deck-approved-spec-sha256",
    )
    for name in names:
        html = re.sub(r"<meta\b(?=[^>]*\bname\s*=\s*(['\"])" + re.escape(name) + r"\1)[^>]*>\s*", "", html, flags=re.I | re.S)
    metadata = [
        f'<meta name="ic-deck-spec-version" content="{html_lib.escape(version, quote=True)}">',
        f'<meta name="ic-deck-spec-sha256" content="{digest}">',
        f'<meta name="ic-deck-spec-status" content="{status}">',
        f'<meta name="ic-deck-slide-count" content="{slide_count}">',
        f'<meta name="ic-deck-rendered-slide-content-sha256" content="{slide_digest}">',
        f'<meta name="ic-deck-viewport-base-css-sha256" content="{css_digest}">',
    ]
    if status == "approved":
        metadata.extend([
            f'<meta name="ic-deck-pagination-design-version" content="{html_lib.escape(str(design["version"]), quote=True)}">',
            f'<meta name="ic-deck-pagination-design-sha256" content="{design["sha256"]}">',
            # Compatibility aliases are truthful only for an approved design.
            f'<meta name="ic-deck-approved-spec-version" content="{html_lib.escape(version, quote=True)}">',
            f'<meta name="ic-deck-approved-spec-sha256" content="{digest}">',
        ])
    return re.sub(r"</head\s*>", "\n".join(metadata) + "\n</head>", html, count=1, flags=re.I)


def _copy_images(source_assets: Path, destination_assets: Path) -> None:
    if not source_assets.is_dir():
        raise ValueError(f"Assets directory is not a directory: {source_assets}")
    for source in sorted(source_assets.rglob("*")):
        if source.is_symlink():
            raise ValueError(f"Symlinks are not allowed in assets: {source}")
        if source.is_dir():
            continue
        if source.suffix.lower() not in IMAGE_SUFFIXES:
            raise ValueError(f"Only image files may be outside the single HTML code file: {source}")
        relative = source.relative_to(source_assets)
        destination = destination_assets / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)


def finalize(rendered_html: Path, design_spec: Path, output_dir: Path,
             viewport_css_path: Path, pagination_design_doc: Path | None = None,
             assets_dir: Path | None = None) -> Path:
    spec, raw_spec, version, status = require_design_spec(design_spec, pagination_design_doc)
    if not rendered_html.is_file() or rendered_html.suffix.lower() not in (".html", ".htm"):
        raise ValueError("--html must point to an existing rendered HTML file")
    html = rendered_html.read_text(encoding="utf-8")
    css_issue = viewport_css_exact_issue(html, viewport_css_path)
    if css_issue:
        raise ValueError(css_issue)
    issues = external_resource_issues(html)
    if issues:
        raise ValueError("Rendered HTML violates the default local/confidential presentation policy:\\n" + "\\n".join(issues))
    master = replace_slide_identities(html, spec["slides"])
    slide_digest = slide_content_sha256(master)
    css_digest = sha256_bytes(viewport_css_path.read_bytes())
    master = _embed_metadata(master, version, sha256_bytes(raw_spec), status, len(spec["slides"]),
                             slide_digest, css_digest, spec.get("pagination_design"))
    issues = external_resource_issues(master)
    if issues:
        raise ValueError("Final HTML is not self-contained/local-safe:\\n" + "\\n".join(issues))

    if output_dir.exists():
        raise FileExistsError(f"Refusing to overwrite existing output directory: {output_dir}")
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    selected_assets = assets_dir
    if selected_assets is None:
        candidate = rendered_html.parent / "assets"
        if candidate.is_dir():
            selected_assets = candidate

    with tempfile.TemporaryDirectory(prefix="ic-deck-single-html-", dir=output_dir.parent) as temp:
        root = Path(temp) / "presentation"
        root.mkdir()
        (root / "presentation.html").write_text(master, encoding="utf-8")
        if selected_assets is not None:
            _copy_images(selected_assets, root / "assets")
        errors = validate_local_assets(master, root)
        if errors:
            raise ValueError("Missing or invalid local assets:\\n" + "\\n".join(errors))
        if len(list(root.glob("*.html"))) != 1:
            raise ValueError("Final project must contain exactly one HTML file")
        root.rename(output_dir)
    return output_dir / "presentation.html"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", required=True, type=Path, help="Single HTML output from the installed frontend-slides skill")
    parser.add_argument("--design-spec", "--approved-spec", dest="design_spec", required=True, type=Path, help="Canonical slide design spec JSON")
    parser.add_argument("--viewport-base-css", required=True, type=Path, help="Exact current frontend-slides/viewport-base.css source")
    parser.add_argument("--pagination-design-doc", type=Path, help="Exact approved Pagination Design Document Markdown; required for approved state")
    parser.add_argument("--output-dir", required=True, type=Path, help="New output directory; must not exist")
    parser.add_argument("--assets-dir", type=Path, help="Optional image-only assets directory corresponding to assets/ references")
    args = parser.parse_args()
    try:
        result = finalize(args.html, args.design_spec, args.output_dir, args.viewport_base_css,
                          args.pagination_design_doc, args.assets_dir)
    except (ValueError, FileNotFoundError, FileExistsError, OSError, json.JSONDecodeError) as exc:
        print("ERROR: " + str(exc), file=sys.stderr)
        return 1
    print(f"Created single-HTML presentation: {result}")
    print("Finalizer verified spec state, exact viewport CSS, slide IDs/count, resources and assets.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
