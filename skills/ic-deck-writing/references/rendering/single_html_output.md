# Single-HTML output, canonical spec states and mandatory finalization

## Required final layout

```text
IC-Deck-{safe_project_name}-{create_datetime}/
├── presentation.html   # only code file; HTML/CSS/JS inline
└── assets/             # optional; image files only when not embedded
```

No `slide_pages/`, per-slide HTML, sidecar CSS/JS, build outputs, `project_meta/slide_manifest.json` or synchronization layer. Working approval/evidence files remain outside the final presentation package. The approved template is assumed branding-neutral; source images used as evidence may retain company/institutional logos and brand marks. Do not remove or obscure them solely because of branding.

## Canonical spec and approval state

The canonical JSON spec must contain a version, ordered stable slide IDs and truthful workflow state.

**Approved path:**

```json
{
  "spec_version": "v1.0",
  "pagination_design": {"version": "Pagination Design v1.0", "sha256": "<exact markdown SHA-256>"},
  "approval": {"status": "approved", "approved_by": "user", "approved_at": "<timestamp>"},
  "slides": [{"slide_id": "SL-001", "position": 1}]
}
```

**Explicit waiver path:**

```json
{
  "spec_version": "v1.0",
  "pagination_design": null,
  "approval": {
    "status": "explicitly_skipped",
    "skipped_by": "user",
    "skipped_at": "<timestamp>",
    "explicit_user_instruction": "<exact waiver wording>",
    "skipped_scope": "pagination_design_document_and_user_review"
  },
  "slides": [{"slide_id": "SL-001", "position": 1}]
}
```

The `explicitly_skipped` state is not an approval. Do not include `approved_by` or `approved_at` in that state. Both paths still require an internally complete canonical slide plan, source/claim mappings and final QA.

## Embedded metadata

The finalizer embeds:

- `ic-deck-spec-version`
- `ic-deck-spec-sha256`
- `ic-deck-spec-status` (`approved|explicitly_skipped`)
- `ic-deck-slide-count`
- `ic-deck-rendered-slide-content-sha256`
- `ic-deck-viewport-base-css-sha256`

For backward compatibility, `ic-deck-approved-spec-version` and `ic-deck-approved-spec-sha256` aliases may be emitted **only** for `approved` state. They must be absent for `explicitly_skipped`. The status metadata is authoritative.

## Exact viewport CSS contract

Read the currently installed `frontend-slides/viewport-base.css`. Copy the complete file verbatim into an inline `<style>` block. The finalizer/validator compares the exact source text against the inline style content; whitespace normalization or semantic-equivalence checks are not sufficient. Put project colors in `:root` custom-property overrides in a separate style block. Do not modify the base file.

## Mandatory finalizer

`scripts/assemble_single_html.py` is mandatory, not optional. It accepts renderer HTML, canonical spec JSON, the installed `viewport-base.css`, a new output directory and optional image-only assets directory. It must:

1. Require a valid spec with status `approved` or `explicitly_skipped` and the corresponding evidence of approval/waiver.
2. Require a non-empty versioned, ordered, unique slide list.
3. Require the exact installed `viewport-base.css` to appear verbatim in an inline `<style>` block.
4. Reject slide-count mismatches and conflicting IDs.
5. Add stable slide IDs and spec version/hash/status, slide count, content fingerprint and CSS hash metadata.
6. Add legacy approved-spec aliases only when status is `approved`.
7. Reject common remote resources/network-capable patterns and unsafe/missing assets.
8. Copy only image files into `assets/` when needed (including approved source images with logos/brand marks) and refuse to overwrite an existing output directory.
9. Never author, rewrite or invent investment content.

Example:

```bash
python scripts/assemble_single_html.py \
  --html path/to/frontend-slides-output.html \
  --design-spec path/to/canonical_slide_spec.json \
  --viewport-base-css path/to/frontend-slides/viewport-base.css \
  --output-dir path/to/IC-Deck-Project \
  --assets-dir path/to/source/assets
```

## Mandatory static validation

Run after finalization:

```bash
python scripts/validate_single_html.py path/to/IC-Deck-Project \
  --design-spec path/to/canonical_slide_spec.json \
  --viewport-base-css path/to/frontend-slides/viewport-base.css
```

The validator must fail if either required input is missing, if the base CSS is not an exact inline substring, if metadata/state/hash/count/order is inconsistent, if sidecar code exists, or if assets/resources violate policy.

## Edits after delivery

Any edit to a slide changes the embedded content fingerprint and invalidates prior QA. Re-run content/citation and browser QA; material factual/narrative changes require renewed review and, where default approval applies, a new Pagination Design Document version and approval. A fingerprint is an integrity aid, not proof of factual correctness.
