# A股关键数据 API 映射参考

调用前将本 skill 根目录加入 `sys.path`（见 SKILL.md How to Run），再 `from scripts.client import ...`。

## LP 分析任务 → 接口映射

| 分析任务 | 推荐接口 | 说明 |
|---|---|---|
| 获取A股可比公司估值倍数 | `get_a_stock_daily_valuation(symbol, days=1)` | PE(TTM)/PE(静)/PB/PS/PEG/PCF |
| 获取A股历史估值趋势 | `get_a_stock_daily_valuation(symbol, days=252)` | 近一年每日估值指标 |
| 判断当前估值在历史中的位置 | `get_a_stock_valuation_quantile(symbol)` | 默认近 1/3/5 年；每窗口含 PE(TTM)/PS/PEG；参数是 `years` 不是 `days` |
| 目标倍数 → 历史分位 | `get_target_valuation_percentile(symbol, target_pe=...)` | 可比公司近 N 年；可同时传 target_ps / target_peg |
| 目标分位 → 历史倍数 | `get_valuation_at_percentile(symbol, pe_percentile=90)` | 分位入参 0–100；可同时传 ps_percentile / peg_percentile |
| 获取A股核心财务指标 | `get_a_stock_financial_abstract(symbol, indicators="常用")` | 31 项核心指标，最近 4 期 |
| 获取A股深度财务分析 | `get_a_stock_financial_abstract(symbol, indicators="全部")` | 70 项全部指标 |
| 获取特定财务指标 | `get_a_stock_financial_abstract(symbol, indicators=["毛利率","净资产收益率(ROE)"])` | 指标名须与返回列「指标」逐字一致 |
| 查询可用指标名 | `get_a_stock_financial_indicator_names()` | 按分类返回指标名清单 |

---

## 接口详细签名

### 1. get_a_stock_daily_valuation() — 个股每日估值指标

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | A 股 6 位代码（如 "002044"） |
| days | int \| None | 否 | 返回最近 N 个交易日。默认 252。None=全量 |

**返回**：DataFrame，按日期倒序。关键列：

| 列名 | 说明 | 单位 |
|---|---|---|
| 数据日期 | 交易日期 | — |
| 当日收盘价 | 当日收盘价 | 元 |
| 当日涨跌幅 | 当日涨跌幅 | % |
| 总市值 | 总市值 | 元 |
| 流通市值 | 流通市值 | 元 |
| 总股本 | 总股本 | 股 |
| 流通股本 | 流通股本 | 股 |
| PE(TTM) | 滚动市盈率 | — |
| PE(静) | 静态市盈率 | — |
| 市净率 | PB | — |
| PEG值 | 市盈率相对盈利增长比率 | — |
| 市现率 | PCF | — |
| 市销率 | PS | — |

**示例**：

```python
from scripts.client import get_a_stock_daily_valuation

# 获取最近 60 个交易日的估值数据
df = get_a_stock_daily_valuation("002044", days=60)
print(df[["数据日期", "PE(TTM)", "市净率", "PEG值"]].head())
```

**注意事项**：
- 数据源于东方财富，前一交易日收盘后更新
- 返回的估值数据为非实时数据，T 日数据在 T 日收盘后可用
- 总市值单位为元，非亿元

---

### 2. get_a_stock_valuation_quantile() — 多窗口四分位估值分位统计

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | A 股 6 位代码（如 "002044"） |
| years | tuple[int] \| list[int] \| None | 否 | 统计窗口年数序列。默认 (1, 3, 5)，即近 1 年 / 近 3 年 / 近 5 年 |

**窗口规则**：
- 窗口长度按「年数 × 252 个交易日」计：近 1 年 ≈ 252 日，近 3 年 ≈ 756 日，近 5 年 ≈ 1260 日
- 若公司历史记录不足某窗口所需长度（如上市不足 3 年），该窗口自动跳过，并在 `notes` 中注明「历史记录不足 N 年」
- 若全部标准窗口均不足（上市不足 1 年），基于全部可得记录输出一个窗口并注明

**返回**：dict，结构如下：

