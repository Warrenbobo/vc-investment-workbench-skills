# 章节规范

对每个实质标题形成以下信息，深度按其作用调整；简单附录可只列用途与内容清单：

- **Heading / ID**：来源主导的中性标题和父节点；稳定 `section_id` / `subsection_id`。
- **Purpose** / **Key questions** / **Required content** / **Recommended analysis** / **Evidence requirements** / **Expected conclusion** / **Exhibits** / **Dependencies** / **Pitfalls**。
- **Inclusion / exclusion**：纳入、排除与近邻分工。
- **origin_status**：`observed` / `inferred` / `recommended`（来源属性）。
- **applicability_class**：`core-transferable` / `industry-specific` / `institutional` / `optional`（适用性属性）。
- **conditionality**：`required` / `recommended` / `conditional` + 触发条件（强制性；**required = 在本模板 Envelope 内 required**）。

区分事实需求、分析方法与判断类型。原文观点不能冒充所需证据。

模板级范围见 [applicability_envelope.md](applicability_envelope.md)。

## 正交三字段（R35 — 取代旧四类混用）

| 字段 | 禁止混用说明 |
|---|---|
| `origin_status` | 只回答「从源材料如何得到」；**不是**适用边界 |
| `applicability_class` | 只回答「对哪类项目/制度成立」；可与 observed 并存 |
| `conditionality` | 只回答「在 Envelope 内是否强制启用」 |

合法组合示例：`origin_status=observed` + `applicability_class=industry-specific` + `conditionality=conditional`（触发：目标采用同类先进制程/技术路线）。

旧标签映射：

- `source-observed` → 通常 `origin_status=observed`，再单独选 applicability_class。
- `institutional` / `industry-specific` / `optional` → 保留为 applicability_class 取值。

## 纳入 / 排除与层级传递（R36）

**Envelope 内 required** 当同时满足：

1. 对该模板 Core-fit 论证链必要；且
2. 不依赖单一源案例的专有程序（除非 Envelope 已声明该机构约束）；且
3. 缺少本节会使 Core-fit 判断无法形成。

**recommended**：提升质量但可缺省并限制结论。

**conditional**：业务模式、技术路线、交易类型、机构流程或证据可得性触发；须写启用条件、可替换部分、不适用处理。

**禁止**：

- 「源里出现过」→ 全体 IC Deck mandatory。
- 下层 industry-specific 无依据升格为模板全局 required。
- 章节适配偷偷扩大模板 `core_fit` / `adapt_fit`。

## 跨章节一致性

指标定义、期间、币种一致；`dependencies` 指向真实 ID；冲突结论类型须有裁决规则。

结构化校验：分析章节须有可识别的用途/内容/证据类指导；空标题 FAIL；附录可简化。

完整示例见 [章节示例](../../examples/shared/section_specification.example.md)。
