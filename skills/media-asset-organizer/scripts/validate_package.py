#!/usr/bin/env python3
"""Static package validator for media-asset-organizer v1.1.0."""
from pathlib import Path
import ast
import hashlib
import json
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
ERRORS=[]
WARNINGS=[]

def fail(message):
    ERRORS.append(message)

def read(path):
    try:
        return path.read_text(encoding="utf-8")
    except Exception as exc:
        fail(f"Cannot read {path.relative_to(ROOT)}: {exc}")
        return ""

REQUIRED=[
    "SKILL.md","README.md","REVISION_REPORT.md",
    "references/project_workspace_resolution.md",
    "references/media_discovery_and_inventory.md",
    "references/progressive_extraction_and_coverage.md",
    "references/vision_analysis_protocol.md",
    "references/analytical_taxonomy_mapping.md",
    "references/asset_identity_and_deduplication.md",
    "references/media_asset_catalog_schema.md",
    "references/image_value_assessment.md",
    "references/incremental_update_and_validation.md",
    "references/architecture.md",
    "references/entity_taxonomy.md",
    "references/asset_entity_mapping.md",
    "references/intrinsic_asset_qualification.md",
    "references/retrieval_index.md",
    "references/retrieval_interface.md",
    "references/progressive_retrieval.md",
    "references/index_synchronization.md",
    "references/writer_integration_contract.md",
    "references/execution_and_reporting.md",
    "references/processing_queue_integration.md",
    "schemas/media_asset_catalog.schema.json",
    "schemas/media_library_manifest.schema.json",
    "schemas/vision_analysis_record.schema.json",
    "schemas/entity_taxonomy.schema.json",
    "schemas/visual_requirement_manifest.schema.json",
    "schemas/asset_match_report.schema.json",
    "schemas/visual_placement_manifest.schema.json",
    "examples/sample_media_asset_catalog.json",
    "examples/sample_media_library_manifest.json",
    "examples/sample_media_asset_catalog.md",
    "examples/sample_vision_analysis_record.json",
    "examples/sample_entity_taxonomy.json",
    "examples/sample_entity_mapping.json",
    "examples/sample_visual_requirement_manifest.json",
    "examples/sample_asset_match_report.json",
    "examples/sample_visual_placement_manifest.json",
    "examples/sample_product_asset_search.json",
    "examples/sample_market_asset_search.json",
    "examples/sample_execution_report.md",
    "scripts/media_index.py",
    "scripts/build_media_index.py",
    "scripts/update_media_index.py",
    "scripts/search_media_assets.py",
    "scripts/get_asset_details.py",
    "scripts/get_entity_assets.py",
    "scripts/get_asset_occurrences.py",
    "scripts/resolve_asset_path.py",
    "scripts/check_media_index_status.py",
    "scripts/validate_media_index.py",
    "scripts/migrate_v1_catalog.py",
    "scripts/generate_catalog_navigation.py",
    "scripts/validate_package.py",
    "tests/acceptance_test_scenarios.md",
    "tests/retrieval_test_cases.json",
    "tests/test_media_index.py"
]
for rel in REQUIRED:
    if not (ROOT/rel).is_file():
        fail(f"Missing required file: {rel}")

# JSON syntax
for path in ROOT.rglob("*.json"):
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Invalid JSON {path.relative_to(ROOT)}: {exc}")

# SKILL reference routing
skill=read(ROOT/"SKILL.md")
reference_names=re.findall(r"`(references/[^`]+\.md)`",skill)
for rel in reference_names:
    if not (ROOT/rel).is_file():
        fail(f"SKILL.md references missing file: {rel}")

# Markdown relative links
link_re=re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
for mdfile in ROOT.rglob("*.md"):
    content=read(mdfile)
    for target in link_re.findall(content):
        target=target.strip()
        if not target or target.startswith(("http://","https://","mailto:","#")):
            continue
        rel=target.split("#",1)[0]
        if not rel:
            continue
        resolved=(mdfile.parent/rel).resolve()
        try:
            resolved.relative_to(ROOT.resolve())
        except ValueError:
            fail(f"Link escapes package root in {mdfile.relative_to(ROOT)}: {target}")
            continue
        if not resolved.exists():
            fail(f"Broken Markdown link in {mdfile.relative_to(ROOT)}: {target}")

# Python syntax and standard-library runtime boundary.
for pyfile in ROOT.rglob("*.py"):
    try:
        source=pyfile.read_text(encoding="utf-8")
        ast.parse(source,filename=str(pyfile))
    except Exception as exc:
        fail(f"Python syntax error in {pyfile.relative_to(ROOT)}: {exc}")
media_index_source=read(ROOT/"scripts/media_index.py")
for forbidden in ("import sqlalchemy","import whoosh","import pandas","import numpy","import chromadb","import faiss"):
    if forbidden in media_index_source:
        fail(f"Unexpected non-standard runtime dependency in media_index.py: {forbidden}")