```python
{
    "symbol": "002044",
    "total_trading_days": 2104,          # 公司全部历史交易日数
    "windows": [                          # 每个可得窗口一个元素
        {
            "label": "近1年",
            "years": 1,
            "trading_days": 252,          # 实际参与计算的交易日数
            "data_date_range": {"from": "2025-09-03", "to": "2026-09-02"},
            "pe_ttm": {
                "current": 56.85,         # 当前 PE(TTM)
                "q1": 45.0,               # 25% 分位
                "q2": 55.0,               # 50% 分位（中位数）
                "q3": 70.0,               # 75% 分位
                "min": 30.0,              # 窗口内最小值
                "max": 120.0,             # 窗口内最大值
                "current_percentile": 62.5, # 当前PE高于窗口历史 62.5% 的值
            },
            "ps": {
                "current": 12.5,
                "q1": 8.0, "q2": 11.0, "q3": 15.0,
                "min": 5.0, "max": 25.0,
                "current_percentile": 55.0,
            },
            "peg": {
                "current": 56.33,
                "q1": 40.0, "q2": 55.0, "q3": 80.0,
                "min": 20.0, "max": 150.0,
                "current_percentile": 58.3,
            },
        },
        # 近3年、近5年窗口结构相同
    ],
    "notes": [
        # 仅当有窗口被跳过时出现，如：
        "历史记录不足3年（共 520 个交易日 < 需 756 个），近3年窗口未提供",
    ],
}
```

**示例**：

```python
from scripts.client import get_a_stock_valuation_quantile

stats = get_a_stock_valuation_quantile("002044")  # 默认 1/3/5 年

for w in stats["windows"]:
    pe, ps = w["pe_ttm"], w["ps"]
    if pe:
        print(f"{w['label']} PE(TTM) 当前 {pe['current']:.1f}，"
              f"处于窗口历史 {pe['current_percentile']:.0f}% 分位 "
              f"(Q1={pe['q1']:.1f}/Q2={pe['q2']:.1f}/Q3={pe['q3']:.1f})")
    if ps:
        print(f"{w['label']} PS 当前 {ps['current']:.1f}，"
              f"处于窗口历史 {ps['current_percentile']:.0f}% 分位")
print(stats["notes"])  # 查看哪些窗口因记录不足被跳过

# 自定义窗口：只统计近 2 年与近 5 年
stats = get_a_stock_valuation_quantile("002044", years=(2, 5))
```

**注意事项**：
- `current_percentile` 表示当前值高于窗口历史中多大比例的值（0-100）
- 若某窗口某指标全为 NaN（如 PEG 在亏损期不可用），对应字段返回 None
- `notes` 为空列表表示所有请求窗口均完整覆盖

---

### 3. get_target_valuation_percentile() — 目标倍数 → 历史分位

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 可比公司 A 股 6 位代码 |
| target_pe | float \| None | 否* | 标的本轮 PE 倍数 |
| target_ps | float \| None | 否* | 标的本轮 PS 倍数 |
| target_peg | float \| None | 否* | 标的本轮 PEG 倍数 |
| years | int | 否 | 历史窗口年数，默认 3 |

\* 至少一个目标倍数必填。

**示例**：

```python
from scripts.client import get_target_valuation_percentile

pct = get_target_valuation_percentile("603297", target_pe=75.0, years=3)
print(pct["target_pe"]["percentile"], pct["target_pe"]["above_90pct"])
```

---

### 4. get_valuation_at_percentile() — 目标分位 → 历史倍数

与上一接口对称：给定 0–100 分位，返回该分位对应的估值倍数。

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | 可比公司 A 股 6 位代码 |
| pe_percentile | float \| None | 否* | 目标 PE(TTM) 分位，0–100 |
| ps_percentile | float \| None | 否* | 目标 PS 分位，0–100 |
| peg_percentile | float \| None | 否* | 目标 PEG 分位，0–100 |
| years | int | 否 | 历史窗口年数，默认 3 |

\* 至少一个分位参数必填；越界抛 `ValueError`。

**返回**（节选）：

```python
{
    "symbol": "603297",
    "window": "近3年",
    "years": 3,
    "trading_days": 756,
    "pe": {"percentile": 90.0, "value": 82.3, "q1": ..., "q2": ..., "q3": ..., "min": ..., "max": ...},
    "ps": {"percentile": 50.0, "value": 11.2, ...},  # 未传入则为 None
    "peg": None,
    "notes": [],
}
```

