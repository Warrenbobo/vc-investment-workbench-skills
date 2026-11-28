# IC Deck writing style, terminology and content presentation rules

These are cross-deck writing and layout rules. Apply them during Pagination Design Document drafting, renderer handoff and final QA. They guide expression; they do not authorize new factual content.

## 1. Claims and caveats

- Keep the principal claim and its caveat / verification status in separate semantic layers. Do not combine “主张” and “待检验” into one ambiguous title.
- Attribute claims to the originating party: company management, customer, supplier, expert, investor/manager or documentary source.
- For further corroboration, prefer: **“建议通过其他相对独立主体提供的……信息进行交叉验证。”**
- Avoid default wording such as “尚缺第三方数据验证”, “尚未完成验证” or “必须补充证明”, because the investment manager may already have performed offline diligence.
- A claim record should capture actor, claim, scope, source, validation status, relatively independent corroborating sources and residual uncertainty.
- An information gap (待验证 / 待补充) is not a risk. Present undisclosed or unverified items in a dedicated “待验证” card, not inside the risk table. Promote a gap to a risk only when the absence itself is investment-significant or when counter-evidence exists.

## 2. Cover subtitle (recommended, not mandatory)

Where supported, use a three-part logic:

`类比画像 / 定位 + 产品或服务 + 可证伪的差异化卖点`

The comparison image and differentiator must be bounded and source-grounded. Do not force an analogy if the memo cannot support it; do not present a management claim as a verified advantage.

### 2.1 封面标语方法论：符号 + 可证伪命题

封面副标题（slogan）的记忆点，来自标的身上一个**独一无二、且有据可依的符号**，而非文学堆砌。核心公式：

`封面 slogan = 技术/业务符号（做成比喻） × 可证伪的经营命题（挂在其上）`

**找符号（两种来源）**

| 符号类型 | 定义 | 适用线索 |
|---|---|---|
| 业务类比符号 | 业务本质映射到熟悉领域（名词型） | 新模式/新服务，业务结构能一一对应到大众熟悉领域 |
| 技术原理符号 | 技术有独特、可感知的物理特征（动词型） | 技术有区别于同行/上一代的物理符号（光/磁/流/波/结构等） |

**定符号功能**

- 业务模式需“翻译”→ 使用名词型符号，回答“我是什么”。
- 技术价值需“升华”→ 使用动词型符号，回答“我改变什么”。

**两条底线**

1. 差异化必须是可证伪、可由数据验证的经营命题（例如渗透率、订单、毛利率）。优先使用源材料已经披露的数据；如果当前材料尚未提供对应数据，应明确主张归属，并提出可供后续验证的指标及交叉验证建议，不得写成已验证事实。
2. 不得把排他性主张（唯一 / 领先）或名头背书（奠基人 / 荣誉头衔）作为 slogan 的核心差异化依据。即使排他性主张在正文中有来源，也不能替代可证伪的经营命题；如需在正文呈现，仍须明确归属、比较范围，并建议通过相对独立主体交叉验证。名头可以作为背景信息，但不是收入质量的替代。

**合成示例（去项目名）**

*示例一 · 业务类比符号（名词型）*

- 项目内容：一家半导体第三方分析检测服务商，提供失效分析（FA）、材料分析（MA）、破坏性物理分析（DPA）、可靠性分析（RA）四大板块，不产芯片、不做设备，以委外（Labless）模式服务 IC 设计、晶圆代工、封测与终端客户；壁垒在设备规模与一线客户覆盖。
- 解析：四大板块可一一映射为“医院分科”（FA≈病理、MA≈化验、DPA≈解剖、RA≈体检），而标的的委外服务模式需要向投委会“翻译”其业态，故用名词型符号“芯片医院”定义“我是什么”。
- slogan：**“芯片医院” + 半导体分析检测服务 + 国产替代 × 委外渗透提升。**

*示例二 · 技术原理符号（动词型）*

