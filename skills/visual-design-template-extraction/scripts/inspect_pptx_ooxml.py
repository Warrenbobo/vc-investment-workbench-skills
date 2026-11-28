#!/usr/bin/env python3
"""Create a structural inventory of a PPTX without rendering or modifying it."""
from __future__ import annotations

import argparse
import json
import posixpath
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}

def q(name):
    prefix, local = name.split(":", 1)
    return f"{{{NS[prefix]}}}{local}"

def read_xml(zf, part):
    return ET.fromstring(zf.read(part))

def rels_part_for(source_part):
    folder, filename = posixpath.split(source_part)
    return posixpath.join(folder, "_rels", filename + ".rels")

def resolve_target(source_part, target):
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(source_part), target))

def relationships(zf, source_part):
    try:
        root = read_xml(zf, rels_part_for(source_part))
    except KeyError:
        return {}
    result = {}
    for rel in root.findall("rel:Relationship", NS):
        rid, target = rel.get("Id"), rel.get("Target")
        if not rid or not target:
            continue
        mode = rel.get("TargetMode", "Internal")
        result[rid] = {
            "type": rel.get("Type", "").rsplit("/", 1)[-1],
            "target": target,
            "target_mode": mode,
            "resolved_target": None if mode == "External" else resolve_target(source_part, target),
        }
    return result

def target_by_type(zf, source_part, rel_type):
    for rel in relationships(zf, source_part).values():
        if rel["type"] == rel_type and rel["target_mode"] != "External":
            return rel["resolved_target"]
    return None

def shape_tree(root):
    return root.find(".//p:spTree", NS)

def element_inventory(root, page_size=None):
    tree = shape_tree(root)
    counts = Counter()
    placeholders = Counter()
    full_canvas_pictures = 0
    items = []
    if tree is None:
        return {"counts": {}, "placeholder_types": {}, "full_canvas_pictures": 0, "items": []}
    for idx, el in enumerate(list(tree)):
        tag = el.tag.rsplit("}", 1)[-1]
        if tag in {"nvGrpSpPr", "grpSpPr"}:
            continue
        kind = {"sp": "shape", "pic": "picture", "graphicFrame": "graphic_frame", "grpSp": "group", "cxnSp": "connector"}.get(tag, tag)
        counts[kind] += 1
        ph = el.find(".//p:ph", NS)
        ph_info = None
        if ph is not None:
            ph_type = ph.get("type", "obj")
            placeholders[ph_type] += 1
            ph_info = {"type": ph_type, "idx": ph.get("idx")}
        geom = None
        xfrm = el.find(".//a:xfrm", NS)
        if xfrm is not None:
            off, ext = xfrm.find("a:off", NS), xfrm.find("a:ext", NS)
            if off is not None and ext is not None:
                geom = {"x": int(off.get("x", 0)), "y": int(off.get("y", 0)), "cx": int(ext.get("cx", 0)), "cy": int(ext.get("cy", 0))}
                if tag == "pic" and page_size:
                    if geom["cx"] >= page_size["cx"] * 0.92 and geom["cy"] >= page_size["cy"] * 0.92:
                        full_canvas_pictures += 1
        items.append({"z_order": idx, "kind": kind, "placeholder": ph_info, "geometry_emu": geom})
    return {"counts": dict(counts), "placeholder_types": dict(placeholders), "full_canvas_pictures": full_canvas_pictures, "items": items}

