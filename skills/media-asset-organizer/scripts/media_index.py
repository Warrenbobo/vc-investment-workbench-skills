#!/usr/bin/env python3
"""Standard-library Media Asset SQLite/FTS5 index and retrieval helpers.

The SQLite store is canonical. The JSON catalog is a derived, read-only export.
No third-party runtime dependencies are required.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

INDEX_SCHEMA_VERSION = "1.2.0"
INDEX_FILENAME = "media_asset_index.sqlite"
CATALOG_FILENAME = "media_asset_catalog.json"
MANIFEST_FILENAME = "media_library_manifest.json"


class MediaIndexError(RuntimeError):
    pass


class StaleIndexError(MediaIndexError):
    pass


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise MediaIndexError(f"Cannot read JSON file {path}: {exc}") from exc


def write_json_atomic(path: Path, obj: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(obj, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise


def normalize_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (list, tuple, set)):
        return " ".join(normalize_text(x) for x in value)
    return str(value).strip()


def clip_text(value: Any, max_chars: int) -> str:
    text=normalize_text(value)
    if len(text)<=max_chars:
        return text
    return text[:max_chars-1].rstrip()+"…"


def _entity_text(entity: dict[str, Any]) -> str:
    return " ".join([normalize_text(entity.get("canonical_name"))] + [
        normalize_text(x) for x in entity.get("aliases", [])
    ])


def _doc_key(occ: dict[str, Any]) -> str | None:
    path = normalize_text(occ.get("source_document_path"))
    artifact = normalize_text(occ.get("source_artifact_id"))
    version = normalize_text(occ.get("source_version"))
    name = normalize_text(occ.get("source_document_name"))
    if not any((path, artifact, name)):
        return None
    # Prefer stable parser/source artifact identity, while retaining path/version
    # to distinguish document revisions when artifact IDs are absent.
    return "\x1f".join([artifact, version, path, name])


def _document_id(key: str) -> str:
    return "DOC-" + hashlib.sha256(key.encode("utf-8")).hexdigest()[:20].upper()


def _link_id(link: dict[str, Any], image_id: str, ordinal: int) -> str:
    basis = "\x1f".join([
        image_id, normalize_text(link.get("entity_id")),
        normalize_text(link.get("relationship")),
        normalize_text(link.get("source_occurrence_id")),
        str(ordinal)
    ])
    return "LNK-" + hashlib.sha256(basis.encode("utf-8")).hexdigest()[:20].upper()


def fts_capabilities(conn: sqlite3.Connection) -> dict[str, str]:
    status = {"unicode61": "unavailable", "trigram": "unavailable"}
    for key, tokenizer in (("unicode61", "unicode61"), ("trigram", "trigram")):
        table = "fts_probe_" + key
        try:
            conn.execute(f"CREATE VIRTUAL TABLE temp.{table} USING fts5(content, tokenize='{tokenizer}')")
            conn.execute(f"DROP TABLE temp.{table}")
            status[key] = "available"
        except sqlite3.Error:
            status[key] = "unavailable"
    return status


def _create_schema(conn: sqlite3.Connection, fts: dict[str, str]) -> None:
    conn.executescript("""
    PRAGMA foreign_keys = ON;
    CREATE TABLE index_metadata (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
    );
    CREATE TABLE assets (
        image_id TEXT PRIMARY KEY,
        asset_status TEXT NOT NULL,
        image_path TEXT NOT NULL,
        image_path_type TEXT NOT NULL,
        file_name TEXT NOT NULL,
        content_hash TEXT,
        content_type TEXT NOT NULL,
        title TEXT NOT NULL,
        main_subject TEXT NOT NULL,
        content_description TEXT NOT NULL,
        evidence_role TEXT NOT NULL,
        primary_dimension_id TEXT,
        classification_status TEXT NOT NULL,
        memo_value INTEGER,
        deck_value INTEGER,
        technical_visual_status TEXT NOT NULL,
        file_integrity_status TEXT NOT NULL,
        resolution_assessment TEXT NOT NULL,
        subject_completeness TEXT NOT NULL,
        identity_confidence TEXT NOT NULL,
        provenance_status TEXT NOT NULL,
        usage_restriction_status TEXT NOT NULL,
        readability TEXT NOT NULL,
        visual_quality TEXT NOT NULL,
        reusability TEXT NOT NULL,
        vision_analysis_status TEXT NOT NULL,
        full_record TEXT NOT NULL DEFAULT '{}'
    );
    CREATE INDEX idx_assets_dimension ON assets(primary_dimension_id);
    CREATE INDEX idx_assets_content_type ON assets(content_type);
    CREATE INDEX idx_assets_status ON assets(asset_status, vision_analysis_status);
    CREATE INDEX idx_assets_value ON assets(memo_value, deck_value);
    CREATE INDEX idx_assets_intrinsic_status ON assets(technical_visual_status);
    CREATE INDEX idx_assets_hash ON assets(content_hash);

    CREATE TABLE source_documents (
        document_id TEXT PRIMARY KEY,
        source_key TEXT NOT NULL UNIQUE,
        source_document_path TEXT,
        source_document_name TEXT,
        source_artifact_id TEXT,
        source_version TEXT,
        source_document_type TEXT,
        source_document_year INTEGER,
        reporting_period TEXT
    );
    CREATE INDEX idx_documents_type_year ON source_documents(source_document_type, source_document_year);
    CREATE INDEX idx_documents_artifact ON source_documents(source_artifact_id);

    CREATE TABLE asset_occurrences (
        source_occurrence_id TEXT PRIMARY KEY,
        image_id TEXT NOT NULL REFERENCES assets(image_id) ON DELETE CASCADE,
        document_id TEXT REFERENCES source_documents(document_id),
        image_file_path TEXT NOT NULL,
        source_document_path TEXT,
        source_document_name TEXT,
        source_artifact_id TEXT,
        source_version TEXT,
        source_page_number INTEGER,
        source_page_label TEXT,
        source_locator TEXT,
        extraction_method TEXT NOT NULL,
        source_document_type TEXT,
        source_document_year INTEGER,
        reporting_period TEXT
    );
    CREATE INDEX idx_occurrences_image ON asset_occurrences(image_id);
    CREATE INDEX idx_occurrences_document ON asset_occurrences(document_id);
    CREATE INDEX idx_occurrences_page ON asset_occurrences(source_page_number);

    CREATE TABLE entities (
        entity_id TEXT PRIMARY KEY,
        entity_type TEXT NOT NULL,
        canonical_name TEXT NOT NULL,
        description TEXT,
        status TEXT NOT NULL,
        full_record TEXT NOT NULL DEFAULT '{}'
    );
    CREATE INDEX idx_entities_type ON entities(entity_type);
    CREATE INDEX idx_entities_name ON entities(canonical_name);

    CREATE TABLE entity_aliases (
        entity_id TEXT NOT NULL REFERENCES entities(entity_id) ON DELETE CASCADE,
        alias TEXT NOT NULL,
        normalized_alias TEXT NOT NULL,
        PRIMARY KEY(entity_id, normalized_alias)
    );
    CREATE INDEX idx_alias_normalized ON entity_aliases(normalized_alias);

    CREATE TABLE asset_entity_links (
        link_id TEXT PRIMARY KEY,
        image_id TEXT NOT NULL REFERENCES assets(image_id) ON DELETE CASCADE,
        entity_id TEXT NOT NULL REFERENCES entities(entity_id) ON DELETE CASCADE,
        relationship TEXT NOT NULL,
        confidence REAL NOT NULL,
        link_status TEXT NOT NULL,
        evidence_basis TEXT NOT NULL,
        source_occurrence_id TEXT REFERENCES asset_occurrences(source_occurrence_id),
        review_result TEXT,
        review_comment TEXT
    );
    CREATE INDEX idx_links_entity ON asset_entity_links(entity_id, relationship);
    CREATE INDEX idx_links_image ON asset_entity_links(image_id);

    CREATE TABLE asset_dimensions (
        image_id TEXT NOT NULL REFERENCES assets(image_id) ON DELETE CASCADE,
        dimension_id TEXT NOT NULL,
        is_primary INTEGER NOT NULL CHECK(is_primary IN (0,1)),
        PRIMARY KEY(image_id, dimension_id)
    );
    CREATE INDEX idx_dimensions_dimension ON asset_dimensions(dimension_id, is_primary);

    CREATE TABLE asset_tags (
        image_id TEXT NOT NULL REFERENCES assets(image_id) ON DELETE CASCADE,
        tag TEXT NOT NULL,
        normalized_tag TEXT NOT NULL,
        tag_type TEXT NOT NULL DEFAULT 'descriptive',
        PRIMARY KEY(image_id, normalized_tag, tag_type)
    );
    CREATE INDEX idx_tags_normalized ON asset_tags(normalized_tag);
    """)
    if fts["unicode61"] == "available":
        conn.execute("""
        CREATE VIRTUAL TABLE asset_fts_unicode USING fts5(
            image_id UNINDEXED, title, main_subject, content_description,
            observed_content, interpretation, key_information, context_description,
            tags, entity_text, source_text, tokenize='unicode61'
        )
        """)
    if fts["trigram"] == "available":
        conn.execute("""
        CREATE VIRTUAL TABLE asset_fts_trigram USING fts5(
            image_id UNINDEXED, title, main_subject, content_description,
            observed_content, interpretation, key_information, context_description,
            tags, entity_text, source_text, tokenize='trigram'
        )
        """)


def _asset_row(asset: dict[str, Any]) -> tuple[Any, ...]:
    desc = asset.get("description") or {}
    classification = asset.get("classification") or {}
    value = asset.get("value_assessment") or {}
    memo = (value.get("memo") or {}).get("score")
    deck = (value.get("deck") or {}).get("score")
    quality = asset.get("quality") or {}
    intrinsic = asset.get("intrinsic_qualification") or {}
    processing = asset.get("processing") or {}
    return (
        asset["image_id"], asset.get("asset_status", "active"),
        asset.get("image_path", ""), asset.get("image_path_type", "unknown"),
        asset.get("file_name", ""), asset.get("content_hash"),
        desc.get("content_type", "unknown"), desc.get("title", ""),
        desc.get("main_subject", ""), desc.get("content_description", ""),
        desc.get("evidence_role", "unknown"),
        classification.get("primary_dimension_id"), classification.get("status", "unclassified"),
        memo, deck, intrinsic.get("technical_visual_status", "unassessed"),
        intrinsic.get("file_integrity_status", "not_checked"),
        intrinsic.get("resolution_assessment", "unknown"),
        intrinsic.get("subject_completeness", "unknown"),
        intrinsic.get("identity_confidence", "unknown"),
        intrinsic.get("provenance_status", "unknown"),
        intrinsic.get("usage_restriction_status", "unknown"),
        quality.get("readability", "unknown"), quality.get("visual_quality", "unknown"),
        quality.get("reusability", "unknown"), processing.get("vision_analysis_status", "pending")
    )


def validate_catalog_contract(catalog: dict[str, Any]) -> None:
    if catalog.get("schema_version") not in ("1.1.0", "1.2.0"):
        raise MediaIndexError("Catalog schema_version must be 1.1.0 or 1.2.0.")
    if not isinstance(catalog.get("assets"), list) or not isinstance(catalog.get("entities"), list):
        raise MediaIndexError("Catalog must contain assets and entities arrays.")
    entity_ids=[e.get("entity_id") for e in catalog["entities"]]
    if None in entity_ids or len(entity_ids)!=len(set(entity_ids)):
        raise MediaIndexError("Entity IDs must be present and unique.")
    asset_ids=[a.get("image_id") for a in catalog["assets"]]
    if None in asset_ids or len(asset_ids)!=len(set(asset_ids)):
        raise MediaIndexError("Image IDs must be present and unique.")
    known_entities=set(entity_ids)
    allowed_entity_types={
        "company","product","product_series","brand","customer","award",
        "qualification_or_certification","factory_or_site","equipment","technology",
        "application_scenario","market_segment","industry","competitor","business_model"
    }
    for entity in catalog["entities"]:
        if entity.get("entity_type") not in allowed_entity_types:
            raise MediaIndexError(f"Unsupported entity_type for {entity.get('entity_id')}: {entity.get('entity_type')}")
    occurrence_ids=set()
    for asset in catalog["assets"]:
        local_occ={o.get("source_occurrence_id") for o in asset.get("source_occurrences",[])}
        for oid in local_occ:
            if not oid or oid in occurrence_ids:
                raise MediaIndexError(f"Source occurrence IDs must be present and globally unique: {oid}")
            occurrence_ids.add(oid)
        seen_links=set()
        for link in asset.get("entity_links",[]):
            if link.get("entity_id") not in known_entities:
                raise MediaIndexError(f"{asset.get('image_id')} references unknown entity {link.get('entity_id')}")
            link_key=(link.get("entity_id"),link.get("relationship"),link.get("source_occurrence_id"))
            if link_key in seen_links:
                raise MediaIndexError(f"{asset.get('image_id')} contains a duplicate asset-entity link: {link_key}")
            seen_links.add(link_key)
            if not link.get("evidence_basis"):
                raise MediaIndexError(f"{asset.get('image_id')} entity link has no evidence_basis.")
            confidence=link.get("confidence")
            if not isinstance(confidence,(int,float)) or confidence<0 or confidence>1:
                raise MediaIndexError(f"{asset.get('image_id')} entity link confidence must be between 0 and 1.")
            source_occ=link.get("source_occurrence_id")
            if source_occ and source_occ not in local_occ:
                raise MediaIndexError(f"{asset.get('image_id')} entity link references an occurrence outside its own record: {source_occ}")
        classification=asset.get("classification",{})
        primary=classification.get("primary_dimension_id")
        if primary and primary in classification.get("secondary_dimension_ids",[]):
            raise MediaIndexError(f"{asset.get('image_id')} repeats primary dimension as secondary.")
        intrinsic=asset.get("intrinsic_qualification")
        if not isinstance(intrinsic,dict):
            raise MediaIndexError(f"{asset.get('image_id')} is missing intrinsic_qualification.")
        if not isinstance(asset.get("entity_links"),list):
            raise MediaIndexError(f"{asset.get('image_id')} must contain an entity_links array.")
        if not asset.get("source_occurrences"):
            raise MediaIndexError(f"{asset.get('image_id')} must retain at least one source occurrence.")
    # Full Draft 2020-12 validation is opportunistic; indexing itself remains
    # standard-library-only when jsonschema is not installed.
    schema_path=Path(__file__).resolve().parents[1]/"schemas"/"media_asset_catalog.schema.json"
    try:
        import jsonschema
        schema=json.loads(schema_path.read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator(schema,format_checker=jsonschema.FormatChecker()).validate(catalog)
    except ImportError:
        pass
    except Exception as exc:
        raise MediaIndexError(f"Catalog JSON Schema validation failed: {exc}") from exc


def build_index(catalog_path: Path, manifest_path: Path | None = None, output_path: Path | None = None) -> dict[str, Any]:
    catalog_path = catalog_path.resolve()
    if not catalog_path.is_file():
        raise MediaIndexError(f"Catalog not found: {catalog_path}")
    catalog_bytes = catalog_path.read_bytes()
    catalog_hash = hashlib.sha256(catalog_bytes).hexdigest()
    try:
        catalog = json.loads(catalog_bytes.decode("utf-8"))
    except Exception as exc:
        raise MediaIndexError(f"Catalog JSON is invalid: {exc}") from exc
    validate_catalog_contract(catalog)
    manifest_data=None
    if manifest_path:
        manifest_path=manifest_path.resolve()
        manifest_data=read_json(manifest_path)
        if manifest_data.get("schema_version") != "1.2.0":
            raise MediaIndexError("Manifest schema_version must be 1.2.0; migrate the v1.0 manifest first.")
        if manifest_data.get("project_id") != catalog.get("project_id"):
            raise MediaIndexError("Manifest and catalog project_id do not match.")
        if manifest_data.get("write_authorization") != "confirmed":
            raise MediaIndexError("Manifest does not confirm write authorization for the Media Library.")
        manifest_schema_path=Path(__file__).resolve().parents[1]/"schemas"/"media_library_manifest.schema.json"
        try:
            import jsonschema
            manifest_schema=json.loads(manifest_schema_path.read_text(encoding="utf-8"))
            jsonschema.Draft202012Validator(manifest_schema,format_checker=jsonschema.FormatChecker()).validate(manifest_data)
        except ImportError:
            pass
        except Exception as exc:
            raise MediaIndexError(f"Manifest JSON Schema validation failed: {exc}") from exc
    if output_path is None:
        if manifest_data and manifest_data.get("library_root"):
            output_path = Path(manifest_data["library_root"]) / INDEX_FILENAME
        else:
            output_path = catalog_path.parent / INDEX_FILENAME
    output_path = output_path.resolve()
    if manifest_data:
        library_root_value=manifest_data.get("library_root")
        if not library_root_value:
            raise MediaIndexError("Manifest library_root is required to build the index.")
        library_root_path=Path(library_root_value)
        if not library_root_path.is_absolute():
            raise MediaIndexError("Manifest library_root must be resolved to an absolute path before index persistence.")
        library_root_path=library_root_path.resolve(strict=False)
        def within_library(path: Path) -> bool:
            resolved=path.resolve(strict=False)
            return resolved==library_root_path or library_root_path in resolved.parents
        if not within_library(catalog_path):
            raise MediaIndexError("Catalog path is outside the manifest library_root.")
        if manifest_path and not within_library(manifest_path):
            raise MediaIndexError("Manifest path is outside its declared library_root.")
        if not within_library(output_path):
            raise MediaIndexError("Index output path is outside the authorized library_root.")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fd, temp_name = tempfile.mkstemp(prefix=".media-index-", suffix=".sqlite.tmp", dir=str(output_path.parent))
    os.close(fd)
    temp_path = Path(temp_name)
    try:
        conn = sqlite3.connect(str(temp_path))
        conn.execute("PRAGMA foreign_keys = ON")
        fts = fts_capabilities(conn)
        _create_schema(conn, fts)

        entity_by_id: dict[str, dict[str, Any]] = {}
        for entity in catalog["entities"]:
            eid = entity["entity_id"]
            if eid in entity_by_id:
                raise MediaIndexError(f"Duplicate entity_id in catalog: {eid}")
            entity_by_id[eid] = entity
            conn.execute(
                "INSERT INTO entities(entity_id,entity_type,canonical_name,description,status,full_record) VALUES(?,?,?,?,?,?)",
                (eid, entity["entity_type"], entity["canonical_name"], entity.get("description"), entity.get("status","active"),
                 json.dumps(entity, ensure_ascii=False))
            )
            seen_aliases = set()
            for alias in entity.get("aliases", []):
                normalized = alias.casefold().strip()
                if normalized and normalized not in seen_aliases:
                    conn.execute(
                        "INSERT INTO entity_aliases(entity_id,alias,normalized_alias) VALUES(?,?,?)",
                        (eid, alias, normalized)
                    )
                    seen_aliases.add(normalized)

        asset_ids = set()
        occurrence_ids = set()
        asset_count = 0
        occurrence_count = 0
        for asset in catalog["assets"]:
            image_id = asset["image_id"]
            if image_id in asset_ids:
                raise MediaIndexError(f"Duplicate image_id in catalog: {image_id}")
            asset_ids.add(image_id)
            conn.execute(
                """INSERT INTO assets(
                image_id,asset_status,image_path,image_path_type,file_name,content_hash,
                content_type,title,main_subject,content_description,evidence_role,
                primary_dimension_id,classification_status,memo_value,deck_value,
                technical_visual_status,file_integrity_status,resolution_assessment,
                subject_completeness,identity_confidence,provenance_status,
                usage_restriction_status,readability,visual_quality,reusability,vision_analysis_status,
                full_record
                ) VALUES(""" + ",".join(["?"]*27) + ")",
                _asset_row(asset) + (json.dumps(asset, ensure_ascii=False),)
            )
            asset_count += 1
            occs = asset.get("source_occurrences", [])
            for occ in occs:
                oid = occ["source_occurrence_id"]
                if oid in occurrence_ids:
                    raise MediaIndexError(f"Duplicate source_occurrence_id in catalog: {oid}")
                occurrence_ids.add(oid)
                key = _doc_key(occ)
                doc_id = _document_id(key) if key else None
                if key:
                    conn.execute(
                        """INSERT OR IGNORE INTO source_documents(
                        document_id,source_key,source_document_path,source_document_name,
                        source_artifact_id,source_version,source_document_type,
                        source_document_year,reporting_period
                        ) VALUES(?,?,?,?,?,?,?,?,?)""",
                        (doc_id, key, occ.get("source_document_path"), occ.get("source_document_name"),
                         occ.get("source_artifact_id"), occ.get("source_version"),
                         occ.get("source_document_type"), occ.get("source_document_year"),
                         occ.get("reporting_period"))
                    )
                    # Fill optional metadata when an earlier occurrence left it blank.
                    conn.execute(
                        """UPDATE source_documents SET
                        source_document_type=COALESCE(source_document_type, ?),
                        source_document_year=COALESCE(source_document_year, ?),
                        reporting_period=COALESCE(reporting_period, ?)
                        WHERE document_id=?""",
                        (occ.get("source_document_type"), occ.get("source_document_year"),
                         occ.get("reporting_period"), doc_id)
                    )
                conn.execute(
                    """INSERT INTO asset_occurrences(
                    source_occurrence_id,image_id,document_id,image_file_path,source_document_path,
                    source_document_name,source_artifact_id,source_version,source_page_number,
                    source_page_label,source_locator,extraction_method,source_document_type,
                    source_document_year,reporting_period
                    ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (oid,image_id,doc_id,occ.get("image_file_path",asset.get("image_path","")),
                     occ.get("source_document_path"),occ.get("source_document_name"),
                     occ.get("source_artifact_id"),occ.get("source_version"),
                     occ.get("source_page_number"),occ.get("source_page_label"),
                     occ.get("source_locator"),occ.get("extraction_method","unknown"),
                     occ.get("source_document_type"),occ.get("source_document_year"),
                     occ.get("reporting_period"))
                )
                occurrence_count += 1

            classif = asset.get("classification") or {}
            dims = []
            primary = classif.get("primary_dimension_id")
            if primary:
                dims.append((primary,1))
            for secondary in classif.get("secondary_dimension_ids", []):
                if secondary != primary:
                    dims.append((secondary,0))
            for dimension_id, is_primary in dims:
                conn.execute(
                    "INSERT INTO asset_dimensions(image_id,dimension_id,is_primary) VALUES(?,?,?)",
                    (image_id,dimension_id,is_primary)
                )

            tags = classif.get("tags", [])
            for tag in tags:
                normalized = normalize_text(tag).casefold()
                if normalized:
                    conn.execute(
                        "INSERT OR IGNORE INTO asset_tags(image_id,tag,normalized_tag,tag_type) VALUES(?,?,?,?)",
                        (image_id,tag,normalized,"descriptive")
                    )

            entity_text_parts = []
            for link_index, link in enumerate(asset.get("entity_links", [])):
                eid = link["entity_id"]
                if eid not in entity_by_id:
                    raise MediaIndexError(f"{image_id} references unknown entity_id {eid}")
                source_occ_id = link.get("source_occurrence_id")
                if source_occ_id and source_occ_id not in occurrence_ids and not any(
                    o.get("source_occurrence_id")==source_occ_id for o in occs
                ):
                    raise MediaIndexError(f"{image_id} entity link references unknown occurrence {source_occ_id}")
                link_id = _link_id(link,image_id,link_index)
                conn.execute(
                    """INSERT INTO asset_entity_links(
                    link_id,image_id,entity_id,relationship,confidence,link_status,evidence_basis,
                    source_occurrence_id,review_result,review_comment
                    ) VALUES(?,?,?,?,?,?,?,?,?,?)""",
                    (link_id,image_id,eid,link["relationship"],link["confidence"],
                     link["link_status"],link["evidence_basis"],source_occ_id,
                     link.get("review_result"), link.get("review_comment"))
                )
                entity_text_parts.append(_entity_text(entity_by_id[eid]))
            entity_text = " ".join(entity_text_parts)
            source_text = " ".join(
                " ".join([normalize_text(o.get("source_document_name")),
                          normalize_text(o.get("source_document_path")),
                          normalize_text(o.get("source_locator")),
                          normalize_text(o.get("source_document_type")),
                          normalize_text(o.get("source_document_year"))])
                for o in occs
            )
            observed = normalize_text((asset.get("description") or {}).get("observed_content", []))
            interpretation = normalize_text((asset.get("description") or {}).get("interpretation", []))
            key_info = normalize_text((asset.get("description") or {}).get("key_information", []))
            tag_text = normalize_text(tags)
            desc = asset.get("description") or {}
            fts_values = (
                image_id, desc.get("title",""), desc.get("main_subject",""),
                desc.get("content_description",""), observed, interpretation,
                key_info, desc.get("context_description",""), tag_text, entity_text, source_text
            )
            if fts["unicode61"] == "available":
                conn.execute(
                    """INSERT INTO asset_fts_unicode(
                    image_id,title,main_subject,content_description,observed_content,
                    interpretation,key_information,context_description,tags,entity_text,source_text
                    ) VALUES(?,?,?,?,?,?,?,?,?,?,?)""", fts_values
                )
            if fts["trigram"] == "available":
                conn.execute(
                    """INSERT INTO asset_fts_trigram(
                    image_id,title,main_subject,content_description,observed_content,
                    interpretation,key_information,context_description,tags,entity_text,source_text
                    ) VALUES(?,?,?,?,?,?,?,?,?,?,?)""", fts_values
                )

        metadata = {
            "index_schema_version": INDEX_SCHEMA_VERSION,
            "project_id": str(catalog.get("project_id","")),
            "catalog_version": str(catalog.get("catalog_version","")),
            "catalog_sha256": catalog_hash,
            "built_at": utc_now(),
            "asset_count": str(asset_count),
            "occurrence_count": str(occurrence_count),
            "entity_count": str(len(entity_by_id)),
            "fts5_unicode61_status": fts["unicode61"],
            "fts5_trigram_status": fts["trigram"]
        }
        conn.executemany("INSERT INTO index_metadata(key,value) VALUES(?,?)", metadata.items())
        conn.commit()
        fk_errors = conn.execute("PRAGMA foreign_key_check").fetchall()
        integrity = conn.execute("PRAGMA integrity_check").fetchone()[0]
        if fk_errors:
            raise MediaIndexError(f"Foreign key check failed: {fk_errors[:5]}")
        if integrity != "ok":
            raise MediaIndexError(f"SQLite integrity_check failed: {integrity}")
        conn.close()
        os.replace(temp_path, output_path)
    except Exception:
        try:
            if temp_path.exists():
                temp_path.unlink()
        except OSError:
            pass
        raise

    result = {
        "index_path": str(output_path),
        "catalog_sha256": catalog_hash,
        "asset_count": asset_count,
        "occurrence_count": occurrence_count,
        "entity_count": len(entity_by_id),
        "fts5_unicode61_status": fts["unicode61"],
        "fts5_trigram_status": fts["trigram"],
        "index_status": "current"
    }
    if manifest_path:
        manifest = manifest_data
        manifest["index_file"] = output_path.name
        manifest["index_schema_version"] = INDEX_SCHEMA_VERSION
        manifest["index_status"] = "current"
        manifest["catalog_sha256"] = catalog_hash
        manifest["index_built_at"] = metadata["built_at"]
        manifest["indexed_asset_count"] = asset_count
        manifest["indexed_occurrence_count"] = occurrence_count
        manifest["indexed_entity_count"] = len(entity_by_id)
        if fts["unicode61"] == "available" and fts["trigram"] == "available":
            manifest["fts5_status"] = "available"
        elif fts["unicode61"] == "available" or fts["trigram"] == "available":
            manifest["fts5_status"] = "partial"
        else:
            manifest["fts5_status"] = "unavailable"
        manifest["fts5_unicode61_status"] = fts["unicode61"]
        manifest["fts5_trigram_status"] = fts["trigram"]
        manifest["updated_at"] = utc_now()
        write_json_atomic(manifest_path, manifest)
        result["manifest_updated"] = True
        result["fts5_status"] = manifest["fts5_status"]
    else:
        result["manifest_updated"] = False
    return result


def read_index_metadata(conn: sqlite3.Connection) -> dict[str, str]:
    try:
        return dict(conn.execute("SELECT key,value FROM index_metadata").fetchall())
    except sqlite3.Error as exc:
        raise MediaIndexError(f"Not a valid media asset index: {exc}") from exc


def export_json(sqlite_path: Path, json_path: Path) -> dict[str, Any]:
    """Dump the canonical SQLite into a derived JSON export and record the export hash."""
    conn = sqlite3.connect(str(sqlite_path))
    conn.row_factory = sqlite3.Row
    meta = dict(conn.execute("SELECT key,value FROM index_metadata").fetchall())
    entities = [json.loads(r["full_record"]) for r in conn.execute("SELECT full_record FROM entities ORDER BY entity_id")]
    assets = [json.loads(r["full_record"]) for r in conn.execute("SELECT full_record FROM assets ORDER BY image_id")]
    catalog = {
        "schema_version": "1.2.0",
        "project_id": meta.get("project_id", ""),
        "catalog_version": "1.2.0",
        "generated_at": utc_now(),
        "taxonomy_version": meta.get("taxonomy_version", "1.0.0"),
        "entities": entities,
        "assets": assets,
    }
    write_json_atomic(json_path, catalog)
    export_hash = sha256_file(json_path)
    conn.execute("INSERT OR REPLACE INTO index_metadata(key,value) VALUES('catalog_sha256',?)", (export_hash,))
    conn.commit()
    conn.close()
    return {"assets": len(assets), "entities": len(entities), "export_sha256": export_hash}


def check_index_status(index_path: Path, catalog_path: Path | None = None, manifest_path: Path | None = None) -> dict[str, Any]:
    if not index_path.is_file():
        return {"index_status":"missing","reason":"SQLite index file does not exist."}
    try:
        conn = sqlite3.connect(str(index_path))
        meta = read_index_metadata(conn)
        conn.close()
    except Exception as exc:
        return {"index_status":"corrupted","reason":str(exc)}
    if meta.get("index_schema_version") != INDEX_SCHEMA_VERSION:
        return {"index_status":"unsupported","reason":"Index schema version is not supported.","metadata":meta}
    result: dict[str, Any] = {
        "index_status":"current","metadata":meta,
        "reason":"Index schema version matches the canonical store.",
    }
    # v1.2: the SQLite is canonical; the JSON export is derived. Export staleness is
    # informational only and never blocks retrieval.
    if catalog_path is not None:
        if not catalog_path.is_file():
            result["export_status"] = "missing"
        else:
            actual_hash = sha256_file(catalog_path)
            result["export_status"] = "current" if actual_hash == meta.get("catalog_sha256") else "stale"
            result["export_sha256"] = actual_hash
    if manifest_path is not None and manifest_path.is_file():
        try:
            manifest = read_json(manifest_path)
            result["manifest_export_status"] = (
                "current" if manifest.get("catalog_sha256") == meta.get("catalog_sha256") else "stale"
            )
        except Exception as exc:
            result["manifest_read_error"] = str(exc)
    return result


def _fts_search(conn: sqlite3.Connection, query: str, table: str) -> list[tuple[str,float]]:
    # Quoted phrase and bound parameter prevent user input from becoming FTS syntax.
    phrase = '"' + query.replace('"','""') + '"'
    try:
        rows = conn.execute(
            f"SELECT image_id, bm25({table}) AS rank FROM {table} WHERE {table} MATCH ? ORDER BY rank LIMIT 5000",
            (phrase,)
        ).fetchall()
        return [(r[0], float(r[1])) for r in rows]
    except sqlite3.Error:
        return []


def _build_filters(filters: dict[str, Any], entity_ids: list[str] | None, relationship_types: list[str] | None):
    clauses = []
    params: list[Any] = []
    def in_clause(expr: str, values: Any):
        nonlocal clauses, params
        if values is None:
            return
        vals = values if isinstance(values, list) else [values]
        vals = [v for v in vals if v is not None]
        if not vals:
            clauses.append("1=0")
            return
        clauses.append(expr + " IN (" + ",".join(["?"]*len(vals)) + ")")
        params.extend(vals)

    in_clause("a.asset_status", filters.get("asset_status"))
    in_clause("a.content_type", filters.get("content_types") or filters.get("content_type"))
    in_clause("a.primary_dimension_id", filters.get("primary_dimension"))
    in_clause("a.technical_visual_status", filters.get("technical_visual_status"))
    in_clause("a.vision_analysis_status", filters.get("vision_analysis_status"))
    in_clause("a.evidence_role", filters.get("evidence_role"))
    if filters.get("memo_value_min") is not None:
        clauses.append("a.memo_value >= ?"); params.append(filters["memo_value_min"])
    if filters.get("deck_value_min") is not None:
        clauses.append("a.deck_value >= ?"); params.append(filters["deck_value_min"])
    if filters.get("entity_type"):
        clauses.append("EXISTS (SELECT 1 FROM asset_entity_links l JOIN entities e ON e.entity_id=l.entity_id WHERE l.image_id=a.image_id AND e.entity_type=?)")
        params.append(filters["entity_type"])
    if entity_ids or relationship_types:
        link_conditions=["l.image_id=a.image_id"]
        if entity_ids:
            vals=list(entity_ids)
            link_conditions.append("l.entity_id IN (" + ",".join(["?"]*len(vals)) + ")")
            params.extend(vals)
        if relationship_types:
            vals=list(relationship_types)
            link_conditions.append("l.relationship IN (" + ",".join(["?"]*len(vals)) + ")")
            params.extend(vals)
        clauses.append("EXISTS (SELECT 1 FROM asset_entity_links l WHERE " + " AND ".join(link_conditions) + ")")
    if filters.get("source_document_type") or filters.get("source_document_year") is not None:
        occurrence_conditions = [
            "EXISTS (SELECT 1 FROM asset_occurrences o",
            "LEFT JOIN source_documents d ON d.document_id=o.document_id",
            "WHERE o.image_id=a.image_id"
        ]
        if filters.get("source_document_type"):
            occurrence_conditions.append("AND COALESCE(o.source_document_type,d.source_document_type) = ?")
            params.append(filters["source_document_type"])
        if filters.get("source_document_year") is not None:
            occurrence_conditions.append("AND COALESCE(o.source_document_year,d.source_document_year) = ?")
            params.append(filters["source_document_year"])
        clauses.append(" ".join(occurrence_conditions) + ")")
    return (" WHERE " + " AND ".join(clauses)) if clauses else "", params


def _like_search(conn: sqlite3.Connection, query: str) -> list[tuple[str,float]]:
    pattern = "%" + query.replace("%","\\%").replace("_","\\_") + "%"
    rows = conn.execute("""
        SELECT DISTINCT a.image_id
        FROM assets a
        LEFT JOIN asset_tags t ON t.image_id=a.image_id
        LEFT JOIN asset_entity_links l ON l.image_id=a.image_id
        LEFT JOIN entities e ON e.entity_id=l.entity_id
        LEFT JOIN entity_aliases ea ON ea.entity_id=e.entity_id
        LEFT JOIN asset_occurrences o ON o.image_id=a.image_id
        LEFT JOIN source_documents d ON d.document_id=o.document_id
        WHERE a.title LIKE ? ESCAPE '\\'
           OR a.main_subject LIKE ? ESCAPE '\\'
           OR a.content_description LIKE ? ESCAPE '\\'
           OR a.file_name LIKE ? ESCAPE '\\'
           OR t.tag LIKE ? ESCAPE '\\'
           OR e.canonical_name LIKE ? ESCAPE '\\'
           OR ea.alias LIKE ? ESCAPE '\\'
           OR o.source_document_name LIKE ? ESCAPE '\\'
           OR o.source_document_path LIKE ? ESCAPE '\\'
           OR o.source_locator LIKE ? ESCAPE '\\'
           OR o.source_document_type LIKE ? ESCAPE '\\'
           OR CAST(o.source_document_year AS TEXT) LIKE ? ESCAPE '\\'
        LIMIT 5000
    """,(pattern,)*12).fetchall()
    return [(r[0], 0.0) for r in rows]


def search_assets(
    index_path: Path,
    catalog_path: Path,
    query: str | None = None,
    filters: dict[str, Any] | None = None,
    entity_ids: list[str] | None = None,
    relationship_types: list[str] | None = None,
    limit: int = 20,
    offset: int = 0
) -> dict[str, Any]:
    filters = filters or {}
    if limit < 1 or limit > 500:
        raise MediaIndexError("limit must be between 1 and 500.")
    if offset < 0:
        raise MediaIndexError("offset must be >= 0.")
    status = check_index_status(index_path, catalog_path)
    if status["index_status"] != "current":
        raise StaleIndexError(f"Index is {status['index_status']}: {status['reason']} Rebuild the index before retrieval.")
    conn = sqlite3.connect(str(index_path))
    conn.row_factory = sqlite3.Row
    meta = read_index_metadata(conn)
    methods: list[str] = []
    relevance: dict[str,float] = {}
    q = (query or "").strip()
    if q:
        if len(q) >= 3 and meta.get("fts5_trigram_status") == "available":
            methods.append("fts5_trigram")
            for image_id, rank in _fts_search(conn,q,"asset_fts_trigram"):
                relevance[image_id] = min(relevance.get(image_id,rank),rank)
        if meta.get("fts5_unicode61_status") == "available":
            methods.append("fts5_unicode61")
            for image_id, rank in _fts_search(conn,q,"asset_fts_unicode"):
                relevance[image_id] = min(relevance.get(image_id,rank),rank)
        if not relevance:
            methods.append("like_fallback")
            relevance = dict(_like_search(conn,q))
    else:
        methods.append("structured_sql")

    where, params = _build_filters(filters,entity_ids,relationship_types)
    if q and not relevance:
        conn.close()
        return {
            "query":q,"search_methods":methods,"total_matches":0,"results":[],
            "pagination":{"limit":limit,"offset":offset,"has_more":False},
            "index_status":"current","catalog_version":meta.get("catalog_version")
        }
    if q:
        conn.execute("CREATE TEMP TABLE query_hits(image_id TEXT PRIMARY KEY, rank REAL NOT NULL)")
        conn.executemany("INSERT OR REPLACE INTO query_hits(image_id,rank) VALUES(?,?)",relevance.items())
        from_clause=" FROM assets a JOIN query_hits qh ON qh.image_id=a.image_id"
        order="ORDER BY qh.rank ASC, CASE a.technical_visual_status WHEN 'usable' THEN 0 WHEN 'conditional' THEN 1 WHEN 'unassessed' THEN 2 ELSE 3 END, a.deck_value DESC, a.memo_value DESC, a.image_id"
    else:
        from_clause=" FROM assets a"
        order="ORDER BY CASE a.technical_visual_status WHEN 'usable' THEN 0 WHEN 'conditional' THEN 1 WHEN 'unassessed' THEN 2 ELSE 3 END, a.deck_value DESC, a.memo_value DESC, a.image_id"

    count = conn.execute("SELECT COUNT(*)"+from_clause+where,params).fetchone()[0]
    rows = conn.execute(
        "SELECT a.*"+from_clause+where+" "+order+" LIMIT ? OFFSET ?",
        params+[limit+1,offset]
    ).fetchall()
    has_more = len(rows)>limit
    rows = rows[:limit]
    results=[]
    for row in rows:
        image_id=row["image_id"]
        links=conn.execute("""
            SELECT l.entity_id,e.entity_type,e.canonical_name,l.relationship,l.confidence,l.link_status
            FROM asset_entity_links l JOIN entities e ON e.entity_id=l.entity_id
            WHERE l.image_id=? ORDER BY e.canonical_name
        """,(image_id,)).fetchall()
        occ_count=conn.execute("SELECT COUNT(*) FROM asset_occurrences WHERE image_id=?",(image_id,)).fetchone()[0]
        occs=conn.execute("""
            SELECT o.source_occurrence_id,o.source_document_name,o.source_document_path,
                   o.source_page_number,o.source_page_label,o.extraction_method
            FROM asset_occurrences o WHERE o.image_id=?
            ORDER BY o.source_document_name,o.source_page_number LIMIT 3
        """,(image_id,)).fetchall()
        result={
            "image_id":image_id,"title":clip_text(row["title"],160),
            "main_subject":clip_text(row["main_subject"],200),
            "content_type":row["content_type"],"primary_dimension_id":row["primary_dimension_id"],
            "technical_visual_status":row["technical_visual_status"],
            "vision_analysis_status":row["vision_analysis_status"],
            "memo_value":row["memo_value"],"deck_value":row["deck_value"],
            "entity_matches":[dict(x) for x in links[:5]],
            "entity_match_count":len(links),
            "source_occurrences":[dict(x) for x in occs],
            "source_occurrence_count":occ_count,
            "match_reason":"text_match" if q else "structured_filter_match"
        }
        results.append(result)
    conn.close()
    return {
        "query":q or None,"search_methods":methods,"total_matches":count,"results":results,
        "pagination":{"limit":limit,"offset":offset,"has_more":has_more},
        "index_status":"current","catalog_version":meta.get("catalog_version")
    }


def get_asset_details(catalog_path: Path, image_ids: list[str], include_occurrences: bool = False) -> dict[str, Any]:
    if not image_ids:
        raise MediaIndexError("At least one image_id is required.")
    if len(image_ids)>100:
        raise MediaIndexError("Request at most 100 image IDs per detail call.")
    catalog=read_json(catalog_path)
    by_id={a.get("image_id"):a for a in catalog.get("assets",[])}
    records=[]
    missing=[]
    for image_id in image_ids:
        if image_id in by_id:
            record=dict(by_id[image_id])
            if not include_occurrences:
                occs=record.pop("source_occurrences",[])
                record["source_occurrence_count"]=len(occs)
                record["source_occurrence_ids"]=[o.get("source_occurrence_id") for o in occs]
            records.append(record)
        else:
            missing.append(image_id)
    return {
        "project_id":catalog.get("project_id"),
        "catalog_version":catalog.get("catalog_version"),
        "requested_count":len(image_ids),
        "returned_count":len(records),
        "include_occurrences":include_occurrences,
        "missing_image_ids":missing,
        "assets":records
    }


def get_asset_occurrences(
    index_path: Path, image_id: str, catalog_path: Path | None = None,
    limit: int = 50, offset: int = 0
) -> dict[str, Any]:
    if limit < 1 or limit > 500:
        raise MediaIndexError("limit must be between 1 and 500.")
    if offset < 0:
        raise MediaIndexError("offset must be >= 0.")
    if catalog_path:
        status=check_index_status(index_path,catalog_path)
        if status["index_status"]!="current":
            raise StaleIndexError(f"Index is {status['index_status']}: {status['reason']}")
    conn=sqlite3.connect(str(index_path)); conn.row_factory=sqlite3.Row
    total=conn.execute("SELECT COUNT(*) FROM asset_occurrences WHERE image_id=?",(image_id,)).fetchone()[0]
    rows=conn.execute("""
        SELECT o.*,d.document_id AS normalized_document_id
        FROM asset_occurrences o LEFT JOIN source_documents d ON d.document_id=o.document_id
        WHERE o.image_id=? ORDER BY o.source_document_name,o.source_page_number
        LIMIT ? OFFSET ?
    """,(image_id,limit+1,offset)).fetchall()
    has_more=len(rows)>limit
    rows=rows[:limit]
    conn.close()
    return {"image_id":image_id,"total_occurrence_count":total,
            "occurrence_count":len(rows),"occurrences":[dict(r) for r in rows],
            "pagination":{"limit":limit,"offset":offset,"has_more":has_more}}


def get_entity_assets(index_path: Path, entity_id: str, relationship: str | None = None, limit: int = 100, offset: int = 0, catalog_path: Path | None = None) -> dict[str, Any]:
    if limit < 1 or limit > 500:
        raise MediaIndexError("limit must be between 1 and 500.")
    if offset < 0:
        raise MediaIndexError("offset must be >= 0.")
    if catalog_path:
        status=check_index_status(index_path,catalog_path)
        if status["index_status"]!="current":
            raise StaleIndexError(f"Index is {status['index_status']}: {status['reason']}")
    conn=sqlite3.connect(str(index_path)); conn.row_factory=sqlite3.Row
    params=[entity_id]
    clause="WHERE l.entity_id=?"
    if relationship:
        clause+=" AND l.relationship=?"; params.append(relationship)
    total=conn.execute("SELECT COUNT(DISTINCT l.image_id) FROM asset_entity_links l "+clause,params).fetchone()[0]
    rows=conn.execute("""
        SELECT a.image_id,a.title,a.content_type,a.primary_dimension_id,a.technical_visual_status,
               l.relationship,l.confidence,l.link_status,l.evidence_basis
        FROM asset_entity_links l JOIN assets a ON a.image_id=l.image_id
    """+clause+" ORDER BY a.deck_value DESC,a.memo_value DESC,a.image_id LIMIT ? OFFSET ?",params+[limit,offset]).fetchall()
    entity=conn.execute("SELECT entity_id,entity_type,canonical_name FROM entities WHERE entity_id=?",(entity_id,)).fetchone()
    conn.close()
    return {"entity":dict(entity) if entity else None,"total_matches":total,"results":[dict(r) for r in rows],
            "pagination":{"limit":limit,"offset":offset,"has_more":offset+len(rows)<total}}


def resolve_asset_path(manifest_path: Path, image_path: str, path_type: str = "absolute") -> dict[str, Any]:
    manifest=read_json(manifest_path)
    if path_type == "uri":
        return {"status":"unsupported_uri","reason":"URI-backed assets require a harness-specific resolver."}
    raw=Path(image_path)
    if raw.is_absolute():
        candidate=raw
    elif path_type == "library_relative":
        candidate=Path(manifest.get("library_root",""))/raw
    elif path_type == "project_relative":
        project_root=manifest.get("project_root")
        if not project_root:
            return {"status":"ambiguous_relative_path","reason":"Manifest does not define project_root; refusing to guess a base directory."}
        candidate=Path(project_root)/raw
    else:
        return {"status":"ambiguous_relative_path","reason":"Relative image path has no explicit, trusted base."}
    try:
        resolved=candidate.resolve(strict=False)
    except Exception as exc:
        return {"status":"invalid_path","reason":str(exc)}
    allowed=[]
    for root_info in manifest.get("source_roots",[])+manifest.get("parsed_roots",[]):
        if root_info.get("authorization_status")=="confirmed" and root_info.get("path_type")=="absolute":
            allowed.append(Path(root_info["path"]).resolve(strict=False))
    if manifest.get("read_authorization")=="confirmed" and manifest.get("library_root"):
        lib=Path(manifest["library_root"])
        if lib.is_absolute():
            allowed.append(lib.resolve(strict=False))
    if not any(resolved==r or r in resolved.parents for r in allowed):
        return {"status":"outside_authorized_roots","path":str(resolved),"reason":"Resolved path is outside confirmed project roots."}
    if not resolved.is_file():
        return {"status":"missing","path":str(resolved),"reason":"File does not exist or is not a regular file."}
    try:
        size=resolved.stat().st_size
    except OSError as exc:
        return {"status":"inaccessible","path":str(resolved),"reason":str(exc)}
    return {"status":"exists","path":str(resolved),"file_size_bytes":size}


def validate_index(index_path: Path, catalog_path: Path) -> dict[str, Any]:
    status=check_index_status(index_path,catalog_path)
    if status["index_status"]!="current":
        return {"valid":False,"index_status":status["index_status"],"errors":[status["reason"]]}
    catalog=read_json(catalog_path)
    conn=sqlite3.connect(str(index_path))
    errors=[]
    integrity=conn.execute("PRAGMA integrity_check").fetchone()[0]
    if integrity!="ok": errors.append(f"integrity_check: {integrity}")
    fk=conn.execute("PRAGMA foreign_key_check").fetchall()
    if fk: errors.append(f"foreign_key_check: {fk[:10]}")
    counts={
        "assets":conn.execute("SELECT COUNT(*) FROM assets").fetchone()[0],
        "occurrences":conn.execute("SELECT COUNT(*) FROM asset_occurrences").fetchone()[0],
        "entities":conn.execute("SELECT COUNT(*) FROM entities").fetchone()[0],
        "entity_links":conn.execute("SELECT COUNT(*) FROM asset_entity_links").fetchone()[0]
    }
    expected={
        "assets":len(catalog.get("assets",[])),
        "occurrences":sum(len(a.get("source_occurrences",[])) for a in catalog.get("assets",[])),
        "entities":len(catalog.get("entities",[])),
        "entity_links":sum(len(a.get("entity_links",[])) for a in catalog.get("assets",[]))
    }
    for key in counts:
        if counts[key]!=expected[key]:
            errors.append(f"{key} count mismatch: index={counts[key]} catalog={expected[key]}")
    # Every asset entity link must reference a catalog entity.
    entity_ids={e["entity_id"] for e in catalog.get("entities",[])}
    for a in catalog.get("assets",[]):
        for link in a.get("entity_links",[]):
            if link["entity_id"] not in entity_ids:
                errors.append(f"{a['image_id']} references unknown entity {link['entity_id']}")
    warnings=[]
    schema_path=Path(__file__).resolve().parents[1]/"schemas"/"media_asset_catalog.schema.json"
    schema_validation_status="not_available"
    try:
        import jsonschema
        schema=json.loads(schema_path.read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator(schema,format_checker=jsonschema.FormatChecker()).validate(catalog)
        schema_validation_status="passed"
    except ImportError:
        warnings.append("jsonschema is not installed; runtime JSON Schema validation was skipped.")
    except Exception as exc:
        errors.append(f"catalog schema validation: {exc}")
        schema_validation_status="failed"
    meta=read_index_metadata(conn)
    conn.close()
    return {"valid":not errors,"index_status":"current","counts":counts,"expected_counts":expected,
            "schema_validation_status":schema_validation_status,
            "fts5_unicode61_status":meta.get("fts5_unicode61_status"),
            "fts5_trigram_status":meta.get("fts5_trigram_status"),"errors":errors,"warnings":warnings}


def _json_print(value: Any) -> None:
    print(json.dumps(value,ensure_ascii=False,indent=2,default=str))


def _common_catalog_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--catalog",required=True,help="Path to JSON export media_asset_catalog.json")
    parser.add_argument("--manifest",required=True,help="Path to media_library_manifest.json (required for authorized index persistence)")


def main_build(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Recover/import the canonical SQLite store from the JSON export.")
    _common_catalog_args(parser)
    parser.add_argument("--output",help=f"Index output path (default: sibling {INDEX_FILENAME})")
    args=parser.parse_args(argv)
    try:
        result=build_index(Path(args.catalog),Path(args.manifest) if args.manifest else None,Path(args.output) if args.output else None)
        _json_print(result); return 0
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 1


def main_search(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Search indexed media assets.")
    parser.add_argument("--index",required=True)
    parser.add_argument("--catalog",required=True)
    parser.add_argument("--query")
    parser.add_argument("--entity-id",action="append",default=[])
    parser.add_argument("--relationship",action="append",default=[])
    parser.add_argument("--dimension")
    parser.add_argument("--content-type",action="append",default=[])
    parser.add_argument("--technical-visual-status",action="append",default=[])
    parser.add_argument("--source-document-type")
    parser.add_argument("--source-document-year",type=int)
    parser.add_argument("--entity-type")
    parser.add_argument("--asset-status",action="append",default=[])
    parser.add_argument("--vision-analysis-status",action="append",default=[])
    parser.add_argument("--evidence-role",action="append",default=[])
    parser.add_argument("--memo-value-min",type=int)
    parser.add_argument("--deck-value-min",type=int)
    parser.add_argument("--limit",type=int,default=20)
    parser.add_argument("--offset",type=int,default=0)
    args=parser.parse_args(argv)
    filters={
        "primary_dimension":args.dimension,
        "content_types":args.content_type or None,
        "technical_visual_status":args.technical_visual_status or None,
        "source_document_type":args.source_document_type,
        "source_document_year":args.source_document_year,
        "entity_type":args.entity_type,
        "asset_status":args.asset_status or None,
        "vision_analysis_status":args.vision_analysis_status or None,
        "evidence_role":args.evidence_role or None,
        "memo_value_min":args.memo_value_min,
        "deck_value_min":args.deck_value_min
    }
    try:
        _json_print(search_assets(Path(args.index),Path(args.catalog),args.query,filters,args.entity_id,args.relationship,args.limit,args.offset))
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 1


def main_details(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Load full canonical details for selected image IDs.")
    parser.add_argument("--catalog",required=True)
    parser.add_argument("--image-id",action="append",required=True)
    parser.add_argument("--include-occurrences",action="store_true")
    args=parser.parse_args(argv)
    try:
        _json_print(get_asset_details(Path(args.catalog),args.image_id,args.include_occurrences)); return 0
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 1


def main_entity(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Retrieve assets linked to one entity.")
    parser.add_argument("--index",required=True)
    parser.add_argument("--catalog",required=True)
    parser.add_argument("--entity-id",required=True)
    parser.add_argument("--relationship")
    parser.add_argument("--limit",type=int,default=100)
    parser.add_argument("--offset",type=int,default=0)
    args=parser.parse_args(argv)
    try:
        _json_print(get_entity_assets(Path(args.index),args.entity_id,args.relationship,args.limit,args.offset,Path(args.catalog))); return 0
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 1


def main_validate(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Validate the SQLite index against the canonical catalog.")
    parser.add_argument("--index",required=True)
    parser.add_argument("--catalog",required=True)
    args=parser.parse_args(argv)
    try:
        result=validate_index(Path(args.index),Path(args.catalog))
        _json_print(result); return 0 if result["valid"] else 1
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 1


def main_status(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Check media index freshness.")
    parser.add_argument("--index",required=True)
    parser.add_argument("--catalog",required=True)
    parser.add_argument("--manifest")
    args=parser.parse_args(argv)
    _json_print(check_index_status(Path(args.index),Path(args.catalog),Path(args.manifest) if args.manifest else None))
    return 0


def main_export(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Export canonical SQLite -> derived JSON export.")
    parser.add_argument("--index",required=True)
    parser.add_argument("--output",required=True)
    args=parser.parse_args(argv)
    try:
        result=export_json(Path(args.index),Path(args.output))
        _json_print(result); return 0
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 1


def main_occurrences(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Retrieve all source occurrences for an image ID.")
    parser.add_argument("--index",required=True)
    parser.add_argument("--catalog",required=True)
    parser.add_argument("--image-id",required=True)
    parser.add_argument("--limit",type=int,default=50)
    parser.add_argument("--offset",type=int,default=0)
    args=parser.parse_args(argv)
    try:
        _json_print(get_asset_occurrences(Path(args.index),args.image_id,Path(args.catalog),args.limit,args.offset)); return 0
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr); return 1


def main_resolve_path(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description="Resolve an asset path only within authorized project roots.")
    parser.add_argument("--manifest",required=True)
    parser.add_argument("--image-path",required=True)
    parser.add_argument("--path-type",choices=["absolute","project_relative","library_relative","uri","unknown"],default="absolute")
    args=parser.parse_args(argv)
    _json_print(resolve_asset_path(Path(args.manifest),args.image_path,args.path_type))
    return 0


if __name__ == "__main__":
    raise SystemExit(main_build())
