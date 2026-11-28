# PPTX OOXML Parsing Recipes

These recipes preserve the practical parsing knowledge from the former `pptx-design-extraction` skill, with relationship resolution and master-effectiveness logic made safer. They use Python's standard library unless otherwise noted.

## 1. Imports and namespaces

```python
import posixpath
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "rel": "http://schemas.openxmlformats.org/package/2006/relationships",
}

def q(name: str) -> str:
    prefix, local = name.split(":", 1)
    return f"{{{NS[prefix]}}}{local}"
```

Use namespace-aware XML parsing. Avoid brittle regular expressions over XML or manually hard-coded namespace URIs in every query.

## 2. XML part and relationship helpers

```python
def read_xml(zf: zipfile.ZipFile, part: str):
    return ET.fromstring(zf.read(part))

def rels_part_for(source_part: str) -> str:
    folder, filename = posixpath.split(source_part)
    return posixpath.join(folder, "_rels", filename + ".rels")

def resolve_target(source_part: str, target: str) -> str:
    """Resolve an internal OPC relationship target relative to its source part."""
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(source_part), target))

def relationships(zf: zipfile.ZipFile, source_part: str) -> dict:
    rel_part = rels_part_for(source_part)
    try:
        root = read_xml(zf, rel_part)
    except KeyError:
        return {}
    result = {}
    for rel in root.findall("rel:Relationship", NS):
        rid = rel.get("Id")
        target = rel.get("Target")
        target_mode = rel.get("TargetMode", "Internal")
        rel_type = rel.get("Type", "").rsplit("/", 1)[-1]
        if not rid or not target:
            continue
        result[rid] = {
            "type": rel_type,
            "target": target,
            "target_mode": target_mode,
            "resolved_target": None if target_mode == "External" else resolve_target(source_part, target),
        }
    return result
```

External targets must not be fetched automatically. Record them and mark them external.

## 3. Presentation slide order

```python
def presentation_slides(zf: zipfile.ZipFile) -> list[dict]:
    pres_part = "ppt/presentation.xml"
    root = read_xml(zf, pres_part)
    rels = relationships(zf, pres_part)
    result = []
    sld_id_list = root.find("p:sldIdLst", NS)
    if sld_id_list is None:
        return result
    for order, node in enumerate(list(sld_id_list), start=1):
        rid = node.get(q("r:id"))
        rel = rels.get(rid, {})
        result.append({
            "order": order,
            "slide_id": node.get("id"),
            "relationship_id": rid,
            "part": rel.get("resolved_target"),
            "hidden": node.get("show") == "0",
        })
    return result
```

The order in `p:sldIdLst` is authoritative. A package may have gaps or non-sequential slide part names.

## 4. Slide → Layout → Master → Theme mapping

```python
def relationship_target_by_type(zf, source_part: str, relationship_type: str):
    for rel in relationships(zf, source_part).values():
        if rel["type"] == relationship_type and rel["target_mode"] != "External":
            return rel["resolved_target"]
    return None

def inheritance_chain(zf, slide_part: str) -> dict:
    layout_part = relationship_target_by_type(zf, slide_part, "slideLayout")
    master_part = relationship_target_by_type(zf, layout_part, "slideMaster") if layout_part else None
    theme_part = relationship_target_by_type(zf, master_part, "theme") if master_part else None
    return {
        "slide": slide_part,
        "layout": layout_part,
        "master": master_part,
        "theme": theme_part,
    }
```

Do not assume one master or theme. Preserve the mapping per slide.

## 5. Presentation dimensions and EMU conversion

```python
def presentation_size_emu(zf):
    root = read_xml(zf, "ppt/presentation.xml")
    size = root.find("p:sldSz", NS)
    if size is None:
        return None
    return {"cx": int(size.get("cx")), "cy": int(size.get("cy")), "type": size.get("type")}

def emu_to_normalized(value: int, total: int) -> float:
    return round(int(value) / int(total), 6)

def normalized_to_canvas(value: float, canvas_extent: int) -> float:
    return round(float(value) * canvas_extent, 3)

def emu_to_inches(value: int) -> float:
    return round(int(value) / 914400, 4)
```

