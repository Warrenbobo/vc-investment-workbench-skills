# 演示架构提取

## 架构与页映射

逐页记录：原页码、标题、父 section/subsection、primary_message、analytical_purpose、supporting_arguments、evidence_requirements、exhibits、narrative_role、前后页关系。区分标题明示的 observed 架构与依据主题连续性重建的 inferred 分组；无充分证据不能制造子章节。

封面、分隔、主叙事、备用、附录分别分类。标题可能是结论式，但新模板必须给出标题写法与需检验的判断类型，不照搬原结论。

为每个语义节点与建议页分配稳定 ID（如 `SEC-BQ`、`SUB-REV`、`S1`、`EX-REVENUE`）。章节规范、逐页规范、图表 schema 通过同一 ID 交叉引用，禁止同义异构标签导致断链。

## 页数分配与可核算预算

### 预算口径（必须明示）

每个 section/subsection 记录：

- `observed_slide_count`（仅内部）
- `recommended_slide_count` 或 `recommended_slide_range`
- `allocation_rationale`
- `count_scope`：是否含封面 / 目录 / 分隔 / 附录 / 备用
- `baseline_slide_ids[]`
- `conditional_adjustments[]`：可增/删/合并的页 ID 与触发条件

**默认口径**（用户未指明时采用并明示）：主叙事预算含封面、目录、分隔；备用与附录另列；条件页仅在启用时计入对应口径。

### 核算恒等式（R18 — 必须可逐项核对）

令（同一 `count_scope` 内）：

- `B` = `baseline_slide_ids` 集合（每个 ID 计 1；列表内禁止重复）
- `M` = 管理性页（封面/目录/分隔）在口径内且仍启用的数量
- `Add_on` = 当前触发的 Add 调整所新增、且属于本口径的页 ID 集合
- `Remove_on` = 当前触发的 Remove 所去掉、且原属于本口径的页 ID 集合
- `Merge_net` = 因 Merge 净减少的页数（见下）
- `Backup_on` / `Appendix_on` = 已触发且另列口径的备用/附录页集合

**Merge 净效应**：若将 `{X, Y, …}` 合并为保留页 `Z`（`Z` 可为新 ID 或保留的 X）：

- 从启用集合中移除被吸收的 ID；
- 确保 `Z` 在启用集合中恰好一次；
- `Merge_net = |{被吸收且原先计入的 ID}| − (1 if Z 原先不在启用集合 else 0)`  
  典型两页合一并保留其一：`Merge_net = 1`。

**主叙事启用总数**：

```text
enabled_core = |B| + M + |Add_on ∩ core_scope| − |Remove_on ∩ core_scope| − Merge_net_core
```

**另列预算**（不计入 `enabled_core`，除非 `count_scope` 明确合并）：

```text
enabled_backup   = |Backup_on|
enabled_appendix = |Appendix_on|
enabled_total_if_combined = enabled_core + enabled_backup + enabled_appendix
```

**父级推荐数** = 各子级启用页之和 + 仅属父级的共享页（共享页不得同时计入子级）。

**范围上下界**：必须由具体 Add/Remove/Merge 页 ID 导出：

- 下界 = 仅 `B`（及口径内必要 `M`）在无可选 Add、且所有可行 Remove/Merge 已应用后的最小可行集；
- 上界 = `B` + 全部可选 Add − 仅当条件允许的 Remove/Merge；
- 禁止只写 “3–5 页” 而无页 ID；上界不得超过已定义的条件页数量（校验器对荒谬范围如 0–987 判 FAIL）。

**一致性检查**：`|baseline_slide_ids|` 必须等于对外声明的 Total baseline；每个 baseline ID 必须有完整 slide 规范块；条件页仅在触发时进入启用集合。

观察值仅说明来源，不能成为新标的固定配额。同页跨主题时指定主要归属并交叉引用，防止重复预算。用户总长度优先；目标不可行时说明冲突，不能凭空压缩或假报合计。

### 增 / 删 / 合并规则（范围必须可执行）

| 动作 | 何时使用 | 对计数的影响 | 要求 |
|---|---|---|---|
| **Add** | 证据密度过高、需独立检验的子命题、用户允许加长 | `enabled += 1`（该口径） | 指定新 `slide_id`、父级、触发条件、从哪页拆出内容 |
| **Remove** | 与他页完全重复、纯分隔可省略、条件未触发 | `enabled −= 1` | 指定被删 `slide_id`、信息迁入何处或排除理由 |
| **Merge** | 两页共享同一判断且证据可同屏阅读 | 通常 `enabled −= Merge_net`（常见为 −1） | 指定保留 ID、被合并 ID、合并后字段仍完整 |

