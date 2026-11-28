# YFinance API 映射参考

## LP 分析任务 → 接口映射

| 分析任务 | 推荐接口 | 说明 |
|---|---|---|
| 获取美股可比公司估值倍数 | `get_us_valuation(symbol)` | PE(TTM)/PE(Forward)/PB/PS/EV/EBITDA |
| 获取美股个股完整信息 | `get_us_stock_info(symbol)` | 市值、行业、营收、净利润、网站等 100+ 字段 |
| 获取美股历史行情 | `get_us_stock_hist(symbol, ...)` | 日/周/月线，自动复权 |
| 获取美股利润表 | `get_us_income_statement(symbol)` | 年度/季度 |
| 获取美股资产负债表 | `get_us_balance_sheet(symbol)` | 年度/季度 |
| 获取美股现金流量表 | `get_us_cash_flow(symbol)` | 年度/季度 |
| 获取分析师目标价 | `get_us_analyst_targets(symbol)` | 高/低/均值 |
| 获取增长预期 | `get_us_growth_estimates(symbol)` | 营收/盈利增速 |
| 获取盈利预期 | `get_us_earnings_estimates(symbol)` | EPS/营收预期 |

---

## 接口详细签名

### 1. get_us_stock_info() — 个股基本信息与估值快照

```
Ticker(symbol).info
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"、"MSFT"、"GOOGL"） |

**返回**：dict，包含 100+ 字段。关键字段：

| 字段 | 说明 |
|---|---|
| symbol | 股票代码 |
| shortName | 公司简称 |
| longName | 公司全称 |
| sector | 行业板块 |
| industry | 细分行业 |
| marketCap | 总市值 |
| enterpriseValue | 企业价值 |
| trailingPE | PE(TTM) |
| forwardPE | PE(Forward) |
| priceToBook | PB |
| priceToSales | PS（trailing） |
| enterpriseToRevenue | EV/Revenue |
| enterpriseToEbitda | EV/EBITDA |
| totalRevenue | 营业总收入 |
| netIncomeToCommon | 净利润 |
| revenueGrowth | 营收增速 |
| earningsGrowth | 盈利增速 |
| beta | Beta |
| fiftyTwoWeekHigh | 52周最高 |
| fiftyTwoWeekLow | 52周最低 |
| website | 公司网站 |
| fullTimeEmployees | 员工数 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
info = ticker.info
print(info["marketCap"], info["trailingPE"], info["sector"])
```

**注意事项**：
- `info` 字段名和可用性因股票而异，非所有字段都存在
- PE 为负值表示公司亏损
- 市值单位为美元

---

### 2. get_us_stock_hist() — 历史行情

```
Ticker(symbol).history(period, interval, start, end)
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"） |
| period | str | 否 | 预定义周期："1d"/"5d"/"1mo"/"3mo"/"6mo"/"1y"/"2y"/"5y"/"10y"/"ytd"/"max" |
| interval | str | 否 | 数据粒度："1m"/"2m"/"5m"/"15m"/"30m"/"60m"/"90m"/"1h"/"1d"/"5d"/"1wk"/"1mo"/"3mo" |
| start | str | 否 | 起始日期（"YYYY-MM-DD"），与 period 互斥 |
| end | str | 否 | 结束日期（"YYYY-MM-DD"），与 period 互斥 |

**返回**：DataFrame，含 OHLCV + 股息 + 拆股。

**关键字段**：

| 字段 | 说明 |
|---|---|
| Open | 开盘价 |
| High | 最高价 |
| Low | 最低价 |
| Close | 收盘价（调整后） |
| Volume | 成交量 |
| Dividends | 股息 |
| Stock Splits | 拆股比例 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
# 方式一：使用 period
df = ticker.history(period="1y")

# 方式二：使用日期范围
df = ticker.history(start="2024-01-01", end="2024-12-31")
```

**注意事项**：
- yfinance 默认返回调整后收盘价（自动复权），无需手动指定
- `period` 和 `start/end` 互斥，同时指定时 `start/end` 优先
- `start` 和 `end` 同一天时需同时设置 `period="1d"` 或 `interval="1h"` 等

---

### 3. get_us_income_statement() — 利润表

```
Ticker(symbol).income_stmt / .quarterly_income_stmt
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"） |
| quarterly | bool | 否 | False=年度，True=季度。默认 False |

**返回**：DataFrame，行=财务指标，列=报告期。

**关键字段**（行名）：

| 行名 | 说明 |
|---|---|
| Total Revenue | 营业总收入 |
| Cost Of Revenue | 营业成本 |
| Gross Profit | 毛利 |
| Operating Expense | 营业费用 |
| Research And Development | 研发费用 |
| Selling General And Administration | 销售管理费用 |
| Operating Income | 营业利润 |
| Interest Expense | 利息支出 |
| Pretax Income | 税前利润 |
| Tax Provision | 所得税 |
| Net Income | 净利润 |
| Basic EPS | 基本每股收益 |
| Diluted EPS | 稀释每股收益 |
| EBIT | 息税前利润 |
| EBITDA | 息税折旧摊销前利润 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
# 年度利润表
df = ticker.income_stmt
# 季度利润表
df_q = ticker.quarterly_income_stmt
print(df.loc[["Total Revenue", "Net Income", "Basic EPS"]])
```

---

### 4. get_us_balance_sheet() — 资产负债表

