# IC Deck Writing Skill v1.4 — installation and operational notes

Portable Agent Skills entry point: [`SKILL.md`](SKILL.md). The skill uses the separately installed `frontend-slides` skill for visual rendering and the agent harness's already available MinerU service for PDF-to-Markdown conversion. No MinerU installation/API recipe is included.

## What's new in v1.4

This release adds six execution-level rules to the v1.3 workflow/governance baseline:

1. **Absolute-year chronology:** material events use source-anchored absolute years/periods; completed, planned and forecast states remain distinct; ambiguous connectors such as `A 轮后拟 IPO` are rejected when they obscure separately dated events.
2. **Quantitative fidelity:** source-disclosed decision-relevant amounts, percentages, financial/regulatory thresholds and other key figures must remain explicit in the headline or adjacent card instead of being compressed into adjectives such as `明确` or `较高`.
3. **Company/person fact separation:** corporate entity nature, shareholder composition and control structure are separate from natural-person nationality and residency. There is no standalone capital-source field.
4. **Foreign-residency-right attribute:** each relevant natural-person record has nationality and a separate `foreign_residency_right` field (`yes|no|not_disclosed|to_verify`), with country/region and right type only when source-supported.
5. **Mandatory visual ingestion:** MinerU conversion alone is insufficient. Extract native embedded objects, visually review every source page, assign `IMG-NNN` IDs to all detected visual placements, inspect each image with vision, reconcile per-page counts and validate `visual_asset_manifest.json`.
6. **Source-image branding allowed:** assume the approved template is branding-neutral. This IC Deck Generation skill does not inherit Template Extraction branding restrictions. Material source images may be used as-is, including logos/brand marks, with source/page traceability.

The cover-subtitle section now includes the requested `符号 + 可证伪命题` methodology, two symbol types, two guardrails and two anonymized worked examples.

## Configured default IC Deck template

The default is installed at:

`ic-deck-writing/assets/templates/default_ic_deck_template.md`

It is the latest user-supplied `ic-deck-template-hongjun-1028.md`, copied byte-for-byte. Source SHA-256:

`b154bfb83bfa7c130b2a6f29309a61a71fedadc7c193491168a09063f67ecca3`

The matching integrity record is `assets/templates/template_manifest.json`. The template is a slide-oriented Chinese template for hard-tech core-chip investment proposals. It declares 25 baseline core slides, four conditional backup slides and four conditional appendix slides. These are planning references, not mandatory output counts.

The template's Applicability Envelope is mandatory. Assess decision type, argument chain, stage profile, evidence mechanisms and institutional/deal constraints. Similar industry labels alone do not establish fit. Classify `core_fit`, `adapt_fit` or `out_of_scope`; out-of-scope use requires explicit user authorization for substantial adaptation.

If no custom template is supplied, ask the user whether to upload one or authorize this default. To update the default, replace the Markdown file and update its manifest SHA-256/source version only after review; then run:

```bash
python scripts/validate_default_template.py
```

## Default Pagination Design Document gate

For IC Deck writing, generate a standalone, versioned Markdown **分页结构设计文档** by default and obtain explicit approval before rendering. Skip this user-facing document/review only when the user clearly says to directly output the deck or explicitly waive structural design/review. “先看骨架”, “先给大纲”, “尽快完成” and “完整交付” do not waive it. An explicit waiver must be recorded as `approval.status: explicitly_skipped`, never as `approved`.

See `references/slide_planning/pagination_design_document.md` and `architecture_approval.md`.

## Source processing and mandatory visual inventory

Use the agent harness's MinerU to convert PDF → Markdown. **Do not treat a clean text layer as complete ingestion.** Also perform native embedded-object extraction and page-render visual review. Register every detected image/figure/chart/diagram/screenshot with a stable `IMG-NNN` ID and extracted local file; visually inspect each one; record source page, visible labels/data, evidence links, disposition and limitations. Every source page needs a visual-review record, including pages with zero visuals.

Maintain a machine-readable `visual_asset_manifest.json` and append the human-readable visual inventory at the end of the working Markdown. Validate it before closing ingestion:

```bash
python scripts/validate_visual_asset_catalog.py path/to/visual_asset_manifest.json --root path/to/working-directory
```

