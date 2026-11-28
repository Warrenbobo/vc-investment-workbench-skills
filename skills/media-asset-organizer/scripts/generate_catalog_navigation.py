#!/usr/bin/env python3
"""Generate a compact human navigation guide from the JSON export."""
import argparse
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

DIMENSIONS = {
"D01":"Company Profile and Development","D02":"Ownership and Corporate Governance",
"D03":"Management and Organization","D04":"Products and Services",
"D05":"Technology, R&D and Intellectual Property","D06":"Industry and Market",
"D07":"Business Model and Commercialization","D08":"Customers, Channels and Commercial Traction",
"D09":"Competitive Landscape and Defensibility","D10":"Operations and Supply Chain",
"D11":"Historical Financial Performance","D12":"Financial Forecast and Operating Plan",
"D13":"Legal, Regulatory and Compliance","D14":"Financing History and Transaction Structure",
"D15":"Valuation Analysis","D16":"Exit Path and Return Mechanics","D17":"Risks and Due Diligence"
}
def now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--catalog",required=True)
    p.add_argument("--manifest")
    p.add_argument("--output")
    args=p.parse_args()
    cp=Path(args.catalog)
    data=json.loads(cp.read_text(encoding="utf-8"))
    assets=data.get("assets",[])
    entities={e["entity_id"]:e for e in data.get("entities",[])}
    total=len(assets)
    vision_done=sum(a.get("processing",{}).get("vision_analysis_status")=="completed" for a in assets)
    by_status={}
    for a in assets:
        s=a.get("processing",{}).get("vision_analysis_status","pending")
        by_status[s]=by_status.get(s,0)+1
    qual={}
    for a in assets:
        s=a.get("intrinsic_qualification",{}).get("technical_visual_status","unassessed")
        qual[s]=qual.get(s,0)+1
    linked_ids={a["image_id"] for a in assets if a.get("entity_links")}
    lines=[
      "# Project Media Library","",
      "> Human navigation summary only. SQLite is the canonical record source; use the bundled retrieval interface for asset search.","",
      "## 1. Library Overview","",
      "| Metric | Count |","|---|---:|",
      f"| Canonical assets | {total} |",
      f"| Vision analysis completed | {vision_done} |",
      f"| Vision analysis not completed | {total-vision_done} |",
      f"| Entity records | {len(entities)} |",
      f"| Assets with entity links | {len(linked_ids)} |",
      f"| Source occurrences | {sum(len(a.get('source_occurrences',[])) for a in assets)} |","",
      "## 2. Processing Status","",
      "| Status | Count |","|---|---:|"
    ]
    for status,count in sorted(by_status.items()):
        lines.append(f"| {status} | {count} |")
    lines += ["","## 3. Intrinsic Qualification Status","","| Status | Count |","|---|---:|"]
    for status,count in sorted(qual.items()):
        lines.append(f"| {status} | {count} |")
    lines += ["","## 4. Asset Distribution by D Dimension",""]
    for dim,name in DIMENSIONS.items():
        selected=[a for a in assets if a.get("classification",{}).get("primary_dimension_id")==dim]
        if not selected:
            continue
        lines.append(f"### {dim} — {name}")
        lines.append(f"- Classified assets: {len(selected)}")
        for a in sorted(selected,key=lambda x:x["image_id"])[:10]:
            v=a.get("value_assessment",{})
            memo=(v.get("memo") or {}).get("score")
            deck=(v.get("deck") or {}).get("score")
            lines.append(f"- `{a['image_id']}` — {(a.get('description') or {}).get('title','Untitled')} (Memo {memo if memo is not None else '—'}, Deck {deck if deck is not None else '—'})")
        if len(selected)>10:
            lines.append(f"- … {len(selected)-10} additional assets; use SQLite retrieval.")
        lines.append("")
    lines += ["## 5. High-value Asset Highlights","","| Image ID | Title | Dimension | Memo | Deck |","|---|---|---|---:|---:|"]
    ranked=[]
    for a in assets:
        v=a.get("value_assessment",{})
        memo=(v.get("memo") or {}).get("score")
        deck=(v.get("deck") or {}).get("score")
        if memo is not None or deck is not None:
            ranked.append((max(memo or 0,deck or 0),a))
    for _,a in sorted(ranked,key=lambda x:(-x[0],x[1]["image_id"]))[:20]:
        v=a.get("value_assessment",{})
        lines.append(f"| `{a['image_id']}` | {(a.get('description') or {}).get('title','Untitled')} | {a.get('classification',{}).get('primary_dimension_id') or '—'} | {(v.get('memo') or {}).get('score') if (v.get('memo') or {}).get('score') is not None else '—'} | {(v.get('deck') or {}).get('score') if (v.get('deck') or {}).get('score') is not None else '—'} |")
    lines += ["","## 6. Entity Coverage Overview","","| Entity | Type | Linked assets |","|---|---|---:|"]
    for eid,e in sorted(entities.items(),key=lambda x:(x[1]["entity_type"],x[1]["canonical_name"])):
        count=sum(1 for a in assets if any(l.get("entity_id")==eid for l in a.get("entity_links",[])))
        lines.append(f"| {e['canonical_name']} | {e['entity_type']} | {count} |")
    lines += ["","## 7. Retrieval Instructions","",
      "- Use `media_asset_index.sqlite` through the bundled retrieval scripts for search.",
      "- Do not load the full JSON or this Markdown file into LLM context for ordinary lookup.",
      "- Retrieve summaries first, full details only for selected IDs, and actual images only when required.",
      "- A pending asset may be found by metadata, but its visual content is unknown until inspected.",
      "- `mentions` is not equivalent to `depicts`; inspect relationship type before selecting an image as a product photograph.",
      "","## 8. Index Synchronization Metadata",""]
    manifest_path=Path(args.manifest).resolve() if args.manifest else None
    manifest_data=None
    if manifest_path and manifest_path.exists():
        manifest_data=json.loads(manifest_path.read_text(encoding="utf-8"))
        for key in ["catalog_version","catalog_sha256","index_status","index_schema_version","fts5_status","index_built_at"]:
            lines.append(f"- `{key}`: {manifest_data.get(key)}")
    else:
        lines.append(f"- Export SHA-256: `{hashlib.sha256(cp.read_bytes()).hexdigest()}`")
        lines.append("- Index status: not supplied")
    if args.output:
        output=Path(args.output).resolve()
    elif manifest_data and manifest_data.get("library_root"):
        output=Path(manifest_data["library_root"])/manifest_data.get("markdown_file","media_asset_catalog.md")
    else:
        output=cp.with_name("media_asset_catalog.md")
    output=output.resolve()
    if manifest_data:
        if manifest_data.get("write_authorization")!="confirmed":
            raise SystemExit("ERROR: manifest does not confirm write authorization for the Media Library.")
        library_root=Path(manifest_data.get("library_root",""))
        if not library_root.is_absolute():
            raise SystemExit("ERROR: manifest library_root must be resolved to an absolute path before writing navigation.")
        library_root=library_root.resolve(strict=False)
        if cp.resolve()!=library_root and library_root not in cp.resolve().parents:
            raise SystemExit("ERROR: canonical catalog is outside the declared library_root.")
        if output!=library_root and library_root not in output.parents:
            raise SystemExit("ERROR: navigation output is outside the authorized library_root.")
        actual_catalog_hash=hashlib.sha256(cp.read_bytes()).hexdigest()
        manifest_data["catalog_sha256"]=actual_catalog_hash
        index_path=library_root/manifest_data.get("index_file","media_asset_index.sqlite")
        manifest_data["index_status"]="current" if index_path.is_file() else "missing"
    output.parent.mkdir(parents=True,exist_ok=True)
    temp_output=output.with_name("."+output.name+".tmp")
    temp_output.write_text("\n".join(lines)+"\n",encoding="utf-8")
    temp_output.replace(output)
    if manifest_data is not None:
        manifest_data["navigation_generated_at"]=now()
        manifest_data["updated_at"]=now()
        tmp=manifest_path.with_name("."+manifest_path.name+".tmp")
        tmp.write_text(json.dumps(manifest_data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        tmp.replace(manifest_path)
    print(json.dumps({"output":str(output),"bytes":output.stat().st_size,"generated_at":now(),"asset_count":total},ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
