# IC 投资建议书幻灯片模板（硬科技核心芯片 · 项目投资建议书）

- template_mode：slide
- output_language：中文（zh-CN）

## 一、用途与适用范围

本模板从一份完整的「项目投资建议书」型幻灯片材料（投委会 / 立项口径）中提取可迁移写作结构，用于同类项目投资建议书（幻灯片式）的搭建（可迁移范围见下文「适用性契约」界定）。其输出目标为一份「去案例化」的 Markdown 模板，供下游参照撰写新标的材料；不用于对某一具体标的做投资评价，也不复制任何源案例事实。

- **形态**：幻灯片式（逐页标题 + 图表 / 表格 + 底部来源脚注），主叙事按「封面 → 目录 → 五章正文 → 尾页」展开，附录另列。
- **适用性契约（Applicability Envelope，模板级）**：以下五维依据与三层适用对可迁移范围作机读声明；行业名称仅作典型场景描述，不单独决定适用范围。

```text
applicability_envelope:
  decision_type: 硬科技一级市场股权投资 · 立项/投决口径的项目投资建议书（幻灯片式陈述）
  argument_chain: 技术路线前景 → 需求驱动 → 竞争与国产替代 → 团队能力 → 产品性能与量产 → 产业协同背书；财务 → 估值 → 回报 → 风险 → 投资方案
  stage_profile: 早期研发/客户导入期、尚未规模化销售、基期低营收或负利润、以 PS 倍数估值
  evidence_mechanisms: 流片/点亮/量产出货记录、客户导入与验收、第三方份额/出货/规模数据、可比产品参数对照、战略股东订单与采购、审计/未审财务报表
  institutional_or_deal_constraints: 先进制程代工合规许可、指令集/工艺路线、国产化率口径（industry-specific）；立项/投决机构程序页与请示格式（institutional）
  core_fit: 以「技术路线→产品兑现→客户导入→产业背书」为核心论证链、以 fabless 设计＋代工为主的核心芯片/主芯片标的（含 GPU/AI 加速/DPU/RISC-V 处理器/FPGA 等同类大芯片）；五章陈述与逐页结构可直接套用，主要替换证据与对象
  adapt_fit: 论证链成立但部分技术验证路径/商业模式图/行业条款/可比对象需替换时，按 conditional 启停模块（指令集/制程合规、国产化率口径、供应商集中度、战略股东协同页等）
  out_of_scope: 论证路径或关键证据机制明显不同的项目——如不以「产品性能兑现＋客户导入」为核心证据机制的软件/服务类、重资产自建产线、消费类芯片、非股权投资决策文件——不应直接套用，需重写多个核心章节
```

- **content_applicability（R38）**：上述 Envelope 约束「论证链/证据机制/行业方法」的适用范围。
- **format_reusability（R38）**：标题分章/图文对照/信息层级等布局惯例可在更广演示中复用，但不据此扩大论证 Envelope。
- **模块字段默认（可继承，R45）**：

```text
module_field_defaults:
  origin_status: observed
  applicability_class: core-transferable
  conditionality: required
```

  逐页/图表可显式覆盖；`conditional` 页须自带触发条件。
- **未知会事项**：来源中的公司、人名、客户、供应商、财务与估值实际数值、融资轮次与交易条款均不进入本模板；相应位置以占位符或字段定义替代，数值一律须下游重新取证。

## 二、章节架构与推荐页数（预算）

### 2.1 预算口径（count_scope）

- **主叙事（core）**：封面 + 目录 / 章节分隔 + 五章核心分析页 + 尾页。共 `baseline_slide_ids` 所列 `S1–S25`，**Total baseline：25**。
- **机构程序页与备用分析页（backup，另列）**：`B1–B4`，默认 conditional，不占用主叙事页数。
- **附录（appendix，另列）**：`A1–A4`，承载财务明细、预测假设、表决附件与技术背景，不占用主叙事页数。
- **预算恒等式**：`enabled_core = |B| + |Add_core| − |Remove_core| − Merge_net_core`；另列 `enabled_backup = |Backup_on|`、`enabled_appendix = |Appendix_on|`。默认无 Add/Remove/Merge 触发，故 `enabled_core = 25`。

### 2.2 章节树

- SEC-FM 前置页（管理性：封面 S1、目录 S2；机构记录页 B1/B2 另列）
- SEC-OV 项目概况（S3–S11）
- SEC-TH 投资逻辑（S12–S17；SUB-TH1–TH6）
- SEC-FIN 财务及估值分析（S18–S22）
- SEC-RISK 风险分析与应对（S23）
- SEC-TERM 投资方案及请示（S24；机构程序页 B3/B4 另列；尾页 S25）
- SEC-APP 附录（A1–A4）

### 2.3 baseline_slide_ids 与总页数

- **baseline_slide_ids**：S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18, S19, S20, S21, S22, S23, S24, S25
- **Total baseline**：25
- **另列**：备用页 B1、B2、B3、B4（各 conditional）；附录 A1、A2、A3、A4。

### 2.4 conditional_adjustments（主叙事增 / 删 / 合并）

- **Add**：
  - 新增 `S13a`（算力重构与并发调度瓶颈）+ `S13b`（服务器 / CPU 需求与市场规模）当证据密度高或需独立检验子命题时，从 S13（需求驱动）拆出；各触发时 `Add_core = +1`，启用页须补全逐页规范。
  - 新增 `S16a`（产品性能对照细则）当可比产品性能表需独立承载时，从 S16 拆出。
- **Remove**：
  - 移除 `S15`（团队能力）当团队已在 S9 完整覆盖且投资论点不再单独强调团队；`Remove_core = −1`，内容并回 S9。
  - 移除 `S19`（供应商与供应链）当供应风险已并入 S23 风险页；`Remove_core = −1`，内容并回 S23。
- **Merge**：
  - 合并 `S18`+`S19` → `S18M` 当预算紧张（`Merge_net = 1`）。
  - 合并 `S4`+`S5`（发展历程＋产品进展）→ `S4M` 当需压缩（`Merge_net = 1`）。

## 三、章节规范（SEC-*）

### SEC-OV 项目概况

- **标题 / ID**：项目概况；`SEC-OV`；无父级。
- **用途**：为下游建立标的的可核查事实基线（成立、业务、产品、客户、股权、融资、团队、知识产权），作为全部后续论证的基础输入。
- **关键问题**：标的是谁、做什么、进展到什么阶段？股权与控制权如何？历史融资与股东背景如何？团队与知识产权是否支撑其定位？
- **所需内容**：成立时间与注册地、主营业务与所处环节、行业定位表述、标杆客户及导入阶段、近期财务概况、历史股东类别、产品与代际进展、股权 / 控制权关系、融资轮次与投后估值脉络、核心团队履历、人员结构与知识产权数量与类别（均以字段定义呈现，不含源案例值）。
- **建议分析**：区分「管理层主张」与「可验证事实」；对「领先性 / 唯一性」表述转为需检验的判断；按产业链环节确认标的位置，而非仅按行业标签。
- **证据**：工商登记、公司章程、客户 / 供应商合同与验收、历轮融资协议、股权 / 一致行动安排、团队背调、专利检索与权属。缺失项向下游显式索要。
- **预期结论**：形成关于标的质地与可信度的有条件事实陈述，不预设投资结论。
- **图表**：EX-COMPANY、EX-MILESTONE、EX-PRODUCT、EX-CUSTOMER、EX-CAPTABLE、EX-FINROUNDS、EX-TEAM、EX-ORG、EX-IP。
- **依赖**：事实口径与 SEC-TH 论点、SEC-FIN 财务、SEC-RISK 风险一致。
- **origin_status**：observed（项目概况事实基线来自源材料）。
- **applicability_class**：core-transferable（对 Envelope 内核心论证链必要的事实基线）。
- **conditionality**：全部子页 required（在本模板 Envelope 内）。
- **inclusion / exclusion**：仅纳入能支撑后续论证的事实；纯经营细节视证据可得性降为 conditional 并注明缺口。
- **陷阱**：把「已导入」等同「已量产放量」；把「无实控人」直接判为治理缺陷而未说明一致行动或股东约束；用最高级表述替代可验证领先性证据。

