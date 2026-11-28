# Mandatory Pagination Design Document

## 1. Default trigger

The Pagination Design Document is the **default** for every IC Deck / investment-proposal writing task. Generate it after source digestion, template mapping and storyline construction, and before any HTML is created.

Skip the standalone document and user approval only when the user explicitly waives them with unambiguous instructions such as “直接输出投资建议书”, “无需结构设计，直接生成 HTML”, or “跳过分页设计文档和用户确认”. “先看骨架”, “先给大纲”, “尽快完成”, “完整交付” and similar requests do not waive the document. If ambiguous, use the default path. A waiver skips only the user-facing document/review; internal pagination planning, source mapping, coverage analysis, content QA and finalization remain mandatory.

## 2. Document identity and front matter

Produce a standalone Markdown document with:

- Project and target identifier.
- Selected template name, version and SHA-256.
- Template applicability class (`core_fit|adapt_fit|out_of_scope_authorized`) and concise adaptation decisions.
- Document version (e.g. `Pagination Design v1.0`), creation date and status (`pending_user_review|approved|superseded`).
- Memo source list and versions.
- Output language, audience and density.
- Total slide/page budget and page-count reconciliation.
- Section/subsection tree and planned page ranges.
- Pagination strategy: page-by-page specification or grouped module plan, with reason.

## 3. Page-budget summary

Show counts separately: template baseline pages retained, structural chapter dividers, conditional backup pages, conditional appendix pages, additions, removals, merges, splits and final proposed rendered count. Explain any deviation from the template's recommended count. Structural divider pages must have an explicit page number, chapter number/name and brief scope statement.

## 4. Required page/module fields

Every proposed page or tightly grouped module must include at least:

| Field | Required content |
|---|---|
| Page number / range | Proposed final reading order; identify merged or split pages |
| Stable slide ID | Internal stable ID, e.g. `SL-014`; not used as reader-facing cross-reference |
| Page type | Cover, contents, section divider, content, backup, appendix or closing |
| Parent section | First-level section and chapter number |
| Subsection | Second-level section or submodule |
| Main title | Conclusion-led and evidence-bounded; structural pages may use a descriptive title |
| Subtitle | Optional; clarify scope, unit, time period or source stance |
| Core message / 本页核心观点 | What this page is intended to establish and why it matters to the investment decision |
| Secondary arguments | Subheadings/submodules and the specific points each should convey |
| Content and value | What information/analysis/opinion to show and the decision value of the page |
| Evidence and proposed data | Exact data fields, periods, units, source IDs/pages, table cells or calculation IDs; identify user-supplied verification if applicable |
| Cross-validation | For material attributed claims, suggest other relatively independent information sources using “建议…交叉验证”; record any validation results already supplied by the investment manager |
| Proposed exhibit/layout | Table, chart, timeline, comparison, diagram, text or image; describe visual hierarchy and layout intent |
| Proposed image | Asset ID, source page and purpose, or explicitly “无” |
| Source citations | Reader-visible source wording, not internal slide IDs |
| Sufficiency | `supported|narrowly_supported|unresolved|structural` plus reason |
| Template requirements | Linked `REQ-NNN` IDs and source template page IDs |
| Transition logic | Previous page → this page → next page; explain narrative continuity |
| Caveats / gap | Missing, partial, unreadable, conflicting or not applicable details |

For a grouped module, list every page number and still include page-specific titles, core messages, evidence and visual recommendations. A single coarse chapter summary is not a substitute for page-level design.

## 5. Special structural and writing rules

- Insert a section-divider page between major chapters when the template/sample structure or approved narrative calls for it. Each divider has chapter number, chapter name and one-sentence scope summary.
- Keep `投资方案` separate from `退出方案` when their fields/decision objects would otherwise be confused. Preserve all applicable fields.
- Cover subtitle may use the recommended three-part pattern: comparable positioning/image + product/service + evidence-bounded differentiator. Do not force an unsupported comparison or differentiator.
- Separate a principal claim from its caveat/verification status; do not mix both into one ambiguous title.
- Separate ownership/control facts from governance mechanisms and incentive analysis.
- If one slide contains multiple semantic regions, specify subsection headings and clear visual separation.

## 6. Closing coverage and information-supplementation section

End the document with:

1. High-priority template requirements that cannot be fully covered.
2. Requirements omitted, narrowed, merged or treated as not applicable, with reasons.
3. Suggested additional user-supplied materials, including exact fields, period, likely source holder and how they would improve the page.
4. Cross-validation suggestions for material claims, phrased as suggestions—not commands or assumptions that the user has not already verified them.
5. Questions that genuinely require user clarification.

Do not call an item absent if source extraction is uncertain. Do not ask the user to repeat offline work they report as complete; instead request the result/source details needed to reflect it accurately.

## 7. Approval and rendering boundary

The default workflow requires the user to approve a specific document version (e.g. `Pagination Design v1.0`). Record its SHA-256 and explicit approval message/time in the canonical spec. Any material change to page selection, title, claim, evidence interpretation, figures, risk emphasis or page count requires a new version and renewed approval.

No HTML or renderer invocation may occur before this approval. A request to “先看骨架” means show this document, not create an HTML draft.

If the user explicitly waives the document/review, do not fabricate an approval. Record the exact waiver instruction and mark the canonical spec `explicitly_skipped`.
