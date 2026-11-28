# 统一模型与模板综合

## 内部规范化模型

最终用户可见交付物仍是单一 Markdown。校验器从 Markdown **解析**出下列逻辑模型后执行规则；写作 Agent **不必**另产 JSON。模型可用内存、笔记或环境可用格式：

- `template_mode`（`doc` 或 `slides`）、`output_language`、`user_constraints`；多来源统一综合时使用 `template_modes: [doc, slides]`。
- `applicability_envelope`：见 [applicability_envelope.md](applicability_envelope.md)（五维依据 + core_fit / adapt_fit / out_of_scope）。
- `source_coverage`：`total_units`（可 unknown）、`processed_units`、`unresolved_units`、`known_limitations`，以及范围台账。
- `hierarchy[]`：`id`、`level`、`title`、`parent_id`、`source_location`、`observed`、`confidence`。
- `section_specifications[]`：`section_id`、`purpose`、`key_questions`、`required_content`、`recommended_analysis`、`expected_conclusion`、`evidence_requirements`、`exhibits`、`dependencies`、`origin_status`、`applicability_class`、`conditionality`、`inclusion_exclusion_notes`、`pitfalls`、`limitations`。
- `exhibits[]`：见 [exhibit_schema_catalog.md](exhibit_schema_catalog.md)；含同样三正交字段。
- `writing_style`：tone、sentence_patterns、paragraph_logic、reasoning_patterns、quantitative_conventions、synthetic_examples。
- `case_independence`：checks_performed、unresolved_leakage。
- `cross_references[]`：`from_id`、`to_id`、`relation`、`resolution`。
- `content_applicability` vs `format_reusability`（Slides）：论证适用范围与信息组织结构的可复用范围可以不同；不涉及视觉设计系统。
- `mode_specific.doc` / `mode_specific.slides`；多来源协调单独记录为 `multi_source_reconciliation[]`，不构成第三种提取模式。

稳定 ID：`SEC-*`、`SUB-*`、`S*`/`B*`/`A*`、`EX-*`。

## Doc Mode 输出 schema

一个 `ic_deck_template.md` 依次包含：

1. 模板用途、**Applicability Envelope（强制）**、使用说明与 Template Fit Check 指引。
2. 完整来源主导标题树；条件模块另列。
3. 章节规范（含 `origin_status` / `applicability_class` / `conditionality`）。
4. 可复用图表 schema。
5. 写作风格与论证（全新中性示例）。
6. 跨章节一致性规则。
7. 最终写作检查清单。

## Slides Mode 输出 schema

用途与 **Applicability Envelope**；架构与页数预算；章节规范；逐页计划；图表 schema 与内容层面的布局指导（区分论证适用性与信息组织可复用性）；写作指导；**品牌中性与下游品牌资产使用说明**；跨页一致性；清单。

须可机读：`baseline_slide_ids`、`Total baseline`、Add/Remove/Merge。  
`enabled_core = |B| + |Add_on| − |Remove_on| − Merge_net`。

## 综合规则

来源主导：全部可识别一级、二级标题有去向；去案例化标题保留分析用途。MECE 消除多余重复，不能改造成另一套通用投委会框架。

### 模板整体适用范围抽象（Mandatory — R34）

生成模板时，必须先识别来源 IC Deck 的核心投资决策问题、论证链、企业发展阶段、商业化模式及关键证据机制，据此定义模板整体的可迁移适用范围。

适用范围必须：

1. 以实质分析结构和证据需求的相似性为主要依据，不得仅以来源公司的细分行业、产品类别或技术名称限定模板用途。
2. 保留对核心投决逻辑具有决定性作用的行业、商业模式和技术约束，不得因抽象而丢失其适用前提。
3. 明确核心适用场景（Core-fit）、有条件适用场景（Adapt-fit）及不宜直接适用的边界（Out-of-scope）。
4. 将仅在特定行业、交易、机构治理或证据条件下成立的模块标为 conditional，给出具体触发条件。
5. 不得仅因同属硬科技、同一大行业或使用相似演示格式，就声称模板整体适用。
6. 不得为扩大适用范围而引入来源未支持的核心投资论证模块，或改变来源主导的主结构。
7. 对超出来源直接支持范围的迁移建议，应标明其推断或建议性质（`origin_status=recommended` 或 inferred），不得冒充来源事实。

模板必须让下游写作 Agent 明确识别：何时可以直接使用、何时需要条件调整、何时不应直接套用（见 Envelope 中的 Fit Check）。

### 适用性层级传递（R36）

- 模板 Envelope 约束所有核心章节/页/图；下层可收窄为 conditional，不得无依据扩大 Envelope。
- `required` 仅在 Envelope 有效范围内成立。
- 行业特定、机构程序默认 `applicability_class` 对应 + `conditional`，除非 Envelope 已将该约束定为 Core-fit 前提。

### 品牌中性与下游品牌资产使用（Mandatory — R50）

所有模式的最终模板都必须包含独立的「品牌中性与下游品牌资产使用」说明，遵循 [branding_neutrality.md](branding_neutrality.md)：模板不得携带来源案例的 Logo、品牌名称、品牌色、专有字体、水印或品牌化图片；应使用中性占位符。**不得把这一要求扩大为下游 IC Deck 禁止使用品牌。** 下游可根据事实、分析相关性、用户要求和适用规范使用目标公司、产品、客户、供应商、合作伙伴、竞争者及产业生态主体的 Logo、品牌名称、产品图片与品牌视觉元素。品牌出现不得单独被当作客户、合作、订单或背书证据。

### Content Applicability vs. Information-Layout Reusability（R38，Slides）

- **Content applicability**：论证链、证据机制、行业方法 — 受 Envelope 约束。
- **Format reusability**：标题组织、内容区域关系、图文区域安排、信息层级和阅读顺序等内容表达结构 — 可声明更广复用，但不得据此扩大 Content Envelope。
- 本 Skill 的 `format_reusability` 不提取色彩、字体、背景纹理、装饰图案、Logo、视觉资产或 HTML/CSS 实现；这些属于独立 Visual Design Skill 的职责。

全篇使用选定语言。只输出一份模板。下游无需原文即可工作；缺失证据应限制结论，不能反向捏造。

## 最终输出卫生检查（强制）

干净模板禁止观察页数、源映射、审计标记、案例身份。仅保留泛化结构、Envelope、规范、schema、风格与清单。失败则不得交付为完整干净模板。
