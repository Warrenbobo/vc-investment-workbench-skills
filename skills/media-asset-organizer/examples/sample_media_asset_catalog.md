# Project Media Library

> Human navigation summary only. The JSON catalog is the canonical record source; use the SQLite index and retrieval interface for asset search.

## 1. Library Overview

| Metric | Count |
|---|---:|
| Canonical assets | 5 |
| Vision analysis completed | 4 |
| Vision analysis not completed | 1 |
| Entity records | 7 |
| Assets with entity links | 4 |
| Source occurrences | 6 |

## 2. Processing Status

| Status | Count |
|---|---:|
| completed | 4 |
| pending | 1 |

## 3. Intrinsic Qualification Status

| Status | Count |
|---|---:|
| conditional | 1 |
| unassessed | 1 |
| usable | 3 |

## 4. Asset Distribution by D Dimension

### D04 — Products and Services
- Classified assets: 2
- `IMG-000001` — Product A — Front View (Memo 2, Deck 3)
- `IMG-000003` — Product B — Brochure Screenshot (Memo 1, Deck 1)

### D05 — Technology, R&D and Intellectual Property
- Classified assets: 1
- `IMG-000002` — Product A — Internal Architecture Diagram (Memo 3, Deck 2)

### D06 — Industry and Market
- Classified assets: 1
- `IMG-000004` — China Wafer Inspection Equipment Market Forecast (Memo 3, Deck 3)

## 5. High-value Asset Highlights

| Image ID | Title | Dimension | Memo | Deck |
|---|---|---|---:|---:|
| `IMG-000001` | Product A — Front View | D04 | 2 | 3 |
| `IMG-000002` | Product A — Internal Architecture Diagram | D05 | 3 | 2 |
| `IMG-000004` | China Wafer Inspection Equipment Market Forecast | D06 | 3 | 3 |
| `IMG-000003` | Product B — Brochure Screenshot | D04 | 1 | 1 |

## 6. Entity Coverage Overview

| Entity | Type | Linked assets |
|---|---|---:|
| Synthetic Semiconductor Company | company | 1 |
| Customer Alpha | customer | 0 |
| China Wafer Inspection Equipment Market | market_segment | 1 |
| Product A | product | 2 |
| Product B | product | 1 |
| Product C | product | 0 |
| Wafer Inspection Technology | technology | 1 |

## 7. Retrieval Instructions

- Use `media_asset_index.sqlite` through the bundled retrieval scripts for search.
- Do not load the full JSON or this Markdown file into LLM context for ordinary lookup.
- Retrieve summaries first, full details only for selected IDs, and actual images only when required.
- A pending asset may be found by metadata, but its visual content is unknown until inspected.
- `mentions` is not equivalent to `depicts`; inspect relationship type before selecting an image as a product photograph.

## 8. Index Synchronization Metadata

- `catalog_version`: 1.1.0
- `catalog_sha256`: `7c2e83f3cac83764abbd66c97f85abcdc5230db9a0dc402b6b185d19176d24b7`
- `index_status`: missing
- `index_schema_version`: 1.0.0
- `fts5_status`: not_checked
- `index_built_at`: None