**示例**：

```python
from scripts.client import get_valuation_at_percentile

anchor = get_valuation_at_percentile("603297", pe_percentile=90, ps_percentile=50, years=3)
print(anchor["pe"]["value"], anchor["ps"]["value"])
```

**注意事项**：
- 分位算法为 `Series.quantile(p/100)`，与窗口内 Q1/Q2/Q3 口径一致；`pe_percentile=50` 应接近 quantile 窗口的 `pe_ttm["q2"]`
- 历史不足时降级规则与 `get_target_valuation_percentile` 相同

---

### 5. get_a_stock_financial_abstract() — 关键财务指标

**参数**：

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| symbol | str | 是 | A 股 6 位代码（如 "002044"） |
| indicators | str \| list[str] \| None | 否 | "常用"（默认，约 30 项）/ "全部"（70 项）/ 自定义列表 |
| periods | int \| None | 否 | 返回最近 N 个报告期。默认 4。None=全部 |

**返回**：DataFrame，行=指标，列=报告期（倒序）。前两列为元数据：

| 列名 | 说明 |
|---|---|
| 选项 | 指标分类（常用指标/每股指标/盈利能力/成长能力/收益质量/财务风险/营运能力） |
| 指标 | 指标中文名称 |

**"常用" 预设指标清单**（按分类）：

| 分类 | 指标 |
|---|---|
| 核心利润 | 归母净利润、营业总收入、营业成本、净利润、扣非净利润 |
| 每股价值 | 基本每股收益、每股净资产、每股现金流、每股未分配利润、每股资本公积金 |
| 盈利能力 | 净资产收益率(ROE)、总资产报酬率(ROA)、毛利率、销售净利率、营业利润率 |
| 成长能力 | 营业总收入增长率、归属母公司净利润增长率 |
| 财务健康 | 资产负债率、流动比率、速动比率、权益乘数、产权比率 |
| 营运效率 | 应收账款周转率、存货周转率、总资产周转率、应收账款周转天数、存货周转天数 |
| 现金流 | 经营现金流量净额、每股经营现金流 |
| 资产质量 | 股东权益合计(净资产)、商誉 |

**示例**：

```python
from scripts.client import get_a_stock_financial_abstract

# 获取最近 4 期常用指标
df = get_a_stock_financial_abstract("002044", indicators="常用", periods=4)

# 获取最近 8 期盈利能力指标
df = get_a_stock_financial_abstract(
    "002044",
    indicators=["净资产收益率(ROE)", "毛利率", "销售净利率"],
    periods=8,
)

# 若需唯一指标行（同指标可能出现在多个分类下）：
df_unique = df.drop_duplicates(subset=["指标"], keep="first")
```

**注意事项**：
- 报告期列为 "YYYYMMDD" 格式字符串（如 "20251231"）
- 数据源于新浪财经，更新可能存在 1-2 天延迟
- 早期报告期可能存在部分指标缺失（NaN）
- **同一指标名可能出现在多个「选项」分类下**（如 毛利率 同时属于常用指标与盈利能力），因此返回的行数可能大于指标数；如需每个指标仅一行，用 `drop_duplicates(subset=["指标"])`

---

### 6. get_a_stock_financial_indicator_names() — 可用指标名查询

**参数**：无

**返回**：dict，key=分类名，value=该分类下的指标名列表。

**示例**：

```python
from scripts.client import get_a_stock_financial_indicator_names

names = get_a_stock_financial_indicator_names()
for category, indicators in names.items():
    print(f"{category}: {len(indicators)} 项")
```

---

## 通用注意事项

1. **数据时效性**：估值数据为前一交易日收盘数据（T-1），非实时行情
2. **网络稳定性**：底层数据源可能因网络环境波动，建议添加重试逻辑
3. **代码格式**：统一使用 6 位数字字符串，无需市场前缀（sh/sz/bj）
4. **数据源不绑定**：接口设计不依赖特定数据源，后续可替换底层实现而不影响调用方
5. **能力边界**：本 skill 不提供分析师目标价和盈利预测