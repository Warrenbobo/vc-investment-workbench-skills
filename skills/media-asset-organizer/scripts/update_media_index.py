#!/usr/bin/env python3
"""Regenerate the JSON export from the canonical SQLite store."""
import argparse
import json
import sys
from pathlib import Path
from media_index import (export_json, check_index_status,
                         read_json, write_json_atomic, utc_now)

def main():
    parser=argparse.ArgumentParser(description="Regenerate the JSON export from the canonical SQLite store.")
    parser.add_argument("--index",required=True,help="Canonical SQLite store path")
    parser.add_argument("--output",required=True,help="Derived JSON export path")
    parser.add_argument("--manifest",help="Optional manifest to update export hash")
    args=parser.parse_args()
    index=Path(args.index).resolve()
    output=Path(args.output).resolve()
    status=check_index_status(index)
    if status["index_status"]!="current":
        print(json.dumps({"action":"blocked","index_status":status["index_status"],"reason":status["reason"]},ensure_ascii=False,indent=2))
        return 1
    try:
        result=export_json(index,output)
        result["action"]="export_regenerated"
        if args.manifest:
            manifest=read_json(Path(args.manifest))
            manifest["catalog_sha256"]=result["export_sha256"]
            manifest["updated_at"]=utc_now()
            write_json_atomic(Path(args.manifest),manifest)
            result["manifest_updated"]=True
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr)
        return 1

if __name__=="__main__":
    raise SystemExit(main())
