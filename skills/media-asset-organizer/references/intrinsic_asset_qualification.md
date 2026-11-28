# Intrinsic Asset Qualification

## 1. Purpose and boundary

Intrinsic qualification assesses an asset's own technical, visual and provenance characteristics without reference to a specific slide or memo section.

It is distinct from:
- `memo_value` and `deck_value` (general usefulness);
- task-specific contextual suitability (Writer-owned);
- source reliability or factual verification (not established by this skill);
- legal/licensing clearance (not established by this skill).

## 2. Qualification fields

| Field | Allowed values | Meaning |
|---|---|---|
| `technical_visual_status` | `usable`, `conditional`, `unusable`, `unassessed` | Overall intrinsic technical/visual state |
| `file_integrity_status` | `verified`, `missing`, `corrupt`, `not_checked` | Whether the file can be opened and validated |
| `resolution_assessment` | `sufficient`, `limited`, `insufficient`, `unknown` | Resolution for general visual use; task-specific sizing remains Writer-owned |
| `subject_completeness` | `high`, `medium`, `low`, `unknown` | Whether the depicted subject is materially clipped/obscured |
| `identity_confidence` | `high`, `medium`, `low`, `unknown` | Confidence that the depicted subject/entity has been correctly identified |
| `provenance_status` | `complete`, `partial`, `unresolved`, `unknown` | Completeness of source file/page/occurrence traceability |
| `usage_restriction_status` | `no_known_restriction`, `restriction_recorded`, `unknown`, `not_assessed` | Whether the catalog records an explicit restriction or unresolved usage status |
| `limitations` | string array | Concrete limitations |
| `assessed_at` | timestamp or null | Last intrinsic assessment time |

`no_known_restriction` means no restriction was found in the reviewed project metadata; it is not legal clearance or proof of ownership.

## 3. Status guidance

### `usable`
Use only when the file is accessible and decodable, image quality is adequate for ordinary use, subject identity/completeness is sufficiently clear for the record's stated purpose, and no known intrinsic defect prevents normal use.

### `conditional`
Use when the asset can be useful in a limited context but has a material caveat, such as low resolution, a dense screenshot, partial crop, uncertain identity or incomplete provenance.

### `unusable`
Use when a material defect prevents reasonable use, such as a corrupt file, unreadable content when legibility is essential, or a severely clipped subject.

### `unassessed`
Use when checks have not been completed or the available evidence is insufficient. Do not convert unknown to usable.

## 4. Assessment procedure

1. Verify that the exact file exists and can be opened.
2. Capture pixel dimensions and file metadata programmatically where supported.
3. Visually inspect subject completeness, readability and quality.
4. Assess identity confidence separately from image quality.
5. Check source occurrence completeness.
6. Record known usage restrictions only when the source explicitly provides them.
7. Assign an overall technical-visual status with a concise rationale/limitations.

## 5. Resolution is not universal

Do not impose a single pixel threshold as a universal qualification rule. A 640px thumbnail may be inadequate for a full-width slide but still useful as a small contextual image. Record dimensions and an intrinsic assessment; the Writer evaluates the target placement size and rendering requirements.

## 6. No task-specific readiness

Do not store `ready_for_slide`, `ready_for_memo` or slide-specific suitability as permanent asset properties. A technical diagram may be unsuitable for a product-showcase slide but suitable for a technology slide. The Writer performs that contextual assessment at use time.