A text-only extraction, missing image ID, unreconciled page count, unreviewed visual or missing local asset is a blocker. A visual may be deliberately left out of the final Deck, but it must still be inventoried and given a reason/disposition.

## Entity fact schema

Use `references/source_processing/entity_fact_schema.md` from the first extraction pass. Natural-person facts include nationality and a separate foreign-residency-right status. Corporate facts include registration/legal-entity information, enterprise nature, shareholder composition and control structure. No standalone `capital_source` field is defined. Do not infer company enterprise nature from a person's nationality or residency. A synthetic example is provided at `examples/entity_fact_schema.example.yaml`.

## Cover subtitle method

See `references/writing_style_and_language.md` §2.1. The recommended method is `技术/业务符号（做成比喻） × 可证伪的经营命题`. Use a noun-like business analogy to translate what the business is, or a verb-like technical symbol to express what the technology changes. Do not base the differentiator on unbounded “唯一/领先” claims or honorific credentials. The slogan must remain source-grounded and tied to a falsifiable operating proposition.

## Source-image branding rule

Assume the approved template is branding-neutral. This generation skill does not modify or depend on the Template Extraction skill's branding rules. If a source image is important evidence or context, use it as-is even when it contains company/institutional logos or brand marks. Do not remove, obscure or reject it solely because of branding. Preserve source document/page provenance and use local image-only assets. This does not authorize external image search or unrelated third-party images.

## Cross-validation language

For management/customer/supplier/expert claims, attribute who made the claim. When more corroboration would help, say “建议通过其他相对独立主体的信息进行交叉验证”. Do not presume the investment manager has not already completed offline diligence. User-supplied interview results can be recorded; independent subjective opinions may be cross-validation evidence but are not automatically objective facts.

## Final output follows frontend-slides file planning

```text
IC-Deck-{project}-{timestamp}/
├── presentation.html   # only code file; HTML/CSS/JS inline
└── assets/             # optional, images only
```

The entire current `frontend-slides/viewport-base.css` must be copied verbatim into an inline `<style>` block. Do not rewrite it. Put theme colors in `:root` custom-property overrides. Read the installed renderer's current `SKILL.md`, `html-template.md`, `viewport-base.css` and `animation-patterns.md` at runtime.

## Mandatory finalization and validation

The finalizer is mandatory, not optional. Supply the canonical design spec, exact installed viewport CSS, and (for approved state) the exact Pagination Design Document:

```bash
python scripts/assemble_single_html.py \
  --html path/to/frontend-slides-output.html \
  --design-spec path/to/canonical_slide_spec.json \
  --viewport-base-css path/to/frontend-slides/viewport-base.css \
  --pagination-design-doc path/to/approved-pagination-design.md \
  --output-dir path/to/IC-Deck-Project
```

For an explicitly skipped Pagination Design Document, omit `--pagination-design-doc`; the canonical spec must contain the exact user waiver instruction and `status: explicitly_skipped`.

Then run the mandatory validator:

```bash
python scripts/validate_single_html.py path/to/IC-Deck-Project \
  --design-spec path/to/canonical_slide_spec.json \
  --viewport-base-css path/to/frontend-slides/viewport-base.css \
  --pagination-design-doc path/to/approved-pagination-design.md
```

Omit the pagination document argument only for an explicitly skipped state. The finalizer/validator compare the exact viewport CSS text, validate spec state and hashes, slide IDs/order/count, content fingerprint, assets and common resource risks. Static checks do not prove factual correctness or zero network egress; production requires content QA and a browser sandbox with outbound network denied for confidential decks.

## Tests

```bash
python scripts/validate_default_template.py
python -m unittest discover -s tests -v
python scripts/validate_visual_asset_catalog.py path/to/visual_asset_manifest.json --root path/to/working-directory
python tests/regression_deck_audit.py path/to/latest-deck.html \
  --viewport-base-css path/to/frontend-slides/viewport-base.css
python tests/browser_smoke.py path/to/final-project
```

The package contains synthetic tests and a browser smoke harness. A real memo-to-MinerU-to-frontend-slides-to-browser E2E run remains necessary before production release. `tests/REGRESSION_DECK_AUDIT.md` records the audit of the user-supplied Shengke Nanometer deck; the case-specific deck itself is not bundled in this portable skill package.
