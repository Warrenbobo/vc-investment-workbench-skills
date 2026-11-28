---
name: fetch-a-share-abstract-data
description: Use when 获取 A股（沪深京）估值倍数（PE/PB/PEG/PS/市值，T-1 收盘）与关键财务指标，或判断某估值处于近 1/3/5 年历史分位、反查目标分位对应倍数。不做实时行情/盘口、分析师目标价；港股美股另走 yfinance-us-stock-data。
---

# A股关键数据获取层（fetch-a-share-abstract-data）

提供 A 股（沪深京）个股的两类结构化数据——**每日估值指标**（PE-TTM/PE-静/PB/PEG/PS/市值，T-1 收盘口径）与**关键财务指标**（新浪报告期口径）——并将估值历史压缩为**多窗口四分位分位统计**（近 1/3/5 年），用于从 LP 视角核验可比上市公司的估值水位。

当前数据经 akshare 中转（东方财富/新浪），接口签名不绑定数据源，后续可整体替换底层实现而不改调用方。

## When to Use

- 需要 A 股可比上市公司/标的公司当前估值倍数与市值（估值红线 PE₀ > PE₁×3 核验中的 PE₁）
- 需要判断某公司当前 PE(TTM)/PS/PEG 处于自身历史近 1/3/5 年的什么分位（四分位统计）
- 需要按目标分位反查可比公司历史对应的 PE/PS/PEG 倍数（如 90% 分位对应多少倍）
- 需要 A 股公司关键财务指标（收入/利润/ROE/毛利率/负债率/周转率）用于质地核验
- 需要 A 股可比公司的 IPO 发行数据（发行价/发行股本/发行市盈率/上市市值）作为「IPO 定价锚」——未上市标的估值择锚时优先用可比公司上市首日 PS，而非当前二级 PS
- 需要查询该层可用的财务指标名清单

> **不要用于**：实时行情/分时/盘口/资金流（本层为 T-1 收盘数据，实时数据属未来独立 skill）；分析师目标价、盈利预测（A 股本层明确不做）；港股与美股（分属独立的数据层 skill）。
> 典型高频场景：评估未上市标的时拉取 A 股可比公司的估值与财务。本 skill 是独立数据层，任何需要上述数据的任务都可使用。

## Prerequisites

- Python 库：`akshare >= 1.18.0`（安装：`uv pip install --python "<venv-python>" akshare`）
- 出网可达 `data.eastmoney.com`（估值）与 `vip.stock.finance.sina.com.cn`（财务）

## How to Run

`scripts/` 是模块包，入口为 `scripts/client.py`。`execute_code` 内核不含 skill 的 scripts 路径，**必须先插入 skill 目录**：

```python
# execute_code 中调用；skill_dir 取自身份：skill_view(name=...) 返回的 skill_dir 字段
import sys
sys.path.insert(0, r"C:\Users\Boice\AppData\Local\hermes\profiles\warren-lpilot-alpha\skills\investment\fetch-a-share-abstract-data")
from scripts.client import get_a_stock_daily_valuation, get_a_stock_valuation_quantile

df = get_a_stock_daily_valuation("002044", days=5)      # 最近5个交易日估值
stats = get_a_stock_valuation_quantile("002044")         # 1/3/5年分位统计
```

路径不硬编码的等价做法：先用 `skill_view` 读出 `skill_dir`，再 `sys.path.insert(0, <skill_dir>)` 后 import。若走 `terminal`：`cd <skill_dir>` 后 `python -c "from scripts.client import ..."` 同样可行（当前目录在 sys.path）。

> ⚠️ 本层 scripts 被修改后，`execute_code` 的持久 kernel 可能仍在用旧模块缓存——重测时给 `execute_code` 加 `reset=true`，否则改动不生效。

## 接口索引

