#!/usr/bin/env python3
"""Inventory slide-like PDF pages using optional PyMuPDF (pymupdf)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--out", type=Path, help="Write JSON report")
    ap.add_argument("--render-dir", type=Path, help="Optional directory for page PNG renders")
    ap.add_argument("--dpi", type=int, default=150)
    args = ap.parse_args()
    if not args.pdf.is_file():
        ap.error(f"file not found: {args.pdf}")
    try:
        import fitz  # PyMuPDF; optional dependency
    except ImportError:
        print("ERROR: PyMuPDF is required. Install the 'pymupdf' package to use this helper.", file=sys.stderr)
        sys.exit(2)

    report = {"source": args.pdf.name, "format": "pdf", "pages": [], "limitations": ["This helper inventories PDF objects; it does not perform OCR or visual similarity clustering."]}
    doc = fitz.open(args.pdf)
    if args.render_dir:
        args.render_dir.mkdir(parents=True, exist_ok=True)
    for index, page in enumerate(doc):
        rect = page.rect
        text_dict = page.get_text("dict")
        spans = []
        for block in text_dict.get("blocks", []):
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    spans.append({
                        "text": span.get("text", ""),
                        "font": span.get("font"),
                        "size": span.get("size"),
                        "flags": span.get("flags"),
                        "color": span.get("color"),
                        "bbox": span.get("bbox"),
                    })
        try:
            drawings = page.get_drawings()
            drawing_count = len(drawings)
            drawing_summaries = []
            for drawing in drawings:
                drawing_summaries.append({
                    "type": drawing.get("type"),
                    "rect": tuple(round(v, 3) for v in drawing.get("rect", ())),
                    "fill": drawing.get("fill"),
                    "color": drawing.get("color"),
                    "width": drawing.get("width"),
                    "fill_opacity": drawing.get("fill_opacity"),
                    "stroke_opacity": drawing.get("stroke_opacity"),
                    "item_count": len(drawing.get("items", [])),
                })
        except Exception:
            drawing_count, drawing_summaries = None, []
        try:
            images = page.get_images(full=True)
            image_count = len(images)
            image_summaries = []
            for image in images:
                xref = image[0]
                rects = page.get_image_rects(xref, transform=True)
                image_summaries.append({
                    "xref": xref,
                    "width_px": image[2] if len(image) > 2 else None,
                    "height_px": image[3] if len(image) > 3 else None,
                    "placements": [tuple(round(v, 3) for v in rect) for rect, _ in rects],
                })
        except Exception:
            image_count, image_summaries = None, []
        media_box = page.mediabox
        crop_box = page.cropbox
        page_record = {
            "page_number": index + 1,
            "width": round(rect.width, 3),
            "height": round(rect.height, 3),
            "media_box": tuple(round(v, 3) for v in media_box),
            "crop_box": tuple(round(v, 3) for v in crop_box),
            "rotation": page.rotation,
            "aspect_ratio": round(rect.width / rect.height, 5) if rect.height else None,
            "text_span_count": len(spans),
            "text_spans": spans,
            "drawing_count": drawing_count,
            "drawings": drawing_summaries,
            "embedded_image_count": image_count,
            "images": image_summaries,
            "text_representation": "selectable_text" if spans else "no_selectable_text_detected",
        }
        report["pages"].append(page_record)
        if args.render_dir:
            pix = page.get_pixmap(dpi=args.dpi, alpha=False)
            pix.save(args.render_dir / f"page-{index + 1:03d}.png")
    report["page_count"] = len(doc)
    ratios = [p["aspect_ratio"] for p in report["pages"] if p["aspect_ratio"]]
    report["distinct_aspect_ratios_rounded"] = sorted({round(x, 3) for x in ratios})
    report["deck_representation_hint"] = (
        "vector_text_rich" if report["pages"] and all(p["text_span_count"] > 0 for p in report["pages"]) else
        "rasterized_or_mixed" if any(p["text_span_count"] == 0 for p in report["pages"]) else
        "unknown"
    )
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        args.out.write_text(payload + "\n", encoding="utf-8")
    print(payload)
    doc.close()

if __name__ == "__main__":
    main()
