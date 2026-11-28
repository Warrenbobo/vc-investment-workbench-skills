# Execution and Reporting

## 1. Run modes

Report one of: `initialize`, `analyze`, `index`, `retrieve`, `validate`. For `analyze`, specify `scope_mode` as `incremental_update` or `targeted_organization` when applicable.

## 2. Non-retrieve run report

Every initialize, analyze, index or validate run records:
- project identity and resolution method;
- authorized source/parsed/library roots and actual scope;
- discovered files and supported/unsupported formats;
- unique assets, exact duplicates and source occurrences;
- added/reused/changed/inaccessible records;
- vision completed/blocked/unreadable/pending counts;
- entity records and links created/updated/needs-review;
- intrinsic qualification status counts;
- classification and Memo/Deck assessment coverage;
- extraction-gap assessment and any additional extraction;
- catalog/schema/persistence status;
- SQLite freshness, integrity, indexed counts and tokenizer availability when relevant;
- compact navigation generation status;
- unresolved provenance, usage restrictions and next actions.

## 3. Retrieve report

A retrieve operation returns:
- query and structured filters;
- index freshness and catalog version;
- search methods used;
- total match count and returned count;
- pagination state;
- candidate summaries;
- warnings about pending analysis, ambiguous entity links, missing files or insufficient evidence.

Do not claim that a page of results is exhaustive when more pages exist.

## 4. Status semantics

- `completed`: all required steps succeeded.
- `completed_with_warnings`: useful output persisted but material limitations remain.
- `blocked`: a prerequisite prevented the requested task.
- `failed`: execution failed and no valid output was committed.

For index status use `current`, `missing`, `corrupted` or `unsupported`; report export staleness separately (`current`/`stale`/`missing`).

## 5. Evidence and uncertainty

Distinguish:
- visible image observations;
- parser/source metadata;
- entity-link inference;
- general value assessment;
- intrinsic technical qualification;
- task-specific Writer judgement.

Do not state that a source claim is true merely because the image was cataloged or indexed. Do not imply rights clearance when usage restrictions are unknown.