### SEC-TH 投资逻辑

- **标题 / ID**：投资逻辑；`SEC-TH`。
- **用途**：以 4–6 条相对独立的论点论证「为什么现在投、为什么是这家」，每条论点遵循「行业 / 技术驱动 → 标的位置与优势 → 投资含义」。
- **关键问题**：技术路线是否有前景？需求是否在结构性扩张？竞争格局与替代空间如何？团队是否支撑？产品性能与量产是否兑现？有无产业龙头背书？
- **所需内容**：每条论点所需的第三方市场 / 技术证据、标的与可比对象的对照、下游标杆客户导入 / 出货证据、战略股东支持证据。
- **建议分析**：论点分层（技术、需求、竞争、团队、产品、协同）；每条给出独立可证伪检验，避免把六条凝练成一条重复论据。
- **证据**：第三方出货 / 规模 / 份额数据（标注口径与期间）、可比产品参数对照、客户导入与订单、战略股东投资与采购安排。数据来源类别须在脚注要求中列明。
- **预期结论**：逐条形成有条件的支撑或反驳判断，汇总为投资逻辑强度，不预设成立。
- **图表**：EX-VALUECHAIN、EX-MARKET、EX-SHARE、EX-PEER、EX-TEAM、EX-CUSTOMER、EX-CAPTABLE。
- **依赖**：论点中的市场 / 竞争事实须与 EX-MARKET / EX-SHARE 口径一致；团队论据与 SEC-OV 团队事实一致。
- **origin_status**：observed（六条投资论点来自源材料）。
- **applicability_class**：core-transferable；具体市场 / 技术前提（指令集、国产化率等）为 industry-specific → conditional。
- **conditionality**：required（投资逻辑为决策核心）；六个子论点取舍 conditional。
- **inclusion / exclusion**：无实质证据支撑的次要论据应降级或并入主论据，不凑条数。
- **陷阱**：用宏观行业增速替代标的可得市场；论点之间重复引用同一证据；把「大厂入局」直接等同于「标的受益」而未论证位置与竞争关系。

#### 投资逻辑子论点（SUB-TH1–TH6）

| 子章节 | 论点类型 | 需回答的核心问题 |
|---|---|---|
| SUB-TH1 技术路线与生态 | 技术路线前景 | 该指令集 / 工艺路线在目标市场是否具备性能、功耗、成本与生态的可比优势？ |
| SUB-TH2 需求驱动 | 需求结构性扩张 | 下游需求是否由新范式（如算力重构）驱动而非周期性波动？ |
| SUB-TH3 竞争格局与替代空间 | 格局与国产替代 | 份额格局如何？标的所处细分是否存在可量化替代空间与进入门槛？ |
| SUB-TH4 团队能力 | 团队支撑 | 核心团队履历是否直接对应所需的技术与量产能力，且已绑定？ |
| SUB-TH5 产品性能与量产 | 产品兑现 | 产品参数、流片 / 量产 / 导入进展是否已达可验证阶段？ |
| SUB-TH6 产业协同与战略支持 | 产业背书 | 战略股东是否构成实质性资金、订单与验证支持，而非仅财务性背书？ |

### SEC-FIN 财务及估值分析

- **标题 / ID**：财务及估值分析；`SEC-FIN`。
- **用途**：在事实基线上检验财务质量、供应依赖、盈利预测可信度，并形成估值与回报的敏感性判断。
- **关键问题**：历史财务是否支持产品进展的叙事？供应商是否构成集中 / 断供风险？预测假设是否可勾稽？估值方法与可比对象是否有据？回报对估值与退出假设的敏感性如何？
- **所需内容**：历史营收 / 利润 / 资产 / 现金口径与期间、供应商类别与集中度、收入与费用预测驱动、毛利率假设、可比公司选取依据、估值倍数方法、退出回报假设类别。
- **建议分析**：区分历史事实与预测假设；情景预测须说明变量与差异；可比公司按「目标市场 × 商业模式 × 客户购买动机 × 产业链位置」四要素论证而非行业标签；估值与回报给出敏感性而非点估计。
- **证据**：审计 / 未审财务报表、供应商台账、预测假设表、可比公司公开估值（标注时点）、交易模型。
- **预期结论**：形成财务质量、供应依赖、估值合理性、回报区间的有条件判断。
- **图表**：EX-FIN、EX-SUPPLIER、EX-FORECAST、EX-VALUATION、EX-RETURN。
- **依赖**：预测须与 SEC-TH 需求假设、SEC-OV 客户进展一致；估值与回报口径一致。
- **origin_status**：observed。
- **applicability_class**：core-transferable；可比公司选取与估值方法为 industry-specific → conditional。
- **conditionality**：required；情景与可比方法具体参数 conditional。
- **inclusion / exclusion**：供应商页在供应风险并入风险章时可 Remove。
- **陷阱**：基期负利润 / 零收入下套用常规同比或 PE；把可比公司估值当目标价；未说明退出时点与现金流时点就报告点估计 IRR。

### SEC-RISK 风险分析与应对

- **标题 / ID**：风险分析与应对；`SEC-RISK`。
- **用途**：识别关键风险并在「风险—说明—应对」结构下给出可检验的缓释路径。
- **关键问题**：供应链、市场导入、新品迭代等关键风险是什么？既有缓释的证据强度如何？未验证处如何限制结论？
- **所需内容**：每类风险的事实描述与缓释证据类别，不得用空泛承诺替代证据。
- **建议分析**：区分「已有反向证据的风险」与「证据不足的待验证事项」；缓释须可验证。
- **证据**：许可证 / 合规文件、产能安排、客户导入记录、研发资源与资金储备。
- **预期结论**：风险加权后的有条件判断，不预设低风险。
- **图表**：EX-RISK。
- **依赖**：与 SEC-OV 供应链、SEC-TH 市场导入、SEC-FIN 预测一致。
- **origin_status**：observed。
- **applicability_class**：core-transferable。
- **conditionality**：required。
- **陷阱**：把「信息缺口」直接写成「风险」；用主观措辞（“较高确定性”）替代可验证证据。

### SEC-TERM 投资方案及请示

- **标题 / ID**：投资方案及请示；`SEC-TERM`。
- **用途**：给出融资规模、估值、投资金额、方式与核心保护条款，并说明退出路径；请示页小结待批准事项。
- **关键问题**：融资 / 估值与投资金额是否与估值章一致？退出路径是否可验证？保护性条款（如回购触发与利率）如何表述？
- **所需内容**：拟投金额、投前 / 投后估值、方式（增资 / 受让）、核心条款类别（含回购触发条件与口径）、退出路径类别。
- **建议分析**：条款数值与估值章、回报章勾稽一致；退出路径给出可验证的时点与可比市值锚，不预设高确定性。
- **证据**：投资协议要素、可比退出 / 市值数据（标注时点与来源）。
- **预期结论**：形成待决策方案与请示事项的完整表述。
- **图表**：EX-EXIT、EX-TERMS、EX-COMMITTEE（机构程序）。
- **依赖**：与 SEC-FIN 估值、回报一致。
- **origin_status**：observed（核心条款与退出路径）；inferred / recommended（请示格式）。
- **applicability_class**：核心条款与退出为 core-transferable；立项评估会 / 请示格式为 institutional。
- **conditionality**：融资方案与退出路径 required；立项评估会与请示事项 conditional（institutional）。
- **陷阱**：估值、金额、退出时点在正文与请示之间不一致；把回购 / 优先清算等保护条款当作投资收益主来源。

### SEC-FM 前置页 / SEC-APP 附录（简述）