| 接口 | 功能 | 默认行为与关键参数 |
|---|---|---|
| `get_a_stock_daily_valuation(symbol, days=252)` | 个股每日估值历史 | 收盘价/涨跌幅/总市值/流通市值/PE(TTM)/PE(静)/市净率/PEG值/市现率/市销率；`days=None` 返回全量；输出按日期倒序 |
| `get_a_stock_ipo_info(symbol)` | IPO 发行数据（IPO 定价锚） | 发行价/发行市盈率/首发前后总股本/实际发行量/募集资金/上市日期/上市市值；数据源新浪财经新股发行 |
| `get_a_stock_valuation_quantile(symbol, years=(1,3,5))` | 多窗口四分位分位统计 | 每窗口输出 PE(TTM)/**PS**/PEG 的 Q1/Q2/Q3/min/max/当前值/当前分位；**记录不足的窗口自动跳过**，原因写入 `notes` |
| `get_target_valuation_percentile(symbol, target_pe=..., target_ps=..., target_peg=..., years=3)` | 外部目标估值分位（倍数→分位） | 判断标的估值倍数（如 PE=75x）在可比公司过去 N 年历史中的分位，输出分位值、四分位边界、是否 >90% |
| `get_valuation_at_percentile(symbol, pe_percentile=..., ps_percentile=..., peg_percentile=..., years=3)` | 外部目标分位反查（分位→倍数） | 给定 0–100 分位，返回可比公司近 N 年历史中该分位对应的 PE/PS/PEG；与上一接口对称 |
| `get_a_stock_financial_abstract(symbol, indicators="常用", periods=4)` | 关键财务指标 | `"常用"`=31 项核心指标（默认）；`"全部"`=70 项；或传指标名列表；`periods=None` 全量报告期 |
| `get_a_stock_financial_indicator_names()` | 财务指标名查询 | 返回 7 分类全部可用指标名（写自定义 `indicators` 前先查这里） |

## Quick Reference

```python
from scripts.client import (
    get_a_stock_daily_valuation,
    get_a_stock_valuation_quantile,
    get_a_stock_ipo_info,
    get_a_stock_financial_abstract,
    get_a_stock_financial_indicator_names,
    get_target_valuation_percentile,
    get_valuation_at_percentile,
)

# 1) 最新估值快照（1 行）
snap = get_a_stock_daily_valuation("002044", days=1)

# 2) 估值分位：当前 PE-TTM / PS 在近1/3/5年各处于什么位置
stats = get_a_stock_valuation_quantile("002044")
for w in stats["windows"]:                       # stats["notes"] 看哪些窗口被跳过
    pe = w["pe_ttm"]
    ps = w["ps"]
    print(w["label"], pe["current"], pe["current_percentile"],
          ps["current"], ps["current_percentile"], pe["q1"], pe["q2"], pe["q3"])

# 3) 标的估值 vs 可比公司历史分位（倍数 → 分位）
pct = get_target_valuation_percentile("603297", target_pe=75.0, years=3)
print(f"PE 75x 处于永新光学近3年历史分位: {pct['target_pe']['percentile']}%")
print(f"是否触发 above_90pct: {pct['target_pe']['above_90pct']}")

# 4) 目标分位反查对应倍数（分位 → 倍数）
anchor = get_valuation_at_percentile("603297", pe_percentile=90, ps_percentile=50, years=3)
print(f"90% 分位 PE: {anchor['pe']['value']}")
print(f"50% 分位 PS: {anchor['ps']['value']}")

# 5) 财务指标：默认最近4期核心指标；也可挑特定指标
fin = get_a_stock_financial_abstract("002044", indicators=["毛利率", "净资产收益率(ROE)", "资产负债率"], periods=8)

# 6) 同名指标跨多个"选项"分类，需要唯一行时去重
fin.drop_duplicates(subset=["指标"], keep="first")

# 7) IPO 发行数据（IPO 定价锚）：上市市值 = 发行价 × 首发后总股本
ipo = get_a_stock_ipo_info("002845")
print(ipo["issue_price"], ipo["issue_pe"], ipo["listing_market_cap"], ipo["listing_date"])
```

## Procedure

