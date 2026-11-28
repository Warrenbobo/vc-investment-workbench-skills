# Progressive Retrieval

## 1. Objective

Minimize LLM context consumption while preserving retrieval accuracy and provenance. The Agent should progressively reveal information only as the task requires.

## 2. Level 1 — Candidate Discovery

Default maximum: 20 summaries per request, paginated.

Return only:
- Image ID and concise title.
- Entity name, ID and relationship.
- D dimension and content type.
- Intrinsic technical-visual status.
- Memo/Deck value hints.
- Source document and page (up to three representative occurrences).
- Match reason and search method.

Do not return the full visual description, all OCR text, all occurrences or the original image.

## 3. Level 2 — Full Asset Details

After selecting candidates, request full records by Image ID, normally 3–5 at a time. Include:
- Full visual description and key information.
- Observed content versus interpretation.
- Classification and value rationales.
- Entity relationships, confidence and evidence basis.
- Intrinsic qualification and limitations.
- Related asset references.
- A source-occurrence count and IDs by default; retrieve detailed occurrences separately and with pagination when needed.

Do not load full details for every search hit unless the user explicitly requests an exhaustive export.

## 4. Level 3 — Actual Image Inspection

Open the actual image only when:
- the final product identity needs confirmation;
- image resolution, readability, crop or subject completeness must be checked;
- the candidate's visual form must be compared with a specific slide requirement;
- the final render needs image-level QA.

The harness selects the vision capability. Do not rerun analysis for unchanged assets merely because they are retrieved.

## 5. Default budgets and expansion

- Level 1: 20 summaries.
- Level 2: 3–5 full records.
- Level 3: 1–5 images.

These are defaults, not hard limits. A user can request more. For larger results, paginate and process in bounded batches. Record how many pages were retrieved.

## 6. Token accounting

Where runtime telemetry is available, record actual input/output token usage. Do not claim a fixed token saving without measurement. The key control is that irrelevant full-catalog records are not sent to the LLM.