- **SEC-FM**：封面（S1）与目录（S2）为管理性页（origin_status=observed）；工作纪要（B1）与访谈明细（B2）为 institutional 记录页（applicability_class=institutional），默认 conditional。
- **SEC-APP**：财务明细（A1）、预测假设与情景（A2）、立项表决附件（A3）、技术背景（A4）；均另列、不计主叙事页数，供正文引用要点。

## 四、逐页规范（S* / B* / A*）

### S1 - 封面（管理性）

- **recommended_position**：1
- **parent_section**：N/A（管理性封面，无分析父级）
- **parent_subsection**：N/A（管理性封面）
- **slide_title_guidance**：材料名称（项目投资建议书）＋目标公司占位；不含投资结论
- **primary_message**：N/A（管理性页，无投资命题）
- **analytical_purpose**：N/A（管理性页）
- **required_content**：材料名称、目标公司名称占位、拟议场景（立项 / 投决）、撰写团队与日期占位、保密声明类别
- **supporting_arguments**：N/A（管理性页）
- **evidence_requirements**：N/A（管理性页）
- **recommended_exhibit**：N/A（封面无分析图表）
- **layout_guidance**：上区深色背景居中主 / 副标题，下区浅色带放置撰写团队与日期；中性、正式、对称
- **information_hierarchy**：标题 → 副标题 → 撰写信息
- **transition_logic**：进入工作纪要或目录页
- **conditionality**：required when 预算口径含封面；省略封面时可 Remove

### S2 - 目录与章节分隔（管理性）

- **recommended_position**：2
- **parent_section**：N/A（管理性目录，无分析父级）
- **parent_subsection**：N/A（管理性目录）
- **slide_title_guidance**：章节目录与分章分隔（目录 / 章节切换）
- **primary_message**：N/A（管理性页，无投资命题）
- **analytical_purpose**：N/A（管理性页）
- **required_content**：五章标题（项目概况 / 投资逻辑 / 财务及估值分析 / 风险分析与应对 / 投资方案及请示）及页码占位
- **supporting_arguments**：N/A（管理性页）
- **evidence_requirements**：N/A（管理性页）
- **recommended_exhibit**：N/A（目录无分析图表）
- **layout_guidance**：居中或左对齐章节目录，分章处复现分隔页标明当前章
- **information_hierarchy**：章节序号 → 章节名
- **transition_logic**：锚定后续章节，各章起始处复现以作分隔
- **conditionality**：required when 预算口径含目录 / 分隔

### S3 - 项目概况

- **recommended_position**：3
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以中性的标的定位写标题，领先性转需检验表述
- **primary_message**：检验标的基本面事实（成立、业务、环节、客户、财务概况、股东）是否可确认
- **analytical_purpose**：建立事实基线与标的定位
- **required_content**：成立时间、注册地、主营业务、产业链环节、行业定位声明、标杆客户及导入阶段、近期营收 / 利润概括、历史股东类别
- **supporting_arguments**：区分已确认事实与管理层 / 材料的定位主张；对“领先 / 唯一”逐项标注待验证
- **evidence_requirements**：工商 / 章程、客户合同、财务概要；口径与期间一致；缺失则标为待补
- **recommended_exhibit**：EX-COMPANY；单页事实概览
- **layout_guidance**：左列字段清单，右列定位与客户 / 财务状况要点，底部来源要求
- **information_hierarchy**：基本事实 → 定位主张 → 待验证项
- **transition_logic**：导入后续发展历程与产品进展
- **conditionality**：required 基准页

### S4 - 发展历程

- **recommended_position**：4
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：里程碑式标题，标明关键时间节点含义
- **primary_message**：检验关键里程碑（成立、授权、流片、点亮、许可、量产、迁址等）是否构成连贯进展
- **analytical_purpose**：为「技术兑现进度」提供时间维度的证据链
- **required_content**：逐年里程碑事件、对应产品或能力节点、与后续章节的一致性
- **supporting_arguments**：里程碑真实性与其对产品 / 量产的支撑关系
- **evidence_requirements**：内部里程碑记录、流片 / 点亮 / 交付佐证；缺凭证的里程碑标注
- **recommended_exhibit**：EX-MILESTONE；横向时间线
- **layout_guidance**：横向时间轴，节点配简短标注，下方补充说明
- **information_hierarchy**：时间轴 → 关键节点解释
- **transition_logic**：连接到产品与研发进展
- **conditionality**：required 基准页

### S5 - 主要产品及研发进展

- **recommended_position**：5
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以产品代际与量产状态写标题，性能表述转需检验
- **primary_message**：检验当前量产产品与规划代际的可兑现性（架构、工艺、核数、流片 / 量产时点）
- **analytical_purpose**：为「产品性能与量产进展」提供技术载体
- **required_content**：量产产品规格（架构版本 / 工艺 / 核数 / 优化点）、规划产品路线（制程 / 代际提升）、流片与量产时点
- **supporting_arguments**：性能 / 功耗优势的机制与证据；下一代路线可达性
- **evidence_requirements**：流片 / 点亮 / 交付记录、产品规格与测试数据；性能主张须有对照佐证
- **recommended_exhibit**：EX-PRODUCT；规格表＋路线图
- **layout_guidance**：左侧规格表，右侧代际路线图，底部来源
- **information_hierarchy**：量产现状 → 代际规划 → 兑现时点
- **transition_logic**：引出客户与导入进展
- **conditionality**：required 基准页

### S6 - 客户及导入进展

- **recommended_position**：6
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以客户分层与导入阶段写标题，不预设放量
- **primary_message**：检验直接 / 最终客户结构与导入进度是否支持「规模化销售」预期
- **analytical_purpose**：连接产品能力与收入兑现
- **required_content**：直接客户（整机 / 渠道）与最终客户分层、各客户导入阶段（批量 / 灰度 / 测试 / 导入）、订单与验收状态
- **supporting_arguments**：区分「已批量出货」与「导入中」；导入客户数量与收入贡献的关系
- **evidence_requirements**：客户合同、订单、验收记录；分客户口径与期间一致
- **recommended_exhibit**：EX-CUSTOMER；分阶段导入进度表
- **layout_guidance**：主表列阶段 / 客户 / 进度说明，底部注释订单与确认口径
- **information_hierarchy**：客户分层 → 导入阶段 → 收入含义
- **transition_logic**：引出股权结构与股东支持
- **conditionality**：required 基准页

### S7 - 股权结构与控制权

- **recommended_position**：7
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以控制权与团队绑定写标题，不预设治理结论
- **primary_message**：检验实控权状态、团队 / 机构 / 产业股东结构与一致行动安排的治理含义
- **analytical_purpose**：为治理风险与团队绑定提供结构证据
- **required_content**：团队 / 机构 / 产业股东分组与占比、实控人或「无实控人」状态、一致行动 / 持股平台安排
- **supporting_arguments**：控制权是否稳定、团队是否实质绑定、产业股东是财务还是战略角色
- **evidence_requirements**：股权结构表、一致行动协议、持股平台文件
- **recommended_exhibit**：EX-CAPTABLE；汇聚型层级图
- **layout_guidance**：上区文字说明，下区三组股东汇聚指向底部标的公司
- **information_hierarchy**：控制权结论 → 分组结构 → 节点关系
- **transition_logic**：引出历史融资与资本结构
- **conditionality**：required 基准页

### S8 - 历史融资与资本结构

- **recommended_position**：8
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以融资阶段与估值脉络写标题，不预设估值合理性
- **primary_message**：检验历轮融资规模、估值轨迹与股东构成对定价与治理的影响
- **analytical_purpose**：为估值章的定价锚提供历史参照
- **required_content**：融资轮次 / 时间 / 金额 / 投后估值 / 机构角色、累计融资规模、当前资本结构
- **supporting_arguments**：估值增速与里程碑的匹配；机构股东（财务 vs 产业）角色
- **evidence_requirements**：历轮融资协议、投后估值凭证
- **recommended_exhibit**：EX-FINROUNDS；融资阶段表
- **layout_guidance**：主表列轮次 / 金额 / 估值 / 机构，底部累计说明
- **information_hierarchy**：轮次轨迹 → 估值脉络 → 股东角色
- **transition_logic**：引出核心团队
- **conditionality**：required 基准页

