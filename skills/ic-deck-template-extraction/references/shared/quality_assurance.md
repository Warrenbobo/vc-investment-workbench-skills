# 质量保证与交付

读取整个最终文件，不以查看局部片段代替审阅。维护内部结果，失败修改后重检；不能用静态格式通过代替内容验收。

## 七个硬闸门

1. **案例独立**：完整第二轮直接与间接泄漏检查，无已知实质案例内容；未能验证不标通过。
2. **结构完整**：对齐全部可识别一级、二级标题和实质内容；泛化/合并/排除有内部理由；无未解释遗漏。
3. **证据完整**：无捏造；inferred/recommended 不冒充 observed；判断类型不预设新标的结果。
4. **输出完整**：单一可读 `ic_deck_template.md`；Markdown 有效。
5. **输出清洁**：无观察页数、源映射、审计标记、案例身份。
6. **适用范围完整（R39）**：存在 Template Applicability Envelope；含 Core-fit / Adapt-fit / Out-of-scope（或中文等价）；依据含论证链/阶段/证据机制等，而非仅行业标签；无无依据的「适用全部同类行业/全部硬科技」主张。见 [applicability_envelope.md](applicability_envelope.md)。
7. **品牌边界正确（R50–R52）**：模板本身不携带来源案例的 Logo、品牌名称、品牌色、专有字体、水印或品牌化图片；提供中性品牌槽位；明确允许下游 IC Deck 在事实准确、分析相关且使用适当的前提下使用目标公司、产品、客户、供应商、合作伙伴、竞争者及产业生态的品牌资产。不得出现「最终 Deck 禁止所有 Logo / 品牌」等 blanket ban。见 [branding_neutrality.md](branding_neutrality.md)。

静态校验可形式化检查声明与关键字段是否存在；**过宽/过窄的语义判断**须 Agent 或人工对照源材料，不得仅凭静态 PASS 宣称语义适用范围已验证。

## 质量检查

- 覆盖台账真实；长文无静默截断。
- 章节/页使用正交三字段：`origin_status`、`applicability_class`、`conditionality`；`required` 不越出 Envelope。
- 下层模块不得无依据扩大模板整体范围；行业/机构方法默认 conditional。
- Slide：Content 与 Format 可迁移范围若声明，不得混淆。
- 品牌：来源品牌清除 ≠ 下游品牌禁用；Logo 不能单独证明客户、合作、订单或背书关系。
- 图表 schema、依赖、语言、交叉引用等同既有要求。

## 源到模板保真度（R05 — 有真实源时强制）

在代表性真实 Doc / Slides 输入上，对照源与输出检查：

| 维度 | 通过标准 |
|---|---|
| 标题完整性 | 可识别一级/二级均有去向；遗漏有理由 |
| 分析内容 | 实质论证进入章节/页规范，非空目录 |
| 图表保留 | 源中投资相关表图有 schema 或明确排除理由 |
| 幻灯片映射 | 每页有状态与去向；一对多/多对一有记录 |
| 写作风格 | 抽象为可执行规则 + 全新示例，非原文摘抄 |
| 案例泄漏 | 两轮检查无已知实质泄漏 |
| 提取缺口 | 不可读/未解决项在模板外披露，不假装完整 |

记录：遗漏、错误推断、未解决缺口。**未通过代表性真实源测试前，不得声称生产就绪。** 观察层或静态 PASS 不能替代本项。

## Slides Mode 专项（适用时必须执行）

### 逐页规范完整性（R02）

逐个建议分析页核对全部强制字段：`recommended_position`、`primary_message`、`analytical_purpose`、`required_content`、`supporting_arguments`、`evidence_requirements`、`recommended_exhibit`、`layout_guidance`、`information_hierarchy`、`transition_logic`、`conditionality`（外加 `slide_id`、`parent_section`、`slide_title_guidance`）。

- 缺字段且无合法 `N/A` + 理由 → **QA 拒绝**，不得交付为完整模板。
- 不得以一段通用布局覆盖全部页。

### 页数核算（R03 / R18）

- 使用完整恒等式：`enabled_core = |B| + |Add| − |Remove| − Merge_net`（另列 backup/appendix）。
- `|baseline_slide_ids|` 等于声明的 Total baseline；每个 baseline ID 有规范块。
- 范围的增/删/合并可追溯到具体页 ID；荒谬上界（如数百页备用）拒绝。
- 条件页未启用时不得计入主叙事；列入 baseline 的页须条件已满足或为 required。

### 清洁与多来源综合

- 原始页号、源标题（未泛化）、观察计数及审计映射不泄漏到干净模板。
- 多来源综合：Doc 与 Slides 各自独立覆盖；按语义节点协调；共有规范/图表只定义一次；独有信息有去向；来源优先级与冲突决议可追溯；单文件中的章节规范与逐页计划使用相同 ID、口径和证据要求。

## 自动化校验（交付强制 · Fail-Closed）

**运行时交付**（不依赖 `tests/`）：

```text
python scripts/quick_validate.py --template <ic_deck_template.md>
```

可选：`--mode doc|slides`；`--entity-list <protected_entities.txt>`。

校验器先将 Markdown 解析为结构模型，再检查：模式、逐页/章节规范、预算算术、全局交叉引用、清洁度。`CRITICAL`、读文件失败或零规则执行 → **阻止**完整交付声明。

规则：

1. 脚本可用 → 必须对本任务输出实际运行并得到无 CRITICAL 的静态结果。
2. 脚本不可用 → 人工按同等清单核对，交付消息声明限制。
3. 未提供 `--template` 且未执行 `--package`/`--run-tests` 的空跑 → FAIL。
4. 开发维护另跑：`python scripts/quick_validate.py --package`。仅当开发工作区提供 `tests/fixtures/` 时运行 `python scripts/quick_validate.py --run-tests`；未提供测试夹具时记录为 NOT RUN，不得将其包装为通过。

自动化不替代来源保真度与语义脱敏的人工复核。

## 完成判定

适用硬闸门、质量检查与**强制校验闸门**均通过才称完整。不能修复的提取问题在模板外指出具体范围、内容类型、影响及后续所需材料。可交付部分、无已知泄漏的草稿，必须称部分结果；已知泄漏或 CRITICAL 校验失败必须先移除/修复。

- 分层含义：静态结构 / 来源保真度（人工）/ 语义脱敏（人工）必须分开报告；静态 PASS 不得冒充后两者。
- 开发维护回归：若开发工作区存在 `tests/fixtures/`，运行 `python scripts/quick_validate.py --run-tests`；若不存在，明确记录 NOT RUN。
- 机密中间产物清理见 [confidential_material_handling.md](confidential_material_handling.md)。

无真实源文件或解析能力时不得伪称端到端通过。未运行不是通过。Critical 或校验未执行时不得宣称生产级验证完成。



## Visual Skill Handoff（仅工作流衔接，不属于本 Skill QA）

- 本 Skill 的内容模板通过适用 QA 后，才允许在 `general_template` + Slides Mode 路径询问用户是否增加视觉提取。
- `combined` 请求应把用户已明确授权的原始 Slides 文件引用交给 `visual-design-template-extraction`；不重复询问。
- `content_only` 不触发视觉交接；`visual_only` 不运行本 Skill。
- 视觉模板的解析、资产、Logo、HTML 和视觉保真 QA 完全由 Visual Skill 独立执行。本 Skill 不报告或代替 Visual Skill 的 QA 状态。
- 交接字段与授权要求见 [Workflow Handoff](workflow_handoff.md)。