Normalize against actual `p:sldSz` first. For 16:9, map normalized coordinates to 1920×1080. For other ratios, choose ratio-preserving logical dimensions and record them.

## 6. Shape tree and placeholder classification

```python
def shape_tree(root):
    return root.find(".//p:spTree", NS)

def placeholder_info(shape):
    ph = shape.find(".//p:ph", NS)
    if ph is None:
        return None
    return {
        "type": ph.get("type", "obj"),
        "idx": ph.get("idx"),
        "orient": ph.get("orient"),
        "sz": ph.get("sz"),
    }

def shape_kind(shape):
    tag = shape.tag.rsplit("}", 1)[-1]
    if tag == "sp":
        return "shape"
    if tag == "pic":
        return "picture"
    if tag == "graphicFrame":
        return "graphic_frame"
    if tag == "grpSp":
        return "group"
    if tag == "cxnSp":
        return "connector"
    return tag
```

A placeholder can still be locally overridden. Record both placeholder identity and actual local formatting.

## 7. Geometry extraction

```python
def xfrm_geometry(shape):
    """Return offset/extent in EMU when a conventional xfrm exists."""
    xfrm = shape.find(".//a:xfrm", NS)
    if xfrm is None:
        return None
    off = xfrm.find("a:off", NS)
    ext = xfrm.find("a:ext", NS)
    if off is None or ext is None:
        return None
    return {
        "x": int(off.get("x", 0)),
        "y": int(off.get("y", 0)),
        "cx": int(ext.get("cx", 0)),
        "cy": int(ext.get("cy", 0)),
    }
```

Grouped shapes may require applying parent group transforms. Do not assume the child coordinates are already in slide coordinates.

## 8. Fill and alpha extraction

```python
def color_spec(color_node):
    if color_node is None:
        return None
    kind = color_node.tag.rsplit("}", 1)[-1]
    value = color_node.get("val")
    alpha_node = color_node.find("a:alpha", NS)
    alpha = int(alpha_node.get("val")) / 100000 if alpha_node is not None else 1.0
    return {"kind": kind, "value": value, "alpha": alpha}

def solid_fill(shape):
    for path in (".//p:spPr/a:solidFill", ".//a:rPr/a:solidFill", ".//a:defRPr/a:solidFill"):
        node = shape.find(path, NS)
        if node is not None:
            for child in list(node):
                if child.tag.rsplit("}", 1)[-1].endswith("Clr"):
                    return color_spec(child)
    return None
```

Real-world fills can be inherited or expressed through gradients, theme references, and transformations. The helper is a starting point, not a complete DrawingML renderer. Cross-check with the rendered slide.

## 9. Font and text properties

```python
def font_properties(shape):
    result = {}
    for path, key in [
        (".//a:rPr", "run_properties"),
        (".//a:defRPr", "default_run_properties"),
        (".//a:endParaRPr", "end_paragraph_properties"),
    ]:
        node = shape.find(path, NS)
        if node is not None:
            result[key] = {
                "sz": node.get("sz"),
                "b": node.get("b"),
                "i": node.get("i"),
                "latin": (node.find("a:latin", NS).get("typeface")
                          if node.find("a:latin", NS) is not None else None),
                "ea": (node.find("a:ea", NS).get("typeface")
                       if node.find("a:ea", NS) is not None else None),
            }
    body = shape.find(".//a:bodyPr", NS)
    ppr = shape.find(".//a:pPr", NS)
    result["body_alignment"] = body.get("anchor") if body is not None else None
    result["paragraph_alignment"] = ppr.get("algn") if ppr is not None else None
    return result
```

No explicit alignment value is not proof of left/top alignment. Mark it provisional and resolve by rendering where the distinction matters.

## 10. Z-order

```python
def ordered_shape_inventory(root):
    tree = shape_tree(root)
    if tree is None:
        return []
    result = []
    # Drawing order in the shape tree is generally back-to-front.
    for index, shape in enumerate(list(tree)):
        result.append({
            "z_order": index,
            "kind": shape_kind(shape),
            "placeholder": placeholder_info(shape),
            "geometry_emu": xfrm_geometry(shape),
        })
    return result
```

Preserve the order. Be aware that group transforms, clipping, and unsupported drawing objects can alter the final visual stack.

## 11. Image relationship inventory