### S9 - 核心团队

- **recommended_position**：9
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以团队履历与产品 / 量产对应关系写标题
- **primary_message**：检验核心高管履历是否直接对应所需技术与量产能力，且已与公司绑定
- **analytical_purpose**：支撑团队能力论点与技术兑现可信度
- **required_content**：关键高管（董事长 / CTO / COO / 产品与中后端 VP / 销售 VP）履历要点及职责分工
- **supporting_arguments**：履历代表性（是否主导过同代际产品量产）与「经验↔当前产品」的映射
- **evidence_requirements**：履历背调、过往产品 / 量产佐证、持股绑定
- **recommended_exhibit**：EX-TEAM；履历表
- **layout_guidance**：分栏履历卡，突出「经验↔岗位」对应
- **information_hierarchy**：关键岗位 → 履历对标 → 绑定状态
- **transition_logic**：进入人员结构与知识产权
- **conditionality**：required 基准页

### S10 - 人员结构与组织架构

- **recommended_position**：10
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以人员规模与研发占比写标题，不预设组织能力
- **primary_message**：检验人员规模、研发 / 学历结构与组织分布是否支撑研发与商业化
- **analytical_purpose**：为研发投入与组织执行力提供结构证据
- **required_content**：员工总数、研发占比、学历结构、办公分布、组织架构
- **supporting_arguments**：研发占比与产品进度的匹配；组织扩张的合理性
- **evidence_requirements**：员工名册 / 薪酬与人力统计、组织架构图
- **recommended_exhibit**：EX-ORG；组织架构＋结构指标
- **layout_guidance**：上区组织架构图，下区结构指标，底部口径
- **information_hierarchy**：总规模 → 结构占比 → 组织分布
- **transition_logic**：引出知识产权与壁垒
- **conditionality**：required 基准页

### S11 - 知识产权与行业壁垒

- **recommended_position**：11
- **parent_section**：项目概况（SEC-OV）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以专利 / 软著与壁垒写标题，不预设技术护城河
- **primary_message**：检验知识产权数量、类别、权属与来源所述的研发 / 工艺 / 产能壁垒是否可验证
- **analytical_purpose**：为技术壁垒与产品可兑现性提供佐证
- **required_content**：发明专利申请 / 授权数、软著数、代表性专利类别、壁垒维度（周期 / 资金 / 架构 / 验证 / 产能）
- **supporting_arguments**：专利质量与产品核心技术的对应；壁垒是否构成进入门槛
- **evidence_requirements**：专利检索与权属记录、软著登记
- **recommended_exhibit**：EX-IP；专利 / 软著表＋壁垒要点
- **layout_guidance**：左表右壁垒要点，或上下分栏
- **information_hierarchy**：数量 → 质量 / 权属 → 壁垒
- **transition_logic**：进入投资逻辑章（收束事实基线）
- **conditionality**：required 基准页

### S12 - 投资逻辑一：技术路线与生态

- **recommended_position**：12
- **parent_section**：投资逻辑（SEC-TH）
- **parent_subsection**：技术路线与生态（SUB-TH1）
- **slide_title_guidance**：结论式标题（技术路线前景），但保留「待检验」语气
- **primary_message**：检验该技术路线在目标市场是否具备性能、功耗、成本与生态的可比优势
- **analytical_purpose**：论证技术路线的长期可行性
- **required_content**：产业链上游 / 中游 / 下游结构、技术路线对比（指令集 / 工艺 / 性能 / 功耗 / 成本）、生态成熟度、海外布局进展
- **supporting_arguments**：产业链位置与价值量；与主流路线的性能 / 功耗对照；生态与战略布局的证据
- **evidence_requirements**：第三方架构市占与产品进展、性能 / 成本对比数据（口径与期间一致）
- **recommended_exhibit**：EX-VALUECHAIN；产业链图＋路线对比
- **layout_guidance**：上文下图或图文左右对照，底部来源脚注
- **information_hierarchy**：路线判断 → 产业链证据 → 生态 / 布局佐证
- **transition_logic**：由技术路线引出需求驱动（S13）
- **conditionality**：required 基准页

### S13 - 投资逻辑二：需求驱动

- **recommended_position**：13
- **parent_section**：投资逻辑（SEC-TH）
- **parent_subsection**：需求驱动（SUB-TH2）
- **slide_title_guidance**：结论式标题（需求结构性扩张），附触发条件
- **primary_message**：检验下游需求是否由新范式驱动而非周期波动，且量价可量化
- **analytical_purpose**：论证标的所在市场的需求空间
- **required_content**：需求范式转变机制、服务器 / CPU 出货量与市场规模、下游应用结构
- **supporting_arguments**：范式变化如何抬高单机 / 单集群对 CPU 的需求；市场规模与增速的可量化依据
- **evidence_requirements**：第三方出货 / 规模 / 结构数据（口径与期间一致）
- **recommended_exhibit**：EX-MARKET；出货量＋规模趋势图
- **layout_guidance**：左规模右出货（或双图），图上方标题、底部来源
- **information_hierarchy**：需求机制 → 量 → 价 → 应用结构
- **transition_logic**：由需求抛出竞争格局（S14）
- **conditionality**：required 基准页；证据密度高时 Add S13a/S13b

### S14 - 投资逻辑三：竞争格局与替代空间

- **recommended_position**：14
- **parent_section**：投资逻辑（SEC-TH）
- **parent_subsection**：竞争格局与替代空间（SUB-TH3）
- **slide_title_guidance**：结论式标题（格局清晰、替代空间大），注意可证伪
- **primary_message**：检验标的所在细分是否具备可量化的国产替代空间与进入门槛
- **analytical_purpose**：论证标的的成长空间与竞争位置
- **required_content**：份额格局（海外 / 国产）、分下游国产化率、可比玩家架构 / 工艺 / 定位
- **supporting_arguments**：替代空间的可量化口径；进入门槛；标的相对可比玩家的差异化
- **evidence_requirements**：第三方份额 / 国产化率数据（口径标注）
- **recommended_exhibit**：EX-SHARE；份额饼图＋分市场国产化对比
- **layout_guidance**：左份额饼图，右分市场对比框，底部来源
- **information_hierarchy**：份额格局 → 替代空间 → 门槛与差异
- **transition_logic**：由竞争位置引出团队能否兑现（S15）
- **conditionality**：required 基准页

### S15 - 投资逻辑四：团队能力

- **recommended_position**：15
- **parent_section**：投资逻辑（SEC-TH）
- **parent_subsection**：团队能力（SUB-TH4）
- **slide_title_guidance**：以团队经验对应产品 / 量产难点写标题
- **primary_message**：检验核心团队履历是否可直接迁移到当前产品的技术与量产，且已绑定
- **analytical_purpose**：将团队事实转化为投资论点
- **required_content**：CEO / CTO / COO 的关键经验与历史量产成果
- **supporting_arguments**：经验稀缺性与「经验↔当前难点」的映射；绑定状态
- **evidence_requirements**：背调与历史产品 / 量产佐证
- **recommended_exhibit**：EX-TEAM；复用团队履历
- **layout_guidance**：分栏履历＋经验对标
- **information_hierarchy**：经验稀缺性 → 点对点映射 → 绑定
- **transition_logic**：由团队能力过渡到产品性能实证（S16）
- **conditionality**：required 基准页；团队已在 S9 充分覆盖且论点不重复强调时可 Remove 并回 S9

### S16 - 投资逻辑五：产品性能与量产

