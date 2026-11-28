# 合成表格到可复用 schema

以下均为合成内容，不含真实投资案例事实。实际提取时按原表调整字段，不无依据添加列。

## 输入 A（股权沿革，完全合成）

一张股权沿革表包含字段角色：日期 `[事件日期]`，事项 `[股权变动类型]`，参与方 `[合成参与方角色]`，比例 `[变动比例]`，对价 `[交易对价]`。

## 输出：EX-OWNERSHIP 股权事件 schema

- 用途：检查所有权、稀释、治理或定价变化。
- 使用条件：来源存在所有权沿革且对投资判断相关；**conditional**；`applicability_class` = source-observed。
- 字段：事件日期、事件类型、参与方角色、股数或权益比例、价格或估值、对价、变动后所有权、证据来源类别、分析含义。
- **input_variables**：`shares_before`、`shares_issued_or_transferred`、`shares_after_total`、`ownership_pct_after`（定义而非源值）。
- **units**：股数为计数；所有权为百分比；对价为币种单位；时点为事件日。
- **formulae**：`ownership_pct_after = holder_shares_after / shares_after_total`；分母为变动后总股数；区分**发行**（增大分母）与**转让**（分母不变）。
- **time_periods**：各事件时点；不假设等间距。
- **dependencies**：与 EX-CAPTABLE（若存在）、治理章节一致。
- **evidence_sources**：资本变动文件、登记材料、协议及股东记录（新标的重新取得）。
- **interpretation_guidance**：提示检验控制权、稀释及治理变化；不复制原案例交易判断。
- **missing_data_treatment**：分母或证券类别不清时禁止给出精确稀释结论，仅列待核实项。
- 局限：历史口径不完整或不同股权类别不可直接相加时，应说明限制。

## 输入 B（回报测算结构，完全合成）

来源含投资现金流与退出假设的回报页（无真实数值写入模板）。

## 输出：EX-IRR 回报 schema（定量完整示例）

- 用途：在给定投资与退出假设类别下，检验回报敏感性，而非输出既定 IRR。
- 使用条件：来源含回报/IRR 分析；**conditional**；`applicability_class` = industry-specific 或 source-observed（视材料）。
- **input_variables**：`t0_invest_cf`、`interim_cf_t`、`exit_cf_T`、`holding_years`、`day_count_convention`。
- **units**：现金流为币种；时间为年（或约定计息频率）。
- **formulae**：IRR 为使 `NPV = Σ_t CF_t / (1+IRR)^{t} = 0` 的解；MOIC = 总流入 / 总流出（定义须与是否含中间分配一致）。
- **time_periods**：投资日、中间分配时点、退出日；禁止默认均匀分布 unless 源要求如此建模。
- **dependencies**：与预测章节收入/利润假设、估值退出倍数定义一致。
- **evidence_sources**：交易模型假设表、董事会材料中的情景定义（新标的）。
- **interpretation_guidance**：报告驱动 IRR 变化的假设；点估计必须附敏感性。
- **missing_data_treatment**：时点或现金流类别缺失时**禁止**报告点估计 IRR，改为列出缺口。

## 输入 C（Cap Table 摘要，完全合成）

## 输出：EX-CAPTABLE

- 用途：在完全稀释口径下检验所有权与激励池影响。
- **input_variables**：各类 `security_class`、`shares_or_options`、`conversion_or_exercise_assumption_class`。
- **units**：股数；百分比。
- **formulae**：`fully_diluted_total = Σ converted_shares`（按明示转换假设）；`ownership_pct = class_shares / fully_diluted_total`。
- **time_periods**：当前轮次前后对比时点。
- **dependencies**：EX-OWNERSHIP。
- **evidence_sources**：最新 cap table、期权计划。
- **interpretation_guidance**：检验控制权与稀释；不写入源案股东名或比例。
- **missing_data_treatment**：期权或可转条款不明时，并列“基础股本 / 示意完全稀释”两栏并披露限制。
- **conditionality**：conditional。

转换保留字段、逻辑与用途，不保留输入参与方、时点、比例、对价或专有措辞。