```
Ticker(symbol).balance_sheet / .quarterly_balance_sheet
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"） |
| quarterly | bool | 否 | False=年度，True=季度。默认 False |

**返回**：DataFrame，行=财务指标，列=报告期。

**关键字段**（行名）：

| 行名 | 说明 |
|---|---|
| Total Assets | 总资产 |
| Current Assets | 流动资产 |
| Cash And Cash Equivalents | 现金及等价物 |
| Inventory | 存货 |
| Net Receivables | 应收账款 |
| Total Non Current Assets | 非流动资产 |
| Net PPE | 固定资产净值 |
| Goodwill And Other Intangible Assets | 商誉与无形资产 |
| Total Liabilities | 总负债 |
| Current Liabilities | 流动负债 |
| Long Term Debt | 长期债务 |
| Total Equity | 股东权益 |
| Retained Earnings | 留存收益 |
| Common Stock Equity | 普通股权益 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
df = ticker.balance_sheet
print(df.loc[["Total Assets", "Total Liabilities", "Total Equity"]])
```

---

### 5. get_us_cash_flow() — 现金流量表

```
Ticker(symbol).cashflow / .quarterly_cashflow
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"） |
| quarterly | bool | 否 | False=年度，True=季度。默认 False |

**返回**：DataFrame，行=财务指标，列=报告期。

**关键字段**（行名）：

| 行名 | 说明 |
|---|---|
| Operating Cash Flow | 经营活动现金流 |
| Capital Expenditure | 资本支出 |
| Free Cash Flow | 自由现金流 (= Operating CF - CapEx) |
| Investing Cash Flow | 投资活动现金流 |
| Financing Cash Flow | 筹资活动现金流 |
| Changes In Cash | 现金净变动 |
| Beginning Cash Position | 期初现金 |
| End Cash Position | 期末现金 |
| Repurchase Of Capital Stock | 股票回购 |
| Issuance Of Debt | 发行债务 |
| Repayment Of Debt | 偿还债务 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
df = ticker.cashflow
print(df.loc[["Operating Cash Flow", "Free Cash Flow", "Capital Expenditure"]])
```

---

### 6. get_us_valuation() — 估值指标

```
Ticker(symbol).info（筛选估值字段）
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"） |

**返回**：dict，仅包含估值相关字段。

| 字段 | 说明 |
|---|---|
| trailingPE | PE(TTM) |
| forwardPE | PE(Forward) |
| priceToBook | PB |
| priceToSales | PS（trailing） |
| enterpriseToRevenue | EV/Revenue |
| enterpriseToEbitda | EV/EBITDA |
| marketCap | 总市值 |
| enterpriseValue | 企业价值 |
| beta | Beta |
| fiftyTwoWeekHigh | 52周最高 |
| fiftyTwoWeekLow | 52周最低 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
info = ticker.info
valuation = {
    "PE(TTM)": info.get("trailingPE"),
    "PE(Forward)": info.get("forwardPE"),
    "PB": info.get("priceToBook"),
    "PS": info.get("priceToSales"),
    "EV/EBITDA": info.get("enterpriseToEbitda"),
    "Market Cap": info.get("marketCap"),
    "Enterprise Value": info.get("enterpriseValue"),
}
```

**注意事项**：
- `info` 字典字段可能缺失，需用 `.get()` 安全访问
- 估值数据为实时快照，不含历史趋势

---

### 7. get_us_analyst_targets() — 分析师目标价

```
Ticker(symbol).analyst_price_targets
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"） |

**返回**：dict。

| 字段 | 说明 |
|---|---|
| current | 当前价 |
| targetHighPrice | 最高目标价 |
| targetLowPrice | 最低目标价 |
| targetMeanPrice | 平均目标价 |
| targetMedianPrice | 中位数目标价 |
| numberOfAnalystOpinions | 分析师数量 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
targets = ticker.analyst_price_targets
print(targets)
```

---

### 8. get_us_growth_estimates() — 增长预期

```
Ticker(symbol).growth_estimates
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"） |

**返回**：DataFrame，含营收和盈利的增长预期。

**关键字段**（以实际返回为准）：

| 常见字段 | 说明 |
|---|---|
| stockTrend | 股票趋势 |
| indexTrend | 指数趋势 |
| longGrowth | 长期增长率 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
growth = ticker.growth_estimates
print(growth)
```

---

### 9. get_us_earnings_estimates() — 盈利预期

```
Ticker(symbol).earnings_estimate
```

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 美股代码（如 "AAPL"） |

**返回**：DataFrame，含季度/年度 EPS 和营收预期。

**关键字段**（以实际返回为准）：

| 常见字段 | 说明 |
|---|---|
| numberOfAnalysts | 分析师覆盖数 |
| avgEPS | 平均 EPS 预期 |
| lowEPS | 最低 EPS 预期 |
| highEPS | 最高 EPS 预期 |
| yearAgoEPS | 去年同期 EPS |
| revenueAvg | 平均营收预期 |
| revenueGrowth | 营收增速预期 |

**示例**：

```python
import yfinance as yf

ticker = yf.Ticker("AAPL")
earnings = ticker.earnings_estimate
print(earnings)
```

---

## 通用注意事项

1. **数据缓存**：yfinance 默认使用内存缓存，同一 Ticker 实例复用数据
2. **请求频率**：Yahoo Finance API 有限流，避免短时间内大量请求
3. **返回格式**：`info` 返回 dict，`history()` 和财务报表返回 pandas DataFrame
4. **自动复权**：`history()` 返回的 Close 已自动调整股息和拆股
5. **字段可用性**：`info` 字典字段因股票而异，非所有字段都存在，需用 `.get()` 安全访问
6. **市值单位**：所有金额单位为美元
7. **接口稳定性**：yfinance 依赖 Yahoo Finance 公开 API，接口可能因上游变更而调整