- **recommended_position**：16
- **parent_section**：投资逻辑（SEC-TH）
- **parent_subsection**：产品性能与量产（SUB-TH5）
- **slide_title_guidance**：以性能对标与量产进展写标题，不预设领先
- **primary_message**：检验产品参数、量产状态与许可 / 产能进展是否使「性能领先＋可量产」成立
- **analytical_purpose**：论证产品竞争壁垒与兑现能力
- **required_content**：可比产品性能对照（架构 / 工艺 / DIE / 核数 / 频率 / 功耗）、量产与许可 / 产能状态
- **supporting_arguments**：性能与功耗在可比口径下的相对位置；量产许可 / 产能是否稳定
- **evidence_requirements**：可比参数对照与测试数据、许可 / 产能文件
- **recommended_exhibit**：EX-PEER；可比产品对照表
- **layout_guidance**：主表列可比产品参数，底部注明口径与来源
- **information_hierarchy**：性能对标 → 量产状态 → 领先性判断
- **transition_logic**：由产品兑现引出产业背书（S17）
- **conditionality**：required 基准页；可比表密集时 Add S16a

### S17 - 投资逻辑六：产业协同与战略支持

- **recommended_position**：17
- **parent_section**：投资逻辑（SEC-TH）
- **parent_subsection**：产业协同与战略支持（SUB-TH6）
- **slide_title_guidance**：以战略股东的资金 / 订单 / 验证支持写标题，不预设业绩确定性
- **primary_message**：检验产业股东是否构成实质性资金、订单与验证支持，而非仅财务背书
- **analytical_purpose**：论证业绩放量的可兑现性与协同效应
- **required_content**：战略股东持股 / 增资、采购需求规模、验证与量产协同
- **supporting_arguments**：「唯一 / 独家支持」主张的可验证性；采购规模与订单的实际转化
- **evidence_requirements**：增资协议、股东采购 / 订单记录、协同验证进展
- **recommended_exhibit**：EX-CAPTABLE（股东）＋EX-CUSTOMER（订单）
- **layout_guidance**：左战略股东关系，右采购 / 订单证据，底部来源
- **information_hierarchy**：背书主张 → 资金 / 订单证据 → 转化含义
- **transition_logic**：收束投资逻辑，进入财务及估值章
- **conditionality**：required 基准页

### S18 - 财务分析

- **recommended_position**：18
- **parent_section**：财务及估值分析（SEC-FIN）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以财务质量写标题，不预设改善
- **primary_message**：检验历史营收 / 利润 / 资产 / 现金与研发投入是否与「量产放量」叙事一致
- **analytical_purpose**：建立财务质量基线
- **required_content**：营收 / 净利 / 总资产 / 净资产 / 货币资金 / 研发 / 管理费用的历史口径与期间
- **supporting_arguments**：研发费用构成与阶段匹配；现金储备与资产负债质量
- **evidence_requirements**：财务报表；口径、期间、合并范围一致
- **recommended_exhibit**：EX-FIN；财务趋势表
- **layout_guidance**：主表列主要科目，图下方注释口径
- **information_hierarchy**：规模 → 结构 → 质量判断
- **transition_logic**：引出供应商与供应链（S19）
- **conditionality**：required 基准页

### S19 - 供应商与供应链

- **recommended_position**：19
- **parent_section**：财务及估值分析（SEC-FIN）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以供应链集中度与合规写标题，不预设安全
- **primary_message**：检验晶圆代工 / 封装测试 / IP / EDA 供应商结构与断供 / 合规风险
- **analytical_purpose**：支撑供应风险与产品可兑现判断
- **required_content**：代工 / 封测 / IP / EDA 供应类别与集中度、许可与合规状态
- **supporting_arguments**：供应类别集中度与替代方案；许可 / 合规的稳定性
- **evidence_requirements**：供应商台账、许可 / 合规文件
- **recommended_exhibit**：EX-SUPPLIER；供应商表
- **layout_guidance**：主表列供应商类别 / 采购内容，底部备注集中度
- **information_hierarchy**：供应类别 → 集中度 → 风险 / 合规
- **transition_logic**：由供应稳定引出盈利预测（S20）
- **conditionality**：required 基准页；供应风险并入 S23 时可 Remove

### S20 - 盈利预测

- **recommended_position**：20
- **parent_section**：财务及估值分析（SEC-FIN）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以情景预测写标题，标明假设与不预设高增
- **primary_message**：检验乐观 / 中性 / 悲观情景的收入、毛利与费用假设是否可勾稽
- **analytical_purpose**：为估值与回报提供输入
- **required_content**：收入 / 成本 / 毛利 / 研发 / 管理 / 销售 / 净利的多情景预测与驱动定义
- **supporting_arguments**：收入驱动与客户进展一致；毛利率维持假设的依据；费用历史与预测的衔接
- **evidence_requirements**：预测假设表、驱动变量定义、期间口径
- **recommended_exhibit**：EX-FORECAST；三情景预测表
- **layout_guidance**：主表列三情景×三年，图下方假设脚注
- **information_hierarchy**：假设 → 情景差异 → 净利轨迹
- **transition_logic**：将预测输入估值（S21）
- **conditionality**：required 基准页

### S21 - 估值分析

- **recommended_position**：21
- **parent_section**：财务及估值分析（SEC-FIN）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以估值方法与区间写标题，不预设合理
- **primary_message**：检验可比对象选取与估值方法是否使拟投估值落在有据区间
- **analytical_purpose**：为交易定价提供依据
- **required_content**：可比上市 / 非上市标的三要素（市场 / 模式 / 环节）、估值倍数方法、流动性 / 稀缺性调整、拟投估值区间
- **supporting_arguments**：可比性四要素论证（目标市场 / 商业模式 / 客户动机 / 链位置）；方法参数定义
- **evidence_requirements**：可比公司公开估值（标注时点与来源）、倍数方法参数
- **recommended_exhibit**：EX-VALUATION；可比倍数与估值测算表
- **layout_guidance**：左可比表右测算，底部来源与口径
- **information_hierarchy**：可比依据 → 倍数 / 调整 → 估值区间
- **transition_logic**：由估值引出回报测算（S22）
- **conditionality**：required 基准页

### S22 - 投资收益测算

- **recommended_position**：22
- **parent_section**：财务及估值分析（SEC-FIN）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以回报敏感性写标题，不预设高回报
- **primary_message**：检验退出假设与估值倍数对 IRR 的敏感性区间
- **analytical_purpose**：定量的风险-收益判断输入
- **required_content**：退出时点 / 路径 / 倍数敏感矩阵、IRR 计算口径
- **supporting_arguments**：退出倍数与时点的可验证依据；不同预测情景下的回报区间
- **evidence_requirements**：交易模型、退出假设表、现金流时点
- **recommended_exhibit**：EX-RETURN；敏感性矩阵
- **layout_guidance**：主表列 PS×情景 的 IRR 矩阵，底部假设注释
- **information_hierarchy**：退出假设 → 敏感性 → 回报区间
- **transition_logic**：将回报与风险并置（S23）
- **conditionality**：required 基准页

### S23 - 风险分析与应对

- **recommended_position**：23
- **parent_section**：风险分析与应对（SEC-RISK）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以关键风险与缓释写标题，不预设低风险
- **primary_message**：检验关键风险（供应链 / 市场导入 / 新品迭代）及缓释的证据强度
- **analytical_purpose**：风险加权后的投资判断
- **required_content**：每类风险的说明与应对措施、缓释证据类别、待验证事项
- **supporting_arguments**：区分「已缓释」与「待验证」；缓释存在于材料但未披露者不臆测
- **evidence_requirements**：许可 / 合规、客户导入、研发资源与资金储备证据
- **recommended_exhibit**：EX-RISK；风险-缓释矩阵
- **layout_guidance**：主表三列（风险 / 说明 / 应对），下方标注缓释证据强度
- **information_hierarchy**：风险 → 说明 → 应对 / 待验证
- **transition_logic**：由风险引出投资方案与保护性条款（S24）
- **conditionality**：required 基准页

### S24 - 融资方案与退出路径

