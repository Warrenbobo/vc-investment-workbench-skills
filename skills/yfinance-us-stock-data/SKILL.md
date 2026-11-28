---
name: yfinance-us-stock-data
description: Use when 获取美股（NYSE/NASDAQ）结构化数据——行情、历史、三大报表、估值倍数（PE/PB/PS/EV/EBITDA）、分析师目标价与增长预期。仅美股；A股走 fetch-a-share-abstract-data。
---

# YFinance 美股数据获取层

## 概述

基于 [yfinance](https://github.com/ranaroussi/yfinance) 开源库，提供美股（NYSE、NASDAQ）的金融数据获取能力。数据源来自 Yahoo Finance 公开 API。

## 前置依赖

- Python 库：`yfinance >= 1.7.0`, `pandas >= 1.0`
- 安装命令：`uv pip install --python "<venv-python>" yfinance`

## 接口分类索引

### 行情数据

| 接口 | 功能 | 关键返回字段 |
|---|---|---|
| `get_us_stock_info(symbol)` | 个股基本信息与估值快照 | 市值、PE(TTM)、PE(Forward)、PB、PS、行业、板块、营收、净利润 |
| `get_us_stock_hist(symbol, period, interval, start, end)` | 历史行情 | OHLCV + 股息 + 拆股，自动复权 |

### 财务数据

| 接口 | 功能 | 关键返回字段 |
|---|---|---|
| `get_us_income_statement(symbol, quarterly)` | 利润表 | 营收、毛利、营业利润、净利润、EPS、EBIT、研发费用 |
| `get_us_balance_sheet(symbol, quarterly)` | 资产负债表 | 总资产、总负债、股东权益、现金、流动资产、商誉 |
| `get_us_cash_flow(symbol, quarterly)` | 现金流量表 | 经营/投资/筹资现金流、自由现金流、资本支出 |

### 估值与分析

| 接口 | 功能 | 关键返回字段 |
|---|---|---|
| `get_us_valuation(symbol)` | 估值指标（从 info 提取） | PE(TTM)、PE(Forward)、PB、PS、EV/EBITDA、市值、企业价值 |
| `get_us_analyst_targets(symbol)` | 分析师目标价 | 目标价高/低/均值、当前价、分析师数量 |
| `get_us_growth_estimates(symbol)` | 增长预期 | 营收增速、盈利增速（季度/年度） |
| `get_us_earnings_estimates(symbol)` | 盈利预期 | EPS 预期、营收预期、同比增速 |

## 使用规范

- 历史数据默认返回调整后价格（自动复权），无需手动指定复权参数
- 财务数据默认返回年度数据，设置 `quarterly=True` 获取季度数据
- `get_us_stock_info()` 返回的 `info` 字典包含 100+ 字段，`get_us_valuation()` 从中筛选出估值相关字段
- 所有接口调用使用 `execute_code` 执行，返回 pandas DataFrame 或 dict
- 详细接口签名、参数说明、返回值字段、代码示例见 `references/yfinance-api-mapping.md`