```python
def image_relationships(zf, source_part: str):
    result = []
    for rid, rel in relationships(zf, source_part).items():
        if rel["type"] == "image":
            result.append({
                "relationship_id": rid,
                "target": rel["resolved_target"],
                "target_mode": rel["target_mode"],
            })
    return result
```

Resolve the target from the actual source part. Do not match media by filename stem or assume every layout is named `slideLayout1.xml` through `slideLayoutN.xml`.

## 12. Media usage classification

```python
def media_usage(zf, slides, layouts, masters):
    def refs(parts):
        used = set()
        for part in parts:
            for item in image_relationships(zf, part):
                if item["target"]:
                    used.add(item["target"])
        return used

    slide_refs = refs(slides)
    layout_refs = refs(layouts)
    master_refs = refs(masters)
    all_media = {n for n in zf.namelist() if n.startswith("ppt/media/") and not n.endswith("/")}
    system_refs = layout_refs | master_refs
    return {
        "master_system": sorted(system_refs - slide_refs),
        "content": sorted(slide_refs - system_refs),
        "shared": sorted(slide_refs & system_refs),
        "orphan": sorted(all_media - slide_refs - system_refs),
    }
```

`logo_candidate` is not a usage class; it is a separate semantic review label. A referenced master image may be a background or decoration, not a logo.

## 13. Master effectiveness assessment — evidence model

Do not use a single boolean shortcut. Build an evidence record per layout and slide:

```yaml
master_assessment:
  status: effective | partially_effective | ineffective | indeterminate
  evidence:
    design_bearing_master_or_layout: true
    slide_layout_relationships_resolved: true
    slides_with_inherited_placeholders: 14
    slides_with_master_graphics_visible: 12
    slides_with_full_canvas_overrides: 2
    slides_substantially_self_drawn: 1
    render_crosscheck: completed
  per_layout: []
```

A practical decision procedure:

1. Determine whether master/layout parts carry non-default design-bearing elements.
2. Determine whether the inspected slides reference those parts.
3. Check placeholder and inherited-graphics behavior, slide backgrounds, visibility flags, and local overrides.
4. Compare rendered representative slides to the expected inherited design.
5. Assign `effective`, `partially_effective`, `ineffective`, or `indeterminate` and explain the evidence.

The presence of `p:ph` is supporting evidence only. It is neither necessary nor sufficient to establish that the complete master design is visible.

## 14. PNG transparency guard (optional Pillow)

```python
from collections import Counter
from PIL import Image

def png_guard(path):
    image = Image.open(path).convert("RGBA")
    pixels = list(image.getdata())
    visible = [p for p in pixels if p[3] > 100]
    bins = Counter((r // 32 * 32, g // 32 * 32, b // 32 * 32) for r, g, b, _ in visible)
    return {
        "alpha_gt_100_ratio": len(visible) / max(len(pixels), 1),
        "dominant_visible_color_bins": bins.most_common(5),
    }
```

Use pixel inspection to understand transparency, not to infer the full meaning of an image. Combine with visual inspection. Average color can hide subtle low-saturation curves, gradients, or patterns.

## 15. Runtime rendering

A typical optional LibreOffice flow is:

```bash
soffice --headless --convert-to pdf --outdir ./rendered ./source.pptx
```

Then render PDF pages to images with PyMuPDF:

```python
import fitz

doc = fitz.open("./rendered/source.pdf")
for page_index, page in enumerate(doc):
    pix = page.get_pixmap(dpi=150, alpha=False)
    pix.save(f"./rendered/slide-{page_index + 1:03d}.png")
```

Check whether `soffice` is available at runtime. Do not hard-code a Windows, macOS, or Linux executable path. If unavailable, use another supported renderer or user-provided screenshots and downgrade the QA status accordingly.


## 16. Background image content analysis

Do not rely on a single average-color statistic to classify a background image. A low-saturation curve, faint gradient, or subtle geometric pattern can disappear in an average. Use pixel/alpha analysis to understand transparency and dominant visible pixels, then visually inspect the original asset to understand its motif. If vision analysis is available, use it as a complement rather than as a substitute for the pixel-level transparency check. When an asset is nearly transparent, do not trust a visual description that appears to invent opaque content.