- **recommended_position**：24
- **parent_section**：投资方案及请示（SEC-TERM）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：以融资规模 / 估值与退出写标题，不预设退出确定性
- **primary_message**：检验融资 / 估值 / 投资金额与退出路径之间是否一致且可验证
- **analytical_purpose**：形成待决策方案
- **required_content**：拟融资规模、投前 / 投后估值、意向机构、退出路径（IPO / 转让 / 并购）及各自时点与可比锚
- **supporting_arguments**：退出路径的可验证时点与市值锚；与估值 / 回报章一致性
- **evidence_requirements**：投资协议要素、可比退出 / 市值数据（标注时点与来源）
- **recommended_exhibit**：EX-EXIT；退出路径＋可比锚
- **layout_guidance**：左融资方案右退出路径分栏，底部来源
- **information_hierarchy**：融资 / 估值 → 退出路径 → 可比锚
- **transition_logic**：收束于请示事项；机构程序 B3/B4 另列
- **conditionality**：required 基准页

### S25 - 尾页（管理性）

- **recommended_position**：25
- **parent_section**：N/A（管理性尾页，无分析父级）
- **parent_subsection**：N/A（管理性尾页）
- **slide_title_guidance**：投资机构署名与联系方式占位
- **primary_message**：N/A（管理性页，无投资命题）
- **analytical_purpose**：N/A（管理性尾页）
- **required_content**：机构名称、地址、联系方式占位
- **supporting_arguments**：N/A（管理性页）
- **evidence_requirements**：N/A（管理性页）
- **recommended_exhibit**：N/A（尾页无分析图表）
- **layout_guidance**：居中机构署名与联系信息
- **information_hierarchy**：机构名 → 联系方式
- **transition_logic**：N/A（收束页）
- **conditionality**：required when 预算口径含尾页

### B1 - 工作纪要（机构程序，另列）

- **recommended_position**：flexible，位于封面之后、目录之前
- **parent_section**：前置页（SEC-FM）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：尽调工作记录标题，标注时间与事项
- **primary_message**：N/A（机构程序页，无独立投资命题）
- **analytical_purpose**：记录立项前接触 / 访谈 / 决策流程，供机构留痕
- **required_content**：时间、事项类别（接触 / 保密 / 访谈 / 立项 / 风控）、具体工作概述
- **supporting_arguments**：N/A（机构程序页）
- **evidence_requirements**：N/A（机构程序页，内部记录）
- **recommended_exhibit**：N/A（工作记录表，无分析图表）
- **layout_guidance**：表格式（时间 / 事项 / 内容），按时间排序
- **information_hierarchy**：时间 → 事项类别 → 内容
- **transition_logic**：承接封面，引出访谈明细或目录
- **conditionality**：conditional（institutional，仅当下游声明适用该机构流程时启用）

### B2 - 调研访谈明细（机构程序，另列）

- **recommended_position**：flexible，紧随 B1
- **parent_section**：前置页（SEC-FM）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：访谈对象分类标题
- **primary_message**：N/A（机构程序页，无独立投资命题）
- **analytical_purpose**：汇总尽调访谈覆盖范围（客户 / 专家 / 机构 / 竞对 / 高管）
- **required_content**：访谈对象分类与数量、对象角色占位
- **supporting_arguments**：N/A（机构程序页）
- **evidence_requirements**：N/A（机构程序页，内部记录）
- **recommended_exhibit**：N/A（分类清单，无分析图表）
- **layout_guidance**：分栏分类清单（类别 → 角色占位）
- **information_hierarchy**：分类 → 覆盖数量
- **transition_logic**：进入目录
- **conditionality**：conditional（institutional，仅当下游声明适用时启用）

### B3 - 立项评估会意见（机构程序，另列）

- **recommended_position**：flexible，位于 S24 之后
- **parent_section**：投资方案及请示（SEC-TERM）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：立项 / 投决评估会意见标题
- **primary_message**：检验主管部门 / 行业专家意见是否构成立项决策依据
- **analytical_purpose**：记录机构决策程序结论
- **required_content**：评审人角色、项目亮点、关注 / 建议、表决意见
- **supporting_arguments**：意见与后续方案 / 风险的衔接
- **evidence_requirements**：会议表决记录、评审意见
- **recommended_exhibit**：EX-COMMITTEE；意见汇总表
- **layout_guidance**：表格式（评审人 / 亮点 / 建议 / 意见）
- **information_hierarchy**：结论 → 亮点 → 关注 / 建议
- **transition_logic**：与请示事项衔接
- **conditionality**：conditional（institutional，仅当适用该机构立项 / 投决程序时启用）

### B4 - 请示事项（机构程序，另列）

- **recommended_position**：flexible，位于 B3 之后
- **parent_section**：投资方案及请示（SEC-TERM）
- **parent_subsection**：N/A（无子章节）
- **slide_title_guidance**：待批准事项标题
- **primary_message**：检验待批准条款（估值 / 金额 / 方式 / 保护性条款）与正文的一致性
- **analytical_purpose**：供决策审批的条款小结
- **required_content**：投资估值、金额、方式、回购 / 保护性条款类别及触发口径
- **supporting_arguments**：条款与估值章、回报章一致性
- **evidence_requirements**：投资协议要素、条款定义
- **recommended_exhibit**：EX-TERMS；条款清单
- **layout_guidance**：编号清单列条款
- **information_hierarchy**：估值 → 金额 → 方式 → 核心条款
- **transition_logic**：进入尾页
- **conditionality**：conditional（institutional，仅当适用该机构请示格式时启用）

### A1 - 财务报表明细（附录，另列）

- **recommended_position**：flexible，附录区首位
- **parent_section**：附录（SEC-APP）
- **parent_subsection**：财务明细
- **slide_title_guidance**：资产负债表 / 利润表 / 现金流量表明细标题
- **primary_message**：承载正文财务分析的完整科目明细
- **analytical_purpose**：为 S18 提供可追溯科目
- **required_content**：各报表科目、期间口径、关键科目注释
- **supporting_arguments**：科目勾稽与质量判断
- **evidence_requirements**：完整财务报表
- **recommended_exhibit**：EX-FIN（明细承继）
- **layout_guidance**：均为表格式，分页承载
- **information_hierarchy**：报表 → 科目 → 注释
- **transition_logic**：承接财务章，后续接预测假设
- **conditionality**：conditional（附录，仅当正文需明细追溯时启用）

### A2 - 财务预测基本假设与情景（附录，另列）

- **recommended_position**：flexible，附录区次位
- **parent_section**：附录（SEC-APP）
- **parent_subsection**：预测假设
- **slide_title_guidance**：预测假设与三情景标题
- **primary_message**：承载预测的收入 / 费用 / 毛利假设与三情景完整表
- **analytical_purpose**：为 S20 / S22 提供假设与情景明细
- **required_content**：收入折扣 / 费用周期 / 毛利率等假设、三情景×三年的完整预测表
- **supporting_arguments**：假设依据与情景差异变量
- **evidence_requirements**：预测假设表、驱动变量定义
- **recommended_exhibit**：EX-FORECAST（明细承继）
- **layout_guidance**：表格式，分情景列示
- **information_hierarchy**：假设 → 情景表 → 差异说明
- **transition_logic**：承接预测，后续接表决附件
- **conditionality**：conditional（附录，仅当正文需完整情景追溯时启用）

### A3 - 立项评估会表决附件（附录，另列）

- **recommended_position**：flexible，附录区
- **parent_section**：附录（SEC-APP）
- **parent_subsection**：决策附件
- **slide_title_guidance**：表决票 / 评审意见附件标题
- **primary_message**：承载立项评估会逐份表决意见原件
- **analytical_purpose**：为 B3 提供逐份记录
- **required_content**：主办部门意见、专家意见原文与表决结论
- **supporting_arguments**：N/A（附件存档）
- **evidence_requirements**：会议表决记录原件
- **recommended_exhibit**：EX-COMMITTEE（明细承继）
- **layout_guidance**：表格式逐份列示
- **information_hierarchy**：意见主体 → 结论 → 观点
- **transition_logic**：决策附件收束
- **conditionality**：conditional（institutional 附件）

### A4 - 技术背景附录（附录，另列）

