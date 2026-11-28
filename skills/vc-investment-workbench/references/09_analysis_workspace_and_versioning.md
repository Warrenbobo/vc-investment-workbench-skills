# 09 — Analysis Workspace and Versioning

## Workspace principles
The preferred logical company workspace is:

```text
<project_root>/
├── source/{raw,parsed}/
├── wiki/<wiki_categories>/
└── analysis/
    └── <analysis_case_id>__<thesis_slug>/
```

This is a convention, not a mandatory physical layout. Resolve actual roots independently. Use the existing project's authorized storage and file-management capabilities. Do not assume shell access or a specific API.

## Case identity
Each independent thesis analysis has a unique `analysis_case_id`. Case identity is distinct from company `project_id`, thesis version, and individual document revision. Use stable generated IDs only if the runtime provides an authorized ID mechanism; otherwise use a deterministic, collision-checked case slug plus creation metadata. Never overwrite an existing case.

## Recommended case structure

```text
analysis/<case_id>__<thesis_slug>/
├── 00_control/
│   ├── analysis_manifest.md
│   ├── thesis_baseline.md
│   ├── hypothesis_register.md
│   ├── evidence_dependency_register.md
│   └── revision_log.md
├── 01_company_foundation/       # D01-D03
├── 02_product_technology_market/ # D04-D06
├── 03_commercial_competition/   # D07-D09
├── 04_operations_financials/    # D10-D12
├── 05_legal_compliance/         # D13
├── 06_transaction_valuation_exit/ # D14-D16
├── 07_risk_due_diligence/       # D17
├── 08_cross_dimensional_review/
│   ├── thesis_coverage_matrix.md
│   └── consistency_review.md
└── 09_research_and_gaps/
    ├── external_research_register.md
    └── evidence_gap_register.md
```

Add extension dimensions in an explicitly named extension folder or suitable domain directory; preserve X IDs. Do not create empty files for non-applicable dimensions. Maintain a manifest entry explaining applicability and output location.

## Naming language (directory and file names)

Directory and file names follow the target company's Wiki/source language, mirroring the Wiki's own naming pattern.

- Chinese-language project (Wiki is Chinese) → use Chinese directory/file names following the Wiki's `W01-<中文标题>/<中文名>.md` pattern.
- English-language project → keep the English names shown in "Recommended case structure" above.

The canonical Chinese mapping is fixed — do not rename ad hoc; extend only through an explicit change to this table:

| English | Chinese | Contents |
|---|---|---|
| `00_control` | `00-Agent控制记录` | 分析案例清单 · 论点基线 · 假设寄存器 · 证据依赖寄存器 · 修订日志 |
| `01_company_foundation` | `01-公司基础与治理` | D01-公司概况与发展 · D02-股权与公司治理 · D03-管理层与组织 |
| `02_product_technology_market` | `02-产品技术与市场` | D04-产品与服务 · D05-技术研发与知识产权 · D06-行业与市场 |
| `03_commercial_competition` | `03-商业化与竞争` | D07-商业模式与商业化 · D08-客户渠道与商业进展 · D09-竞争格局与护城河 |
| `04_operations_financials` | `04-运营与财务` | D10-运营与供应链 · D11-历史财务表现 · D12-财务预测与经营计划 |
| `05_legal_compliance` | `05-法律与合规` | D13-法律监管与合规 |
| `06_transaction_valuation_exit` | `06-交易估值与退出` | D14-融资历史与交易结构 · D15-估值分析 · D16-退出路径与回报机制 |
| `07_risk_due_diligence` | `07-风险与尽调` | D17-风险与尽调 |
| `08_cross_dimensional_review` | `08-跨维度审查` | 论点覆盖矩阵 · 一致性审查 |
| `09_research_and_gaps` | `09-研究与缺口` | 外部研究寄存器 · 证据缺口寄存器 |

Domain directory pattern: `<NN>-<中文域名>` (e.g. `01-公司基础与治理`; `00_control` is the fixed exception `00-Agent控制记录`). Dimension file pattern: `D<NN>-<中文维度名>.md`. Control, cross-review and gap files use the Chinese names listed above.

## Document content language

The entire analysis package — case directory name, file names, section headings, table headers, labels and body text — uses one language, consistent with the target Wiki/source language. Do not mix (e.g. Chinese directory names with English headings). For Chinese projects use `templates/dimension_analysis_template_zh.md`; for English projects use `templates/dimension_analysis_template.md`.

## File granularity
One file per dimension by default. Subdimensions are sections unless a distinct material analytical question requires an independent conclusion and evidence base. If split, parent retains a synthesized dimension-level conclusion. Avoid unnecessary file fragmentation.

## Control artifacts

### Manifest
Project/case IDs; entity scope; case creation date; thesis version; taxonomy version; mode; status; relevant Wiki/source roots; analysis artifact inventory; applicability; graph group declaration; runtime/storage capabilities; limitations.

### Thesis baseline
Approved thesis, narrative, arguments, hypotheses, approval record and version history.

### Hypothesis register
Stable H IDs, proposition, parent argument, dimensions, status, confidence, supporting/contrary evidence references, falsification conditions.

### Evidence dependency register
Central index linking analysis artifact, dimension, proposition/hypothesis, exact Wiki page ID/revision, citation key/brief, source ID/version if exposed, dependency role, external research ID. It is an index, not a replacement for Wiki evidence management. Do not invent missing fields.

### Revision log
Timestamp; actor/request; mode/classification; case and thesis versions; affected files; reason; evidence/revisions changed; validations; persistence status.

## Versioning
Preserve immutable thesis versions and analysis revisions. Use runtime-native versioning where available. Otherwise, preserve a dated prior copy or revision snapshot before modifying. Never silently overwrite user edits or concurrent changes. If conflict detection is unavailable, avoid destructive overwrite and report limitation.

## Significant thesis case isolation
A significant thesis revision creates a new independent case under analysis root only after both confirmations. The old case remains untouched. New case has its own thesis/hypothesis baseline and dependencies. Evidence may be reused but analytical conclusions must be reassessed.

## Wiki revision dependency
Store exact page revision IDs and source version IDs where exposed. Do not replace historical references with latest revisions. Reassessment occurs only when the user requests a revision; there is no automatic monitoring.

## Persistence
Distinguish in-memory draft, written file, authoritative service persistence and projection/indexing status. Claim only what the runtime/service confirms. If storage is unavailable, deliver draft artifacts only where permitted and report that no persistent workspace was established.
