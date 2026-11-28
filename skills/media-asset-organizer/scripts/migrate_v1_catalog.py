#!/usr/bin/env python3
"""Migrate a v1.0 catalog and optional manifest to v1.2.0 without overwriting inputs."""
import argparse
import copy
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path
from datetime import datetime, timezone

def now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")

def write_atomic(path, data):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,temp_name=tempfile.mkstemp(prefix="."+path.name+".",suffix=".tmp",dir=str(path.parent))
    try:
        with os.fdopen(fd,"wb",closefd=True) as stream:
            stream.write((json.dumps(data,ensure_ascii=False,indent=2)+"\n").encode("utf-8"))
            stream.flush()
            os.fsync(stream.fileno())
        Path(temp_name).replace(path)
    except Exception:
        try: Path(temp_name).unlink()
        except OSError: pass
        raise

def migrate_catalog(source):
    data=copy.deepcopy(json.loads(source.read_text(encoding="utf-8")))
    if data.get("schema_version")!="1.0.0":
        raise ValueError("Input catalog must have schema_version 1.0.0.")
    data["schema_version"]="1.2.0"
    data["catalog_version"]="1.2.0"
    data.setdefault("entities",[])
    for asset in data.get("assets",[]):
        asset.setdefault("entity_links",[])
        asset.setdefault("intrinsic_qualification",{
            "technical_visual_status":"unassessed",
            "file_integrity_status":"not_checked",
            "resolution_assessment":"unknown",
            "subject_completeness":"unknown",
            "identity_confidence":"unknown",
            "provenance_status":"unknown",
            "usage_restriction_status":"unknown",
            "limitations":["Intrinsic qualification has not been assessed during v1.0-to-v1.2 migration."],
            "assessed_at":None
        })
    return data

def migrate_manifest(source, catalog_hash):
    data=copy.deepcopy(json.loads(source.read_text(encoding="utf-8")))
    if data.get("schema_version")!="1.0.0":
        raise ValueError("Input manifest must have schema_version 1.0.0.")
    data["schema_version"]="1.2.0"
    data["catalog_version"]="1.2.0"
    data["index_file"]="media_asset_index.sqlite"
    data["index_schema_version"]="1.2.0"
    data["index_status"]="missing"
    data["catalog_sha256"]=catalog_hash
    data["index_built_at"]=None
    data["indexed_asset_count"]=None
    data["indexed_occurrence_count"]=None
    data["indexed_entity_count"]=None
    data["fts5_status"]="not_checked"
    data["fts5_unicode61_status"]="not_checked"
    data["fts5_trigram_status"]="not_checked"
    data["navigation_generated_at"]=None
    data["updated_at"]=now()
    return data

def main():
    parser=argparse.ArgumentParser(description="Migrate v1.0 catalog/manifest into v1.2.0.")
    parser.add_argument("--catalog",required=True)
    parser.add_argument("--output-catalog",required=True)
    parser.add_argument("--manifest")
    parser.add_argument("--output-manifest")
    args=parser.parse_args()
    src=Path(args.catalog).resolve()
    out=Path(args.output_catalog).resolve()
    if src==out:
        print("ERROR: output-catalog must not overwrite the source catalog.",file=sys.stderr); return 2
    if out.exists():
        print("ERROR: output-catalog already exists; choose a new path.",file=sys.stderr); return 2
    if args.manifest and not args.output_manifest:
        print("ERROR: --output-manifest is required when --manifest is supplied.",file=sys.stderr); return 2
    if args.output_manifest and not args.manifest:
        print("ERROR: --manifest is required when --output-manifest is supplied.",file=sys.stderr); return 2
    try:
        migrated=migrate_catalog(src)
        payload=(json.dumps(migrated,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
        catalog_hash=hashlib.sha256(payload).hexdigest()
        migrated_manifest=None
        mout=None
        if args.manifest:
            msrc=Path(args.manifest).resolve()
            mout=Path(args.output_manifest).resolve()
            if msrc==mout:
                raise ValueError("output-manifest must not overwrite the source manifest.")
            if mout.exists():
                raise ValueError("output-manifest already exists; choose a new path.")
            migrated_manifest=migrate_manifest(msrc,catalog_hash)
        # Validate all inputs/outputs before writing either new artifact.
        write_atomic(out,migrated)
        result={"catalog_output":str(out),"catalog_sha256":catalog_hash,
                "asset_count":len(migrated.get("assets",[])),"entity_count":len(migrated.get("entities",[]))}
        if migrated_manifest is not None and mout is not None:
            write_atomic(mout,migrated_manifest)
            result["manifest_output"]=str(mout)
            result["index_status"]="missing"
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 1

if __name__=="__main__":
    raise SystemExit(main())
