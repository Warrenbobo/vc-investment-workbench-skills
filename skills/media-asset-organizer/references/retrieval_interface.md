# Agent Retrieval Interface

## 1. Contract

The Agent must use the bundled retrieval scripts or equivalent harness wrappers. It must not read the entire SQLite store or Markdown navigation into context or execute arbitrary SQL.

The scripts are command-line adapters around standard-library functions in `scripts/media_index.py`. A harness may expose the same functions as tools.

## 2. Operations

| Operation | Script | Input | Output |
|---|---|---|---|
| Recover/import | `build_media_index.py` | JSON export, manifest, optional output | Counts, hash, tokenizer capability |
| Regenerate export | `update_media_index.py` | Index, output, manifest | Regenerate JSON export from canonical SQLite |
| Search | `search_media_assets.py` | Query, filters, limit, offset | Level 1 summaries and pagination |
| Full details | `get_asset_details.py` | Image IDs; optional occurrence inclusion | Selected canonical SQLite records |
| Entity lookup | `get_entity_assets.py` | Entity ID, relationship, pagination | Linked asset summaries |
| Occurrence lookup | `get_asset_occurrences.py` | Image ID and pagination | Source documents, pages and occurrence IDs |
| Path resolution | `resolve_asset_path.py` | Manifest, path, path type | Authorized file existence and resolved path |
| Freshness | `check_media_index_status.py` | Index, catalog, manifest | Current/missing/corrupted/unsupported + export status |
| Validation | `validate_media_index.py` | Index, catalog | Integrity, foreign-key and count checks |

## 3. Search parameters

`search_media_assets.py` accepts:
- `--query`
- `--entity-id` (repeatable)
- `--relationship` (repeatable)
- `--dimension`
- `--content-type` (repeatable)
- `--technical-visual-status` (repeatable)
- `--source-document-type`
- `--source-document-year`
- `--memo-value-min`
- `--deck-value-min`
- `--limit` (default 20; maximum 500)
- `--offset` (default 0)

Example:

```bash
python scripts/search_media_assets.py \
  --index media_asset_index.sqlite \
  --catalog media_asset_catalog.json \
  --query "晶圆检测设备市场" \
  --dimension D06 \
  --content-type chart \
  --limit 20
```

Entity-first example:

```bash
python scripts/get_entity_assets.py \
  --index media_asset_index.sqlite \
  --catalog media_asset_catalog.json \
  --entity-id ENT-PRODUCT-A \
  --relationship depicts
```

Detail retrieval example:

```bash
python scripts/get_asset_details.py \
  --catalog media_asset_catalog.json \
  --image-id IMG-000123 \
  --image-id IMG-000456

python scripts/get_asset_occurrences.py \
  --index media_asset_index.sqlite \
  --catalog media_asset_catalog.json \
  --image-id IMG-000123 \
  --limit 50
```

## 4. Result contract

`get_asset_details.py` omits the full occurrence array by default and returns its count/IDs; use `get_asset_occurrences.py` for paginated provenance details. Pass `--include-occurrences` only when a complete record with all occurrences is explicitly required.

A Level 1 search result includes:
- `image_id`, title and main subject;
- content type and primary D dimension;
- intrinsic technical-visual status and vision-analysis status;
- separate Memo/Deck value hints;
- entity matches with relationship type and link status;
- up to three representative source occurrences;
- match reason;
- total result count and pagination state;
- store/export version status and search methods used.

A result is a candidate, not a final-use recommendation.

## 5. Safe path resolution

Only return a path for use after confirming that it resolves within a confirmed project source, parsed or library root. Do not traverse symlinks outside those roots.

- Absolute paths are checked against confirmed roots.
- `library_relative` paths are resolved relative to the authorized library root.
- `project_relative` paths require an explicit trusted `project_root` in the manifest.
- Unknown relative paths and unsupported URIs are not guessed or silently resolved.

## 6. Errors and degraded behavior

- Missing/corrupt SQLite: restore from the JSON export before retrieval.
- FTS5 unavailable: structured SQL still works; keyword fallback must be labelled.
- Unknown entity ID: return no entity and zero matches; do not invent the entity.
- Missing image file: preserve the catalog record but report file status as missing.
- Pagination: never claim results are exhaustive unless all pages are retrieved.