# JSON Schema validation when jsonschema is available.
schema_pairs=[
    ("schemas/media_asset_catalog.schema.json","examples/sample_media_asset_catalog.json","sample catalog"),
    ("schemas/media_library_manifest.schema.json","examples/sample_media_library_manifest.json","sample manifest"),
    ("schemas/vision_analysis_record.schema.json","examples/sample_vision_analysis_record.json","sample vision-analysis record"),
    ("schemas/entity_taxonomy.schema.json","examples/sample_entity_taxonomy.json","sample entity taxonomy"),
    ("schemas/visual_requirement_manifest.schema.json","examples/sample_visual_requirement_manifest.json","sample visual requirement"),
    ("schemas/asset_match_report.schema.json","examples/sample_asset_match_report.json","sample asset match report"),
    ("schemas/visual_placement_manifest.schema.json","examples/sample_visual_placement_manifest.json","sample visual placement")
]
try:
    from jsonschema import Draft202012Validator, FormatChecker
    for schema_rel, instance_rel, label in schema_pairs:
        schema=json.loads((ROOT/schema_rel).read_text(encoding="utf-8"))
        instance=json.loads((ROOT/instance_rel).read_text(encoding="utf-8"))
        validator=Draft202012Validator(schema,format_checker=FormatChecker())
        for err in validator.iter_errors(instance):
            fail(f"{label} schema error at {list(err.path)}: {err.message}")
except ImportError:
    WARNINGS.append("jsonschema is not installed; Draft 2020-12 example validation skipped.")

# Cross-record sample invariants.
try:
    catalog=json.loads((ROOT/"examples/sample_media_asset_catalog.json").read_text(encoding="utf-8"))
    assets=catalog["assets"]
    entities=catalog["entities"]
    ids=[a["image_id"] for a in assets]
    entity_ids=[e["entity_id"] for e in entities]
    if len(ids)!=len(set(ids)):
        fail("Duplicate image_id in sample catalog")
    if len(entity_ids)!=len(set(entity_ids)):
        fail("Duplicate entity_id in sample catalog")
    known_entities=set(entity_ids)
    occurrence_ids=set()
    for asset in assets:
        local_occ={o["source_occurrence_id"] for o in asset.get("source_occurrences",[])}
        for oid in local_occ:
            if oid in occurrence_ids:
                fail(f"Duplicate source_occurrence_id: {oid}")
            occurrence_ids.add(oid)
        for link in asset.get("entity_links",[]):
            if link["entity_id"] not in known_entities:
                fail(f"{asset['image_id']} references missing entity {link['entity_id']}")
            if link.get("source_occurrence_id") and link["source_occurrence_id"] not in local_occ:
                fail(f"{asset['image_id']} link points to a non-local occurrence")
        if "intrinsic_qualification" not in asset:
            fail(f"{asset['image_id']} missing intrinsic_qualification")
        cls=asset.get("classification",{})
        if cls.get("primary_dimension_id") in cls.get("secondary_dimension_ids",[]):
            fail(f"{asset['image_id']} repeats primary dimension as secondary")
    product_b=[l for a in assets for l in a.get("entity_links",[]) if l["entity_id"]=="ENT-PRODUCT-B"]
    if not product_b or not any(l["relationship"]=="mentions" for l in product_b):
        fail("Sample must demonstrate a Product B mentions-only relationship")
    manifest=json.loads((ROOT/"examples/sample_media_library_manifest.json").read_text(encoding="utf-8"))
    actual_hash=hashlib.sha256((ROOT/"examples/sample_media_asset_catalog.json").read_bytes()).hexdigest()
    if manifest.get("catalog_sha256")!=actual_hash:
        fail("Sample manifest catalog_sha256 does not match sample catalog bytes")
    md=read(ROOT/"examples/sample_media_asset_catalog.md")
    if not md.startswith("# Project Media Library"):
        fail("Navigation example must begin with Project Media Library H1")
    if re.search(r"^### IMG-[0-9]{6,} — ",md,re.M):
        fail("Navigation example must not dump full per-asset records")
    for heading in ("## 1. Library Overview","## 4. Asset Distribution by D Dimension","## 6. Entity Coverage Overview","## 7. Retrieval Instructions"):
        if heading not in md:
            fail(f"Navigation example missing {heading}")
    retrieval=json.loads((ROOT/"tests/retrieval_test_cases.json").read_text(encoding="utf-8"))
    if len(retrieval.get("cases",[]))!=30:
        fail("Retrieval benchmark must contain 30 test cases")
    acceptance=read(ROOT/"tests/acceptance_test_scenarios.md")
    for n in range(1,57):
        if f"### AT-{n:02d}" not in acceptance:
            fail(f"Acceptance scenario AT-{n:02d} missing")
except Exception as exc:
    fail(f"Sample invariant validation failed: {exc}")

if WARNINGS:
    print("WARNINGS:")
    for item in WARNINGS:
        print(" - "+item)
if ERRORS:
    print("FAIL:")
    for item in ERRORS:
        print(" - "+item)
    sys.exit(1)

print("PASS: required package files, SKILL reference routing, Markdown links, Python syntax and sample invariants.")
if not WARNINGS:
    print("PASS: all seven synthetic JSON examples validate against Draft 2020-12 schemas.")
print("PASS: 30 retrieval benchmark cases and AT-01 through AT-56 are present.")