- 项目内容：一家高端惯性器件（陀螺仪 / 加速度计 / IMU）公司，核心技术为激光陀螺（环形激光器）——以光的 Sagnac 效应测角速度，区别于上一代机械陀螺（靠旋转质量）；军品已验证批产，正向民用低空 / 机器人 / 无人驾驶低成本放量延伸。
- 解析：标的区别于机械陀螺的本质物理符号是“光”（激光）；因“陀螺”已是可理解的产品名词，无需再翻译，需升华的是“军品 → 民用”的价值跃迁，故用动词型符号“点亮”——既字面呼应激光原理，又转喻“点亮万家灯火”的普惠。
- slogan：**源头团队 + 激光陀螺（产品，嵌入）+ 军品重器点亮智能万家灯火。**

以上示例是构思方法，不是可直接套用的事实或通用行业结论。Agent 必须从当前标的材料中寻找符号；如果无法找到有据可依的独特符号或可证伪经营命题，应采用清晰、克制的普通副标题，不得为了押韵或记忆点创造差异化。

## 3. Chapter dividers and page hierarchy

- Insert a chapter divider where the approved narrative/template requires a clear transition between major chapters.
- A divider includes chapter number, chapter name and a concise description of the chapter's scope.
- Count dividers separately in the page budget unless the template explicitly includes them in its baseline count.
- If one slide contains multiple independent semantic regions, add a clear subheading for each region and separate them through spacing, divider, background or card grouping. Avoid one undifferentiated block.

## 4. Investment proposal vs exit proposal

Do not use “退出方案（IPO 路径）” as a substitute for “投资方案”.

- **投资方案**: whether to invest; proposed amount; round; pre-money/post-money valuation; ownership; proposed fund/entity; transaction method; protective terms/rights.
- **退出方案**: possible exit routes; timing and holding period; comparable exit/valuation anchors; return assumptions and dependencies.

If a template combines them, split into separate slides when necessary and map all source-template fields to one of them.

## 5. Ownership facts vs governance mechanisms

Separate the factual ownership/control layer from analytical governance/incentive mechanisms:

1. Company legal/registration and shareholder facts.
2. Natural-person controller identity, nationality and foreign-residency-right status (if relevant and sourced); keep nationality and overseas residency as separate fields.
3. Direct shareholding（直接持股）, indirect shareholding（间接持股） and aggregate voting/control rights（合计投票权 / 控制权）.
4. Board/management rights, concert-party arrangements and governance mechanisms.
5. Equity incentives and management–investor interest alignment.

Do not infer that a company is “100% domestic-owned” from the nationality or residency status of its actual controller. A natural person has nationality and foreign-residency-right attributes; a company has legal form, registration place, shareholder composition and control structure. Do not create a standalone `capital_source` field. If the shareholding chain is not supplied, mark the relevant fields as not found in reviewed materials.

## 6. Terminology and abbreviations

- At first reader-visible occurrence, write `中文术语（English full name, ABBR）` when the full name is supported by the memo/template or confirmed by the user.
- Do not invent an acronym expansion from general knowledge. If the full name is unavailable, use the Chinese term and mark the expansion as requiring confirmation.
- Maintain a terminology ledger: Chinese term, English full name, abbreviation, first-use slide/page, source and approved rendering. Later occurrences may use the abbreviation consistently.

## 7. Currency, units and numeric consistency

- Use Chinese currency words and consistent units in Chinese decks: e.g. `40 亿美元`, `人民币 4 亿元`; avoid `40 亿$` or mixed currency symbols.
- Keep unit, period, currency, scale, sign, rounding and source consistent across prose, tables, charts and footnotes.
- Do not convert currencies or periods unless source data or an explicitly user-approved conversion basis supports it.

## 8. Professional investment language

- Avoid culturally loaded metaphors such as “官位/爵位” in formal investment-decision material.
- Use precise terms such as 股权、管理权、董事会席位、控制权、激励机制、管理层与投资人利益绑定 / 利益一致性.
- Describe incentives by their actual mechanism and vesting/performance conditions; do not rely on slogan-like phrasing.