- **recommended_position**：flexible，附录区
- **parent_section**：附录（SEC-APP）
- **parent_subsection**：技术背景
- **slide_title_guidance**：技术原理 / 性能对比 / 行业壁垒标题
- **primary_message**：承载技术原理、性能对照与行业壁垒等科普 / 佐证材料
- **analytical_purpose**：为投资逻辑章的技术论据提供背景支撑
- **required_content**：技术原理、可比性能 / 能效对照、行业壁垒维度
- **supporting_arguments**：技术与壁垒论据的补充
- **evidence_requirements**：技术文档、第三方性能 / 壁垒资料
- **recommended_exhibit**：EX-PEER；EX-VALUECHAIN（复用）
- **layout_guidance**：图文对照，图上方标题、底部来源
- **information_hierarchy**：原理 → 对比 → 壁垒
- **transition_logic**：背景附录收束
- **conditionality**：conditional（附录，仅当技术背景需独立承载时启用）

## 五、图表 schema 目录（EX-*）

以下 schema 均为去案例化的字段 / 组件定义；涉及数值推导者补齐定量扩展字段（input_variables / units / formulae / time_periods / dependencies / evidence_sources / interpretation_guidance / missing_data_treatment）。

### EX-COMPANY — 项目概况表

- 用途：承载标的公司基本事实与定位，供下游逐项核验。
- 使用条件：核心事实页；required；origin_status=observed；applicability_class=core-transferable。
- 字段 / 组件：成立时间、注册地、主营业务、产业链环节、行业定位声明、标杆客户及阶段、近期财务概括、历史股东类别（均以字段定义呈现）。
- 单位 / 期间：日期、金额单位、客户导入阶段枚举。
- 预期解释：区分「已确认事实」与「定位主张」；后者转为需检验判断。
- 局限：定位表述未附证据时，不写入肯定结论。

### EX-MILESTONE — 发展历程时间线

- 用途：承载关键里程碑的时间顺序。
- 使用条件：required；origin_status=observed；applicability_class=core-transferable。
- 字段：年份 / 节点、事件、对应产品 / 能力、后续章节一致性标注。
- 计算：无（时间线图解）；`formulae` = N/A（非计算图解）。
- 预期解释：检验里程碑连贯性与证据链是否闭合。
- 局限：里程碑凭证缺失时标注待验证，不当作既定事实。

### EX-PRODUCT — 产品与路线图

- 用途：承载量产 / 规划产品的规格与代际。
- 字段：架构版本、工艺、核数、代际提升点、流片 / 量产时点。
- 预期解释：以规格对照检验性能主张，不预设领先。
- 局限：性能主张无对照测试时仅列规格，不下结论。

### EX-CUSTOMER — 客户导入进度表

- 用途：承载直接 / 最终客户分层与导入阶段。
- 字段：客户角色（直接 / 最终）、导入阶段（批量 / 灰度 / 测试 / 导入）、订单与验收状态。
- 预期解释：区分「已批量出货」与「导入中」；导入客户数与收入贡献分别看待。
- 局限：订单 / 验收口径需标注；未验收收入不并入放量判断。

### EX-CAPTABLE — 股权结构与控制权图

- 用途：承载团队 / 机构 / 产业股东分组与控制权关系（汇聚型层级）。
- 字段：股东分组、占比、实控 / 一致行动状态、持股平台。
- 计算逻辑：`ownership_pct = holder / total`（分母口径标注）。
- 关系图：节点类型（分组 / 持股平台 / 标的公司）、边方向（自上而下汇聚）、分组与阅读顺序。
- 预期解释：检验控制权稳定性与团队绑定；不以「无实控人」直接判缺陷。
- 局限：多股权类别不可直接相加时披露限制。

### EX-FINROUNDS — 历史融资表

- 用途：承载历轮融资与估值轨迹。
- 字段：轮次、时间、金额、投后估值、机构角色、累计规模。
- 计算：累计融资与估值增速的勾稽说明。
- 预期解释：检验估值增速与里程碑匹配；区分财务 / 产业股东。
- 局限：投后估值凭证缺失时标注。

### EX-TEAM — 团队履历表

- 用途：承载核心高管履历与岗位映射。
- 字段：岗位、履历要点、历史量产成果、绑定状态。
- 预期解释：检验「经验 ↔ 当前产品难点」的可迁移性与绑定。
- 局限：背调缺失时不推断能力。

### EX-ORG — 人员与组织架构图

- 用途：承载人员规模、结构与组织架构。
- 字段：员工总数、研发占比、学历结构、办公分布、组织节点。
- 预期解释：检验研发占比与产品阶段匹配。
- 局限：人力统计口径须标注。

### EX-IP — 知识产权表

- 用途：承载专利 / 软著数量、类别、权属与壁垒要点。
- 字段：专利申请 / 授权数、软著数、代表类别、壁垒维度（周期 / 资金 / 架构 / 验证 / 产能）。
- 预期解释：以质量与权属检验壁垒主张，不只计数。
- 局限：权属 / 对应关系不清时标注。

### EX-VALUECHAIN — 产业链 / 价值链图（投资逻辑一）

- 用途：承载产业上中下游结构与技术路线对比。
- 字段：上游 / 中游 / 下游节点、各节点代表角色类型、指令集 / 工艺 / 性能 / 功耗 / 成本比较维度。
- 关系图：节点类型与边方向（流程 / 层级）。
- 预期解释：以产业链位置与路线对比检验技术路线前景。
- 局限：跨生态对比口径不一（性能 / 功耗）时须对齐量纲。

### EX-MARKET — 市场规模与需求图（投资逻辑二）

- 用途：承载出货量、市场规模与下游应用结构。
- 字段：出货量、市场规模、增速、应用结构占比。
- 计算：区间增长率口径（CAGR vs 同比）需标明。
- 预期解释：检验需求扩张是范式驱动还是周期波动。
- 局限：口径 / 期间 / 来源缺失时不量化。

### EX-SHARE — 市场份额与国产替代图（投资逻辑三）

- 用途：承载份额构成与分下游国产化率。
- 字段：厂商份额、架构类型、分下游国产化率、对标玩家定位。
- 关系：饼图扇区 + 分组对比框，图例 / 标签 / 来源位置明确。
- 预期解释：以可量化口径检验替代空间。
- 局限：国产化率口径（信创 vs 互联网）须区分，不混用。

### EX-PEER — 可比产品对照表（投资逻辑五 / 技术附录）

- 用途：承载可比产品性能 / 工艺 / 功耗对照。
- 字段：企业、产品、架构版本、工艺、DIE 数、核数、频率、功耗、市场定位。
- 计算：可比口径（同工艺 node / 同负载）须标注。
- 预期解释：在可比口径下判断相对位置，不从表格直接推「领先」。
- 局限：参数口径不一致（标称 vs 实测）时标注。

### EX-FIN — 财务趋势表（财务分析 / 附表明细）

- 用途：承载营收 / 净利 / 资产 / 现金 / 费用的历史趋势。
- 字段：各科目与期间口径。
- 计算：资产负债率、流动资产占比等派生指标的公式与口径。
- 预期解释：检验财务质量与量产叙事一致性。
- 局限：基期零收入 / 负利润时不做常规同比。

### EX-SUPPLIER — 供应商表

- 用途：承载代工 / 封测 / IP / EDA 供应类别与集中度。
- 字段：供应类别、供应商角色、采购内容、集中度、合规状态。
- 预期解释：检验断供 / 合规风险。
- 局限：集中度口径须标注。

### EX-FORECAST — 盈利预测情景表（定量）

