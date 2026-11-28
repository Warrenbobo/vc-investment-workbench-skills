#!/usr/bin/env python3
"""Validate the completeness and integrity of an IC Deck source visual-asset manifest.

The manifest is an ingestion-stage artifact, not part of the final presentation package.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys

REQUIRED_METHODS = {"native_object_extraction", "page_render_visual_review"}
MARKDOWN_CONVERSION_METHODS = {"mineru", "pymupdf", "ocr", "other_parser"}
PAGE_REVIEW_STATES = {"reviewed"}
ASSET_REVIEW_STATES = {"reviewed", "unreadable_after_review"}
DISPOSITIONS = {"use_as_is", "recreate_from_source", "not_used", "needs_review"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".tif", ".tiff", ".bmp"}
REQUIRED_ASSET_FIELDS = {
    "image_id", "pdf_page", "object_index", "asset_path", "asset_type",
    "description", "review_status", "disposition"
}

class CatalogError(ValueError):
    pass

def _require(condition: bool, message: str) -> None:
    if not condition:
        raise CatalogError(message)

def validate_manifest(data: dict, root: Path | None = None) -> list[str]:
    _require(isinstance(data, dict), "manifest root must be a JSON object")
    required = ("schema_version", "source_id", "source_version", "source_page_count",
                "visual_inventory_complete", "inventory_methods", "pages", "assets")
    missing = [k for k in required if k not in data]
    _require(not missing, "missing manifest fields: " + ", ".join(missing))
    _require(data["visual_inventory_complete"] is True,
             "visual_inventory_complete must be true; text-only or partial inventory is not complete")
    page_count = data["source_page_count"]
    _require(isinstance(page_count, int) and not isinstance(page_count, bool) and page_count >= 1,
             "source_page_count must be a positive integer")
    methods = data["inventory_methods"]
    _require(isinstance(methods, list), "inventory_methods must be a list")
    missing_methods = sorted(REQUIRED_METHODS - set(methods))
    _require(not missing_methods, "required inventory methods missing: " + ", ".join(missing_methods))
    _require(bool(set(methods) & MARKDOWN_CONVERSION_METHODS),
             "no Markdown-conversion method recorded (one of: "
             + ", ".join(sorted(MARKDOWN_CONVERSION_METHODS)) + ")")

    pages = data["pages"]
    assets = data["assets"]
    _require(isinstance(pages, list), "pages must be a list")
    _require(isinstance(assets, list), "assets must be a list")
    _require(len(pages) == page_count,
             f"pages must contain exactly one row per source page ({page_count}); found {len(pages)}")

    page_map: dict[int, dict] = {}
    ids_in_pages: list[str] = []
    for row in pages:
        _require(isinstance(row, dict), "each pages entry must be an object")
        for k in ("pdf_page", "visual_items_detected", "asset_ids", "review_status"):
            _require(k in row, f"page entry missing field: {k}")
        n = row["pdf_page"]
        _require(isinstance(n, int) and not isinstance(n, bool) and 1 <= n <= page_count,
                 f"invalid pdf_page in page inventory: {n}")
        _require(n not in page_map, f"duplicate page inventory row: {n}")
        _require(row["review_status"] in PAGE_REVIEW_STATES,
                 f"PDF page {n} has not completed visual review")
        count = row["visual_items_detected"]
        _require(isinstance(count, int) and not isinstance(count, bool) and count >= 0,
                 f"PDF page {n} visual_items_detected must be a non-negative integer")
        page_ids = row["asset_ids"]
        _require(isinstance(page_ids, list), f"PDF page {n} asset_ids must be a list (use [] for zero visuals)")
        _require(len(page_ids) == count,
                 f"PDF page {n} count mismatch: detected {count}, registered {len(page_ids)} IDs")
        for image_id in page_ids:
            _require(isinstance(image_id, str) and re.fullmatch(r"IMG-\d{3,}", image_id) is not None,
                     f"invalid image ID on PDF page {n}: {image_id!r}")
            ids_in_pages.append(image_id)
        page_map[n] = row
    _require(sorted(page_map) == list(range(1, page_count + 1)),
             "page inventory must cover every PDF page from 1 through source_page_count, including zero-visual pages")
    _require(len(ids_in_pages) == len(set(ids_in_pages)),
             "an image ID is registered more than once; assign one ID per visual placement")

    asset_map: dict[str, dict] = {}
    for asset in assets:
        _require(isinstance(asset, dict), "each assets entry must be an object")
        missing_asset = sorted(REQUIRED_ASSET_FIELDS - set(asset))
        _require(not missing_asset, "asset entry missing fields: " + ", ".join(missing_asset))
        image_id = asset["image_id"]
        _require(isinstance(image_id, str) and re.fullmatch(r"IMG-\d{3,}", image_id) is not None,
                 f"invalid image_id: {image_id!r}")
        _require(image_id not in asset_map, f"duplicate asset entry: {image_id}")
        _require(asset["review_status"] in ASSET_REVIEW_STATES,
                 f"{image_id} has not completed individual vision review")
        _require(asset["disposition"] in DISPOSITIONS,
                 f"{image_id} has invalid disposition: {asset['disposition']!r}")
        if asset["disposition"] == "needs_review":
            _require(asset["review_status"] == "unreadable_after_review",
                     f"{image_id} needs_review blocks completion unless explicitly recorded unreadable_after_review")
        if asset["review_status"] == "unreadable_after_review":
            limitations = asset.get("limitations") or asset.get("review_notes")
            _require(bool(limitations), f"{image_id} unreadable_after_review requires a reason/limitation")
        if asset["disposition"] == "not_used":
            _require(bool(asset.get("disposition_reason")) or bool(asset.get("limitations")),
                     f"{image_id} disposition=not_used requires disposition_reason or limitations")
        page_no = asset["pdf_page"]
        _require(isinstance(page_no, int) and page_no in page_map,
                 f"{image_id} references an invalid or unlisted PDF page: {page_no!r}")
        for text_field in ("object_index", "asset_type", "description"):
            _require(isinstance(asset[text_field], str) and asset[text_field].strip(),
                     f"{image_id} {text_field} must be non-empty")
        path = asset["asset_path"]
        _require(isinstance(path, str) and path.strip(), f"{image_id} asset_path must be a non-empty relative path")
        rel = PurePosixPath(path.replace("\\", "/"))
        _require(not rel.is_absolute() and ".." not in rel.parts,
                 f"{image_id} asset_path must be a safe relative path: {path}")
        _require(rel.suffix.lower() in IMAGE_SUFFIXES,
                 f"{image_id} asset_path must point to a raster image file: {path}")
        if root is not None:
            resolved_root = root.resolve()
            resolved_asset = (resolved_root / Path(*rel.parts)).resolve()
            _require(resolved_asset.is_relative_to(resolved_root),
                     f"{image_id} asset_path escapes the working root")
            _require(resolved_asset.is_file(), f"{image_id} asset file does not exist: {path}")
        asset_map[image_id] = asset

    _require(set(ids_in_pages) == set(asset_map),
             "page inventory IDs and asset catalog IDs do not match; missing assets: "
             + ", ".join(sorted(set(ids_in_pages)-set(asset_map)))
             + "; unplaced assets: " + ", ".join(sorted(set(asset_map)-set(ids_in_pages))))
    for image_id, asset in asset_map.items():
        page_no = asset["pdf_page"]
        _require(image_id in page_map[page_no]["asset_ids"],
                 f"{image_id} asset page does not match the page inventory")
    return [f"Validated {page_count} source pages and {len(assets)} visual assets.",
            "All pages have visual-review records; IDs/counts reconcile; every asset has a review and disposition."]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="visual_asset_manifest.json")
    parser.add_argument("--root", type=Path, help="working directory used to verify local asset paths")
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        messages = validate_manifest(data, args.root)
    except Exception as exc:
        print(f"FAIL: {exc}")
        return 1
    for message in messages:
        print(f"PASS: {message}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
