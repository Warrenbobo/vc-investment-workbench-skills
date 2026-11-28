# Pagination design trigger, explicit approval and change control

## Default trigger (unless explicitly waived)

For every IC Deck / investment-proposal writing request, generate and present the standalone **分页结构设计文档（Pagination Design Document）** after source digestion, template mapping and storyline construction, before any HTML generation.

The gate is skipped only when the user clearly waives the document and structural review, e.g. “直接输出投资建议书”, “无需结构设计，直接生成 HTML”, “跳过分页设计文档和用户确认”. Requests such as “先看骨架”, “先给大纲”, “尽快完成” or “完整交付” are not waivers. If meaning is ambiguous, keep the default gate.

## Required document

Read `pagination_design_document.md`. The user-facing artifact must include the total slide budget, section/subsection tree, page strategy and all required page/module fields. A coarse table containing only section/title/core message/sufficiency is insufficient. The document may be presented as a Markdown artifact/file or complete Markdown content, but it must be identifiable, versioned and hashable.

## Required explicit decision

Default path: ask the user to approve the exact Pagination Design Document version or request revisions. Record:

```yaml
spec_version: "v1.0"
pagination_design:
  version: "Pagination Design v1.0"
  sha256: "<sha256 of exact markdown bytes>"
approval:
  status: approved
  approved_by: user
  approved_at: "<timestamp>"
  approval_message_reference: "<conversation reference or concise audit note>"
```

Silence or unrelated follow-up is not approval. Only `approval.status: approved` can represent approval.

## Explicit waiver path

If the user unambiguously waives the standalone document and user review, internal planning remains required. Record:

```yaml
spec_version: "v1.0"
approval:
  status: explicitly_skipped
  skipped_by: user
  skipped_at: "<timestamp>"
  explicit_user_instruction: "<exact user wording>"
  skipped_scope: pagination_design_document_and_user_review
```

Do not include `approved_by` / `approved_at`; do not claim an approved Pagination Design Document exists. Rendering is allowed only after this explicit waiver record is present and all other source/content checks are complete.

## State transitions

Default path:

`draft` → `pagination_design_pending` → `pending_user_review` → (`revisions_requested` → new draft/version) OR `approved` → renderer.

Waiver path:

`draft` → `explicit_waiver_detected` → `explicitly_skipped` → renderer.

A `pending_user_review` state blocks rendering. A waiver is not approval and must never be represented as such.

## Revision rules

- Before approval: revise page selection, order, section/subsection, titles, core messages, evidence, calculations, visual exhibits, transitions and gap recommendations; update the coverage map and present the new version.
- After approval: material changes to claims, figures, risks, evidence interpretation, page selection/order or page count require a new version and renewed approval.
- Cosmetic styling, spacing, typography, citation legibility and navigation corrections may proceed without semantic reapproval if content meaning and traceability remain unchanged.
- If the renderer must split or merge a slide, determine whether the approved story/page count changes. If material, return to the user for approval.
- Under explicit waiver, retain internal design-spec versioning and QA; if the user later asks to review the structure, produce a document based on the current internal plan and seek approval before material subsequent changes.

## Exit condition

Before rendering, confirm either (a) exact document version approved, or (b) explicit waiver recorded. Also confirm stable slide IDs/order, template coverage, source citations, page budget and unresolved gaps are recorded.