- 用途：承载乐观 / 中性 / 悲观三情景的收入到净利预测。
- **input_variables**：`revenue_t`、`gross_margin_t`、`rd_expense_t`、`admin_expense_t`、`sga_t`、`other_income_t`（定义而非源值）。
- **units**：金额单位；时间以年（财年截止标注）。
- **formulae**：`gross_profit_t = revenue_t × gross_margin_t`；`net_profit_t = gross_profit_t − Σ费用_t + other_income_t`；情景间差异变量须列出清单。
- **time_periods**：历史基期（负数 / 零收入需标注）与预测年。
- **dependencies**：与 EX-CUSTOMER（收入驱动）、EX-MARKET（需求）一致。
- **evidence_sources**：预测假设表、驱动变量定义（下游新标的重新取得）。
- **interpretation_guidance**：报告驱动净利变化的变量，不输出伪精确单值。
- **missing_data_treatment**：关键驱动缺失时限制为「待补数」，不补造。

### EX-VALUATION — 估值与可比公司表（定量）

- 用途：承载可比对象选取与估值测算。
- **input_variables**：`comparable_metric_ttm_or_avg`、`comparable_multiple`、`liquidity_discount`、`premium_factor`、`target_metric`（定义而非源值）。
- **units**：倍数为 PS / PE 等可比倍数；金额单位。
- **formulae**：`target_value = target_metric × multiple × (1 − liquidity_discount) × premium_factor`（步骤与 EV↔股权价值、净负债桥接须注明）。
- **time_periods**：可比指标所取期间（TTM / 均值 / 预测年）。
- **dependencies**：与 EX-FORECAST（预测收入 / 利润）一致。
- **evidence_sources**：可比公司公开估值（标注时点与来源）。
- **interpretation_guidance**：给出区间与敏感性，不写源案例目标价。
- **missing_data_treatment**：可比对象缺失时并列「可用锚空缺」，不硬凑。

### EX-RETURN — 投资收益 / IRR 敏感性（定量）

- 用途：承载退出倍数 × 情景的回报敏感性。
- **input_variables**：`t0_invest_cf`、`interim_cf_t`、`exit_cf_T`、`exit_multiple`、`holding_years`（定义而非源值）。
- **units**：现金流金额；时间（年 / 复利频率约定）。
- **formulae**：IRR 为使 `Σ_t CF_t/(1+IRR)^t = 0` 的解；MOIC = 总流入 / 总流出（是否含中间分配须定义）。
- **time_periods**：投资日、退出日、中间分配时点；年化约定明示。
- **dependencies**：EX-FORECAST（退出年收入）与 EX-VALUATION（退出倍数）。
- **evidence_sources**：交易模型假设表、退出假设类别。
- **interpretation_guidance**：报告驱动 IRR 的假设并附敏感性，点估计须附矩阵。
- **missing_data_treatment**：现金流时点不全时禁止报告点估计 IRR。

### EX-RISK — 风险-缓释矩阵

- 用途：承载风险说明与应对的对照。
- 字段：风险类、风险说明、应对措施、缓释证据强度、待验证事项。
- 预期解释：区分已缓释与待验证。
- 局限：缓释无证据时不视为已缓释。

### EX-EXIT — 退出路径

- 用途：承载 IPO / 转让 / 并购退出路径与可比锚。
- 字段：退出路径、时点、可比市值锚（标注来源时点）、可行性条件。
- 预期解释：检验退出时点与市值锚是否可验证，不预设确定性。
- 局限：可比市值锚仅作参照，不写作既定退出价。

### EX-TERMS — 投资方案与条款

- 用途：承载拟投金额、估值、方式与核心保护性条款。
- 字段：投前 / 投后估值、投资金额、方式（增资 / 受让）、回购触发与利率口径、其他保护条款类别。
- 预期解释：条款与估值 / 回报章勾稽一致。
- 局限：条款未披露不臆测。

### EX-COMMITTEE — 立项 / 投决评估意见表（机构程序）

- 用途：承载主管部门 / 专家意见与表决结论。
- 使用条件：institutional → conditional。
- 字段：评审人角色、项目亮点、关注 / 建议、表决意见。
- 预期解释：记录决策程序结论，不写作外部论据。
- 局限：机构内部格式编号不升格为通用 mandatory。

## 六、视觉与布局惯例

- **布局分类**：以「上文下图」「图文左右对照」「表格主导」「汇聚型层级图（股权）」为主。
- **标题**：左上角置章节编号 + 结论式标题；标题须可证伪，含「待检验」语气而非既定结论。
- **正文**：加粗小标题（带方形引导符）+ 圆点层级论据。
- **图表**：饼图 / 柱图 / 对照表为主；图上方置红色图题，底部左下角置「数据来源」脚注，注明口径与期间。
- **信息层级**：结论 → 主证据 → 解释与反证 → 方法与来源；密度过高时把明细移入附录 / 备用页。
- **强调**：用统一中性的注释 / 对比标出关键证据，不复制原品牌色值、logo、专有图片或识别性标签。
- **转场**：章首复现目录作分隔；主叙事页与附录互引时以稳定 ID 指向。
- **不可读视觉**：图表数值或关系无法恢复时不补造，标注为待验证并限制结论。

## 七、写作风格与论证

- **规则一**：结论式章节标题可先行，但须附带成立条件与待检验判断；不把未验证主张写成事实，例如「若产品导入符合预期，则放量可望兑现；仍需订单与验收证据检验」。
- **规则二**：议论文推进采用「行业 / 技术驱动 → 标的位置与优势 → 投资含义」，每步配可检验证据，不跳步。
- **规则三**：定量表述须标注口径、期间与来源；引用第三方数据显式写出数据来源类别。
- **规则四**：最高级 / 排他表述（“领先”“唯一”）转为需检验命题，并列出检验证据类别。
- **全新示例**：「若目标公司所采用技术路线在目标市场具备性能与成本的可比优势，其替代空间判断或可得到支持；应结合第三方份额与出货数据、下游标杆客户导入进展及可比产品对照加以检验，并说明现有证据尚不能覆盖的替代速度不确定。」
- **反模式**：只罗列指标不说明证据与判断的关系；把宏观行业增速当标的可得市场；用主观形容词（“较高确定性”）替代可验证证据。

## 八、跨章节 / 跨页一致性规则

1. 投资论点（SEC-TH）、市场 / 竞争（EX-MARKET / EX-SHARE）、财务预测（EX-FORECAST）、估值与回报（EX-VALUATION / EX-RETURN）中的同一指标须同一定义、期间与币种。
2. 逐页 `recommended_exhibit` 引用的 EX-ID 必须在本目录定义；章节规范 `exhibits` 与逐页引用不得断链。
3. 团队论据（S9 与 S15）、产品性能（S5 与 S16）、供应链（S19 与 S23）出现重复时须指向同一证据口径并按主 / 次分工，避免双计或冲突。
4. 估值、金额、退出时点在正文（S24）与请示页（B3 / B4）之间一致；冲突时按「下游重新取证」处理，不合成假值。
5. `baseline_slide_ids` 集合与「Total baseline」数值一致；Add / Remove / Merge 以具体页 ID 表达并可逐项核算。

## 九、最终检查清单

1. **案例独立**：全文无公司 / 人名 / 客户 / 供应商 / 财务或估值实际数值 / 融资金额与条款 / 专有标签；结论均转为待检验命题。
2. **结构完整**：五个核心章节（OV / TH / FIN / RISK / TERM）及前置、附录均有去向；无未解释遗漏。
3. **证据完整**：无捏造事实、数值或来源；inferred / recommended 不冒充 observed；判断不预设新标的结论。
4. **输出完整**：单一 `ic_deck_template.md`，无外部必需附件；标题、围栏、列表、表格、占位符有效。
5. **输出清洁**：无观察页数、源页映射、审计标记或内部台账字样；仅保留泛化结构与推荐分配。
6. **逐页规范**：每页强字段（recommended_position / parent_section / primary_message / analytical_purpose / required_content / supporting_arguments / evidence_requirements / recommended_exhibit / layout_guidance / information_hierarchy / transition_logic / conditionality）完整或合法 `N/A`（附理由）。
7. **页数核算**：`enabled_core = |B| + |Add_core| − |Remove_core| − Merge_net_core` 可逐项核对，`|baseline_slide_ids|` = Total baseline。
8. **交付前校验**：对产出运行结构化校验并取得 PASS（CRITICAL=0）。