## 9. Clear experience-to-challenge mapping

Avoid vague labels such as “当前难点”. State the correspondence explicitly:

`产业经验 / 既往履历 → 公司当前技术攻关点 / 经营挑战 → 对应岗位或能力贡献`

Use a table with named person/role, prior experience, current company challenge, relevance and evidence/caveat when available.

## 10. Reader-facing cross-references

- Do not use internal identifiers such as `SL-018`, `S18` or `来源见 S18` in reader-visible prose.
- Use human-readable section names and final page numbers, e.g. `详见“财务及估值分析”第 21 页`.
- Internal slide IDs remain in HTML attributes and working manifests for validation only.
- Generate final page references after page order is frozen; update all references if page count/order changes.

## 11. Absolute-year and chronology anchoring

- For material financing, operating, product, customer, regulatory, litigation, IPO and transaction events, express time with an absolute year or the most precise supported period.
- Convert relative phrases such as `今年`, `明年`, `去年`, `上半年` or `明年上半年` only when the source document/meeting date provides an unambiguous anchor. Never calculate relative dates from the current date unless the source explicitly defines that reference.
- Distinguish completed (`完成`), ongoing (`正在 / 持续`), planned (`拟 / 计划`), forecast (`预计 / 预测`) and proposed (`建议`) events. Do not erase modality.
- Do not use ambiguous connectors such as `A 轮后拟 IPO` when the source actually describes separately dated events. Prefer `2016 年完成 A 轮融资；2021 年拟 IPO`. Use an arrow only when the source supports a real sequence/transition and the arrow will not imply unsupported causality.
- If the source date anchor or event year is unknown, preserve the original relative phrase with an explicit uncertainty note; do not guess.

## 12. Quantitative fidelity and headline specificity

- A source-disclosed, decision-relevant quantitative condition must not be replaced only by a qualitative adjective such as `明确`, `较高`, `较大`, `快速增长` or `领先`. Surface the actual number in the headline or a directly adjacent information card.
- Prioritize amounts, percentages, share ratios, valuation, net-asset thresholds, issuance ratios, order values, customer concentration, capacity, margins, growth rates and other numbers that materially affect an investment conclusion.
- Preserve unit, currency, denominator, period, scope, accounting/measurement basis and source attribution. For example, do not write `募股与净资产门槛明确` when the source states `募股 10% 股本 / 净资产 4 亿元门槛`.
- The headline need not contain every number on the slide. It must retain the key quantitative condition needed to understand the conclusion; place supporting figures in a directly adjacent card/table/chart.
- Separate reported historical values, management targets, forecasts, regulatory thresholds and agent-derived calculations. Never present a derived value as source-reported. If numbers conflict or are ambiguous, qualify them and preserve the conflict instead of selecting one silently.

## 13. Process labels stay out of reader-visible text

- 论证过程标签（如"（佐证）"、"（演绎）"、"（推导）"）是内部推理记号，不直接写在 slide 正文。
- 演绎推理的落点写结论式表述："结论：……"，而非"演绎：……"。
- 佐证关系通过布局（主从、箭头、卡片）表达，不通过"（佐证）"字样。

## 14. Information completeness over visual brevity

- 降级、简称、省略必须显式标注其定位，避免歧义。
- 例：不得把一项独立业务线简写后塞进含糊的"其他"；应显式写明其类别、性质与表现（如"某解决方案（第四类业务，非核心，亏损项）"）。
- 当一个板块无第三方数据、仅以公司自身数据替代时，显式标注"无第三方规模数据"或"单一公司侧证据"，不得默认为行业数据。

## 15. Conclusion-first judgment

- 判断/评估页结论前置、推导后置——"果"是重点，先给结论，再给支撑。
- 一页含多个判断时，拆分为编号判断（判断一 / 判断二），各自结论前置，不做一整块无区分堆叠。
- 示例句式："技术护城河中等：专利全为实用新型、无发明授权，但封装/制程能力已量产，存在 Know-how 价值。"（结论在前，证据在后）