写入 `baseline_slide_ids` 的页，其触发条件须在该模板情境下**已满足**（或标为无条件 required）。不可把“尚未满足条件的 conditional 页”计入 baseline 却仍写 conditionality=conditional 而不说明条件已满足。

禁止：用 “flexible” 掩盖未列出的页；把必要页静默删除以迎合预算；条件备用页同时计入主叙事与备用而导致双计；Add 而不 Subtract 对应的 Remove/Merge。

## 每个建议页的完整规范（强制）

每个**分析页**（含启用的条件分析页）必须包含下列字段。确不适用时写字面值 `N/A` 并附一句理由；空白、省略或“见上”视为不完整，QA **拒绝**。

| 字段 | 要求 |
|---|---|
| `slide_id` | 全局唯一稳定 ID |
| `recommended_position` | 整数序位，或 `flexible` + 排序约束 |
| `parent_section` | 必填 |
| `parent_subsection` | 可空；空则 `N/A` + 理由 |
| `slide_title_guidance` | 标题写法与判断类型，非原结论照搬 |
| `primary_message` | 应检验的命题，非既定事实 |
| `analytical_purpose` | 在投资论证中的角色 |
| `required_content` | 需取得的事实字段 |
| `supporting_arguments` | 需检验的推理路径 |
| `evidence_requirements` | 材料类别、口径、缺失处理 |
| `recommended_exhibit` | type / purpose / schema_or_components；无图则 `N/A` + 理由 |
| `layout_guidance` | 可执行区域关系 |
| `information_hierarchy` | 阅读优先级 |
| `transition_logic` | 与前后页的论证衔接；末页可 `N/A`（收束）+ 理由 |
| `conditionality` | required / recommended / conditional + 触发条件 |

主消息、支持论据、必需证据三者不可互相替代。封面/纯分隔若保留在计划中，可对分析字段统一 `N/A（管理性页）`，但仍须有 `slide_id`、位置、角色与预算口径说明。

## 适用性（正交字段 + 受模板 Envelope 约束）

每页（分析页）除强制写作字段外，应能识别或继承：

- `origin_status`：observed / inferred / recommended
- `applicability_class`：core-transferable / industry-specific / institutional / optional
- `conditionality`：required / recommended / conditional + 触发条件

规则：

1. **required** = 在本模板 [Applicability Envelope](../shared/applicability_envelope.md) 的 Core-fit 范围内必需，不是全球所有项目必需。
2. institutional / industry-specific 默认 conditional，除非 Envelope 已将其定为 Core-fit 前提。
3. 页面适配不得无依据扩大模板 `core_fit` / `adapt_fit`。
4. **Content applicability** 受 Envelope 约束；`layout_guidance` / `information_hierarchy` 仅描述内容区域关系、信息优先级和阅读顺序，可另声明其结构性复用范围。不得在本 Skill 中提取颜色、字体、背景、装饰元素或视觉资产。

## 生成与核对程序

1. 先建立观察 slide map，再按显式分隔与连续主题形成章节树。为每个推断节点记录证据、置信度及替代解释。源标题含身份或既定结论时，输出改为中性分析任务。
2. 每个源页映射到保留的章节、图表、建议页或排除理由；一对多和多对一均允许。纯分隔/重复页可不占新分析页，独特实质信息不能因页数压缩而消失。
3. 根据共享章节规范制定建议页。建立 section_id ↔ slide_id ↔ exhibit_id 交叉表，消除矛盾与无必要重复。
4. 先明确预算口径；登记各分析章节、管理性页和备用页的固定基准数量，按统一口径求和。
5. 给每个基准建议页唯一 ID 和位置；flexible 也须说明排序约束且只计一次。建议范围围绕基准列出具体可增删合并页 ID 及触发条件。
6. 校验：父子分配 = 逐页计划；字段完整或合法 N/A；悬挂引用为 0；observed 计数不进入干净模板。
7. 投资论点、市场、财务预测、估值、风险、投资条款与各页结论之间的依赖无矛盾；同一指标定义与期间全局一致。

每页最后确认：一句话能说明要让读者判断什么；内容足以支撑该判断；图表回答同一问题；布局强调证据；不确定性可见；过渡推动投资论证；不存在未经证据支持的标的结论。