1. **确认代码**：6 位数字字符串（例如：`"002044"`），不含 sh/sz 前缀。
2. **估值取数**：快照用 `days=1`；历史序列用 `days=N`；判断历史水位用 quantile（优先默认 1/3/5 年窗口，勿自算）。
3. **分位双向**：已知倍数查水位 → `get_target_valuation_percentile`；已知目标分位查倍数锚 → `get_valuation_at_percentile`（分位参数为 0–100）。
4. **财务取数**：先想好要哪些指标——默认 `"常用"` 已覆盖利润/成长/盈利/偿债/营运主线；缺项查 `get_a_stock_financial_indicator_names()` 后传自定义列表；注意返回行含 `选项` 分类列。
5. **多股票批量**：循环调用；数据源有反爬与限流，逐只串行并容忍偶发失败。

## Pitfalls

- **数据不是实时的**：估值列为 T-1 收盘口径（当日收盘后更新）；财务指标为报告期口径，披露后才有，勿当成实时。
- **单位**：总市值/流通市值单位为**元**（非亿元）；股本单位为股；报告期列为 `YYYYMMDD` 字符串（非 datetime）。
- **亏损期指标失真**：PE(TTM)/PEG 在亏损或微利期可为负值或极端值，quantile 的 min 因此可能为负——解读时先看公司盈亏状态；PS 相对更稳，但仍须结合营收质量解读。
- **分位入参**：`get_valuation_at_percentile` 的 `*_percentile` 须为 **0–100**（不是 0–1）；越界直接 `ValueError`。
- **同名指标多行**：同一指标（如 毛利率）会出现在多个「选项」分类下，直接 `indicators="全部"` 返回行数 > 指标数；需要每指标一行就 `drop_duplicates(subset=["指标"])`。
- **次新股窗口缺失是预期行为**：记录不足 1/3/5 年的窗口不输出（`notes` 注明），不是 bug；不足 1 年时返回全量记录的单窗口。
- **数据源网络抖动**：底层接口在部分网络环境（如 VPN）下 SSL 偶发失败，重试即可；此即不绑定 akshare 的原因——失败属数据源问题而非本层 bug。
- **daily_valuation 覆盖范围有下限**：`get_a_stock_daily_valuation(days=None)` 的全量最早只到约 2018-01-02（数据源东财 `stock_value_em` 约 2160 交易日）。只有 2018 年后上市的公司，「最后一行 = 上市首日」；2018 年前上市的公司无法用此接口回溯上市首日估值——须改用 `get_a_stock_ipo_info` 取 IPO 发行数据。
- **IPO 上市 PS 需另配营收**：`get_a_stock_ipo_info` 只给上市市值（=发行价 × 首发后总股本）；上市 PS = 上市市值 ÷ 上市前一年营收，营收可另查 `get_a_stock_financial_abstract` 或招股书。
- **调用路径**：忘记 `sys.path.insert` 直接 import 会 `ModuleNotFoundError`（见 How to Run）；改过 scripts 后不加 `reset=true` 会跑到旧代码。

## Verification

- 结构锚点：`get_a_stock_valuation_quantile("002044")` 应返回 3 个窗口（1/3/5 年），`trading_days` 分别为 252/756/1260，`notes` 为空；每窗口含 `pe_ttm` / `ps` / `peg`，且 `ps` 含 `current_percentile`。
- 记录不足锚点：`get_a_stock_valuation_quantile("688545")`（上市约 1.6 年）应仅 1 个窗口，`notes` 含「历史记录不足3年」与「不足5年」两条。
- 反向分位锚点：`get_valuation_at_percentile("002044", pe_percentile=50, years=1)["pe"]["value"]` 应接近同窗口 `get_a_stock_valuation_quantile` 的 `pe_ttm["q2"]`（中位数口径一致）。
- 财务锚点：`get_a_stock_financial_abstract("002044")` 返回的列含 `选项`/`指标` + 至少 4 个 `YYYYMMDD` 报告期列。
- 数据新鲜度：`get_a_stock_daily_valuation("002044", days=1)` 的 `数据日期` 应为最近交易日（T-1，节假日顺延）。
- 任一接口抛 `NetworkError/SSLError` 而非上述结果 → 网络问题，重试或检查直连配置，勿改代码。