def has_design_bearing_content(root):
    tree = shape_tree(root)
    if tree is None:
        return {"design_bearing": False, "signals": []}
    signals = []
    bg = root.find(".//p:bg", NS)
    if bg is not None:
        signals.append("background_definition")
    for el in list(tree):
        tag = el.tag.rsplit("}", 1)[-1]
        if tag in {"nvGrpSpPr", "grpSpPr"}:
            continue
        if tag in {"pic", "graphicFrame", "grpSp", "cxnSp"}:
            signals.append(f"{tag}_element")
            continue
        if tag == "sp":
            ph = el.find(".//p:ph", NS)
            if ph is None:
                signals.append("non_placeholder_shape")
            else:
                ph_type = ph.get("type", "obj")
                if ph_type not in {"title", "body", "dt", "ftr", "sldNum", "hdr", "subTitle", "ctrTitle"}:
                    signals.append("custom_placeholder")
            # Non-default fill/line/style may carry a visual design even on a placeholder.
            sppr = el.find(".//p:spPr", NS)
            if sppr is not None and any(sppr.find(path, NS) is not None for path in ("a:solidFill", "a:gradFill", "a:ln", "a:effectLst")):
                signals.append("shape_style")
    return {"design_bearing": bool(signals), "signals": sorted(set(signals))}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pptx", type=Path)
    ap.add_argument("--out", type=Path, help="Write JSON report to this path")
    args = ap.parse_args()
    if not args.pptx.is_file():
        ap.error(f"file not found: {args.pptx}")

    report = {"source": str(args.pptx.name), "format": "pptx", "limitations": ["This script performs structural inspection only; master effectiveness and visual fidelity require rendered cross-check."]}
    try:
        with zipfile.ZipFile(args.pptx) as zf:
            names = set(zf.namelist())
            if "ppt/presentation.xml" not in names:
                raise ValueError("ppt/presentation.xml not found; file may not be a valid PPTX package")
            pres = read_xml(zf, "ppt/presentation.xml")
            size_el = pres.find("p:sldSz", NS)
            page_size = {"cx": int(size_el.get("cx")), "cy": int(size_el.get("cy")), "type": size_el.get("type")} if size_el is not None else None
            slide_entries = []
            sld_list = pres.find("p:sldIdLst", NS)
            pres_rels = relationships(zf, "ppt/presentation.xml")
            if sld_list is not None:
                for order, node in enumerate(list(sld_list), start=1):
                    rid = node.get(q("r:id"))
                    rel = pres_rels.get(rid, {})
                    part = rel.get("resolved_target")
                    if not part or part not in names:
                        slide_entries.append({"order": order, "relationship_id": rid, "part": part, "status": "missing_part"})
                        continue
                    chain = {"slide": part, "layout": target_by_type(zf, part, "slideLayout")}
                    chain["master"] = target_by_type(zf, chain["layout"], "slideMaster") if chain["layout"] else None
                    chain["theme"] = target_by_type(zf, chain["master"], "theme") if chain["master"] else None
                    root = read_xml(zf, part)
                    inv = element_inventory(root, page_size)
                    bg_override = root.find(".//p:bg", NS) is not None
                    show_master_sp = root.get("showMasterSp")
                    slide_entries.append({
                        "order": order,
                        "slide_id": node.get("id"),
                        "relationship_id": rid,
                        "hidden": node.get("show") == "0",
                        "part": part,
                        "inheritance": chain,
                        "background_override": bg_override,
                        "show_master_shapes": show_master_sp,
                        "inventory": inv,
                    })

            layouts = sorted(n for n in names if n.startswith("ppt/slideLayouts/") and n.endswith(".xml") and "/_rels/" not in n)
            masters = sorted(n for n in names if n.startswith("ppt/slideMasters/") and n.endswith(".xml") and "/_rels/" not in n)
            layout_usage = defaultdict(list)
            for slide in slide_entries:
                if slide.get("inheritance", {}).get("layout"):
                    layout_usage[slide["inheritance"]["layout"]].append(slide["order"])
            layout_reports = []
            design_bearing_used_layouts = 0
            used_design_layouts = 0
            for part in layouts:
                root = read_xml(zf, part)
                design = has_design_bearing_content(root)
                usage = layout_usage.get(part, [])
                if usage and design["design_bearing"]:
                    used_design_layouts += 1
                    design_bearing_used_layouts += 1
                layout_reports.append({"part": part, "usage_count": len(usage), "slide_orders": usage, "orphan": not usage, "master": target_by_type(zf, part, "slideMaster"), **design})
            master_reports = []
            for part in masters:
                root = read_xml(zf, part)
                master_reports.append({"part": part, **has_design_bearing_content(root)})

            media_parts = {n for n in names if n.startswith("ppt/media/") and not n.endswith("/")}
            def media_refs(parts):
                refs = set()
                for part in parts:
                    for rel in relationships(zf, part).values():
                        if rel["type"] == "image" and rel["target_mode"] != "External" and rel["resolved_target"]:
                            refs.add(rel["resolved_target"])
                return refs
            slide_parts = [s["part"] for s in slide_entries if s.get("part") in names]
            layout_refs = media_refs(layouts)
            master_refs = media_refs(masters)
            slide_refs = media_refs(slide_parts)
            system_refs = layout_refs | master_refs
            media = {
                "master_system": sorted(system_refs - slide_refs),
                "content": sorted(slide_refs - system_refs),
                "shared": sorted(slide_refs & system_refs),
                "orphan": sorted(media_parts - system_refs - slide_refs),
            }
            design_layouts = [x for x in layout_reports if x["usage_count"] and x["design_bearing"]]
            slides_with_placeholders = sum(bool(s.get("inventory", {}).get("placeholder_types")) for s in slide_entries)
            slides_with_full_canvas_pics = sum(s.get("inventory", {}).get("full_canvas_pictures", 0) > 0 for s in slide_entries)
            report.update({
                "presentation_size_emu": page_size,
                "slide_count": len(slide_entries),
                "slides": slide_entries,
                "layout_count": len(layouts),
                "layouts": layout_reports,
                "master_count": len(masters),
                "masters": master_reports,
                "media_usage": media,
                "master_effectiveness": {
                    "preliminary_structural_status": "indeterminate",
                    "design_bearing_used_layout_count": len(design_layouts),
                    "used_layout_count": sum(1 for x in layout_reports if x["usage_count"]),
                    "slides_with_placeholders": slides_with_placeholders,
                    "slides_with_full_canvas_pictures": slides_with_full_canvas_pics,
                    "final_status_requires_render_crosscheck": True,
                    "note": "Do not infer effectiveness from placeholder counts alone. Review design-bearing master/layout parts, slide overrides, visibility flags, and actual rendered pages.",
                },
            })
            if design_layouts and slides_with_placeholders:
                report["master_effectiveness"]["preliminary_structural_status"] = "potentially_effective_or_partial"
            elif not design_layouts:
                report["master_effectiveness"]["preliminary_structural_status"] = "likely_ineffective_or_no_design"
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(2)

    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        args.out.write_text(payload + "\n", encoding="utf-8")
    print(payload)

if __name__ == "__main__":
    main()
