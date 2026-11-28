"""A股估值数据：每日估值指标、四分位估值分位统计（多时间窗口）。"""
import pandas as pd


# 每年交易日近似值（A股约 242-250 个交易日，取 252 为保守上限口径）
_TRADING_DAYS_PER_YEAR = 252
# 默认统计窗口：近 1 年 / 近 3 年 / 近 5 年
_DEFAULT_YEARS: tuple[int, ...] = (1, 3, 5)


def _get_raw_valuation(symbol: str) -> pd.DataFrame:
    """获取个股每日估值原始数据（内部调用）。

    参数:
        symbol: A 股 6 位代码（如 "002044"）。

    返回:
        DataFrame（按数据日期升序），列含 数据日期、当日收盘价、当日涨跌幅、
        总市值、流通市值、总股本、流通股本、PE(TTM)、PE(静)、市净率、
        PEG值、市现率、市销率。
    """
    import akshare as ak
    df = ak.stock_value_em(symbol=symbol)
    # 统一列名：去除前缀空格
    df.columns = df.columns.str.strip()
    # 确保按日期升序（最新在最后）
    df = df.sort_values("数据日期").reset_index(drop=True)
    return df


def get_a_stock_daily_valuation(
    symbol: str,
    days: int | None = 252,
) -> pd.DataFrame:
    """获取个股每日估值指标。

    参数:
        symbol: A 股 6 位代码（如 "002044"）。
        days: 返回最近 N 个交易日的数据。None 返回全量历史。
              默认 252（约一年）。

    返回:
        DataFrame，按数据日期倒序排列。关键列：
        - 数据日期：交易日期
        - 当日收盘价：元
        - 当日涨跌幅：%
        - 总市值 / 流通市值：元
        - PE(TTM) / PE(静)：市盈率
        - 市净率：PB
        - PEG值：市盈率相对盈利增长比率
        - 市现率：PCF
        - 市销率：PS
    """
    df = _get_raw_valuation(symbol)
    if days is not None and days > 0:
        df = df.tail(days)
    # 按日期倒序（最新在前）
    df = df.sort_values("数据日期", ascending=False).reset_index(drop=True)
    return df


def _quantile_stats(series: pd.Series, current_value: float) -> dict | None:
    """计算单个指标的四分位统计。

    参数:
        series: 窗口内该指标的每日序列（含 NaN）。
        current_value: 最新一日的指标值。

    返回:
        dict（含 Q1/Q2/Q3/min/max/current/current_percentile）；
        若窗口内无任何有效值返回 None。
    """
    clean = series.dropna()
    if len(clean) == 0:
        return None
    q1 = float(clean.quantile(0.25))
    q2 = float(clean.quantile(0.50))
    q3 = float(clean.quantile(0.75))
    min_val = float(clean.min())
    max_val = float(clean.max())
    if not pd.isna(current_value):
        percentile = float((clean < current_value).sum() / len(clean) * 100)
    else:
        percentile = None
    return {
        "current": None if pd.isna(current_value) else float(current_value),
        "q1": q1,
        "q2": q2,
        "q3": q3,
        "min": min_val,
        "max": max_val,
        "current_percentile": percentile,
    }


def _build_window(years: int, trading_days: int, sub: pd.DataFrame) -> dict:
    """基于给定数据窗口构建单窗口分位统计结果。"""
    latest_row = sub.iloc[-1]
    return {
        "label": f"近{years}年",
        "years": years,
        "trading_days": len(sub),
        "data_date_range": {
            "from": str(sub["数据日期"].iloc[0]),
            "to": str(sub["数据日期"].iloc[-1]),
        },
        "pe_ttm": _quantile_stats(sub["PE(TTM)"], latest_row["PE(TTM)"]),
        "ps": _quantile_stats(sub["市销率"], latest_row["市销率"]),
        "peg": _quantile_stats(sub["PEG值"], latest_row["PEG值"]),
    }


def get_a_stock_valuation_quantile(
    symbol: str,
    years: tuple[int, ...] | list[int] | None = None,
) -> dict:
    """获取 PE(TTM) / PS / PEG 的多窗口四分位估值分位统计。

    对每个时间窗口（默认近 1 年 / 近 3 年 / 近 5 年），基于该窗口内的
    历史数据计算 PE(TTM)、市销率(PS) 和 PEG 的四分位分布（Q1/Q2/Q3）
    及当前值在窗口历史中的分位位置。

    窗口长度按「年数 × 252 个交易日」计。若公司历史记录不足某窗口
    所需长度（例如上市不足 3 年则不足 756 个交易日），该窗口自动跳过，
    并在返回的 notes 中注明。若全部标准窗口均不足（上市不足 1 年），
    则基于全部可得记录输出一个窗口并在 notes 中注明。

    参数:
        symbol: A 股 6 位代码（如 "002044"）。
        years: 统计窗口的年数序列，默认 (1, 3, 5)，
               即近 1 年 / 近 3 年 / 近 5 年。

    返回:
        dict，结构如下：
        {
            "symbol": "002044",
            "total_trading_days": 2104,   # 公司全部历史交易日数
            "windows": [                   # 每个可得窗口一个元素
                {
                    "label": "近1年",
                    "years": 1,
                    "trading_days": 252,   # 实际参与计算的交易日数
                    "data_date_range": {"from": "2025-09-02", "to": "2026-09-02"},
                    "pe_ttm": {
                        "current": 56.85,
                        "q1": 45.0, "q2": 55.0, "q3": 70.0,
                        "min": 30.0, "max": 120.0,
                        "current_percentile": 62.5,  # 当前值高于窗口内 62.5% 的值
                    },
                    "ps": { ... 同上结构 ... },
                    "peg": { ... 同上结构 ... },
                },
                # 近3年、近5年窗口结构相同
            ],
            "notes": [    # 跳过窗口的原因说明（记录不足时才有）
                "历史记录不足3年（共 520 个交易日 < 需 756 个），近3年窗口未提供",
            ],
        }

        某窗口内某指标无任何有效数据时（全 NaN），该指标字段返回 None。
    """
    df = _get_raw_valuation(symbol)
    total = len(df)
    window_years = list(years) if years is not None else list(_DEFAULT_YEARS)

    windows: list[dict] = []
    notes: list[str] = []

    for y in window_years:
        need = y * _TRADING_DAYS_PER_YEAR
        if total < need:
            notes.append(
                f"历史记录不足{y}年（共 {total} 个交易日 < 需 {need} 个），"
                f"近{y}年窗口未提供"
            )
            continue
        windows.append(_build_window(y, need, df.tail(need)))

    # 兜底：所有标准窗口均不足（如上市不足 1 年），用全部可得记录输出一个窗口
    if not windows and total > 0:
        # 移除循环中为 1 年窗口生成的 note（由下方兜底说明统一概括，避免重复）
        notes = [n for n in notes if not n.endswith("近1年窗口未提供")]
        notes.append(
            f"历史记录不足1年（共 {total} 个交易日 < 需 252 个），"
            f"以下统计基于全部可得数据"
        )
        windows.append(_build_window(1, total, df))

    return {
        "symbol": symbol,
        "total_trading_days": total,
        "windows": windows,
        "notes": notes,
    }


def get_target_valuation_percentile(
    symbol: str,
    target_pe: float | None = None,
    target_ps: float | None = None,
    target_peg: float | None = None,
    years: int = 3,
) -> dict:
    """计算外部目标估值倍数在可比公司历史估值序列中的分位。

    用于 R09 估值百分位规则：判断标的公司本轮估值倍数（如 PE=75x）
    在可比公司过去 N 年历史估值序列中处于什么分位，以及是否触发
    「高于可比公司过去 N 年 90% 时间的估值水平」的重大估值风险。

    参数:
        symbol: 可比公司 A 股 6 位代码（如 \"603297\"）。
        target_pe: 标的公司本轮 PE 倍数（可选，至少提供一个）。
        target_ps: 标的公司本轮 PS 倍数（可选）。
        target_peg: 标的公司本轮 PEG 倍数（可选）。
        years: 历史窗口年数，默认 3（对应约 756 个交易日）。

    返回:
        dict，结构如下：
        {
            "symbol": "603297",
            "window": "近3年",
            "years": 3,
            "trading_days": 756,
            "data_date_range": {"from": "2023-09-02", "to": "2026-09-02"},
            "target_pe": {
                "value": 75.0,
                "percentile": 88.2,
                "q1": 45.0, "q2": 55.0, "q3": 70.0,
                "min": 30.0, "max": 120.0,
                "above_90pct": false,  # percentile > 90 时为 true
            },
            "target_ps": { ... },   # 仅传入 target_ps 时存在
            "target_peg": { ... },  # 仅传入 target_peg 时存在
            "notes": [...],
        }

        历史记录不足目标年数时，降级至最大可得窗口并注明；
        某指标全为 NaN 或未传入时，对应字段为 None。
    """
    if target_pe is None and target_ps is None and target_peg is None:
        raise ValueError("至少需要提供一个目标估值倍数：target_pe / target_ps / target_peg")

    df = _get_raw_valuation(symbol)
    total = len(df)
    need = years * _TRADING_DAYS_PER_YEAR
    notes: list[str] = []

    # 窗口降级：记录不足时使用全部可得数据
    actual_years = years
    if total < need:
        actual_years = max(1, total // _TRADING_DAYS_PER_YEAR) if total >= _TRADING_DAYS_PER_YEAR else 1
        notes.append(
            f"历史记录不足{years}年（共 {total} 个交易日 < 需 {need} 个），"
            f"降级使用全部 {total} 个交易日数据"
        )
        window_df = df
    else:
        window_df = df.tail(need)

    window_days = len(window_df)

    def _metric_stats(series: pd.Series, target: float, metric_name: str) -> dict | None:
        """计算目标值在序列中的分位统计。"""
        clean = series.dropna()
        if len(clean) == 0:
            notes.append(f"{metric_name} 窗口内无有效数据，已跳过")
            return None
        q1 = float(clean.quantile(0.25))
        q2 = float(clean.quantile(0.50))
        q3 = float(clean.quantile(0.75))
        min_val = float(clean.min())
        max_val = float(clean.max())
        # 目标值分位：clean 中有多少比例的值 < target
        percentile = float((clean < target).sum() / len(clean) * 100)
        above_90pct = percentile > 90
        return {
            "value": target,
            "percentile": round(percentile, 1),
            "q1": round(q1, 1),
            "q2": round(q2, 1),
            "q3": round(q3, 1),
            "min": round(min_val, 1),
            "max": round(max_val, 1),
            "above_90pct": above_90pct,
        }

    result: dict = {
        "symbol": symbol,
        "window": f"近{actual_years}年" if total >= _TRADING_DAYS_PER_YEAR else f"全部{total}个交易日",
        "years": actual_years,
        "trading_days": window_days,
        "data_date_range": {
            "from": str(window_df["数据日期"].iloc[0]),
            "to": str(window_df["数据日期"].iloc[-1]),
        },
    }

    # 按传入的目标指标分别计算
    metric_map = [
        ("target_pe", "PE(TTM)", target_pe),
        ("target_ps", "市销率", target_ps),
        ("target_peg", "PEG值", target_peg),
    ]
    for result_key, col_name, target_val in metric_map:
        if target_val is not None:
            if col_name not in window_df.columns:
                notes.append(f"可比公司数据不含 {col_name} 列，{result_key} 已跳过")
                result[result_key] = None
            else:
                result[result_key] = _metric_stats(window_df[col_name], target_val, col_name)
        else:
            result[result_key] = None

    result["notes"] = notes
    return result


def get_valuation_at_percentile(
    symbol: str,
    pe_percentile: float | None = None,
    ps_percentile: float | None = None,
    peg_percentile: float | None = None,
    years: int = 3,
) -> dict:
    """按目标分位数反查历史估值倍数（分位 → 倍数）。

    与 get_target_valuation_percentile（倍数 → 分位）对称：给定 0–100 的
    目标分位，返回该分位在可比公司近 N 年历史估值序列中对应的倍数。

    参数:
        symbol: 可比公司 A 股 6 位代码（如 \"603297\"）。
        pe_percentile: 目标 PE(TTM) 分位，0–100（可选，至少提供一个）。
        ps_percentile: 目标市销率(PS) 分位，0–100（可选）。
        peg_percentile: 目标 PEG 分位，0–100（可选）。
        years: 历史窗口年数，默认 3（对应约 756 个交易日）。

    返回:
        dict，结构如下：
        {
            "symbol": "603297",
            "window": "近3年",
            "years": 3,
            "trading_days": 756,
            "data_date_range": {"from": "2023-09-02", "to": "2026-09-02"},
            "pe": {
                "percentile": 90.0,
                "value": 82.3,
                "q1": 45.0, "q2": 55.0, "q3": 70.0,
                "min": 30.0, "max": 120.0,
            },
            "ps": { ... },    # 仅传入 ps_percentile 时有值，否则 None
            "peg": { ... },   # 仅传入 peg_percentile 时有值，否则 None
            "notes": [...],
        }

        历史记录不足目标年数时，降级至最大可得窗口并注明；
        某指标全为 NaN 或未传入时，对应字段为 None。
    """
    if pe_percentile is None and ps_percentile is None and peg_percentile is None:
        raise ValueError(
            "至少需要提供一个目标分位数：pe_percentile / ps_percentile / peg_percentile"
        )

    for name, pct in (
        ("pe_percentile", pe_percentile),
        ("ps_percentile", ps_percentile),
        ("peg_percentile", peg_percentile),
    ):
        if pct is not None and not (0.0 <= float(pct) <= 100.0):
            raise ValueError(f"{name} 须在 0–100 范围内，收到: {pct}")

    df = _get_raw_valuation(symbol)
    total = len(df)
    need = years * _TRADING_DAYS_PER_YEAR
    notes: list[str] = []

    actual_years = years
    if total < need:
        actual_years = (
            max(1, total // _TRADING_DAYS_PER_YEAR)
            if total >= _TRADING_DAYS_PER_YEAR
            else 1
        )
        notes.append(
            f"历史记录不足{years}年（共 {total} 个交易日 < 需 {need} 个），"
            f"降级使用全部 {total} 个交易日数据"
        )
        window_df = df
    else:
        window_df = df.tail(need)

    window_days = len(window_df)

    def _value_at_percentile(
        series: pd.Series,
        percentile: float,
        metric_name: str,
    ) -> dict | None:
        """计算目标分位对应的估值倍数。"""
        clean = series.dropna()
        if len(clean) == 0:
            notes.append(f"{metric_name} 窗口内无有效数据，已跳过")
            return None
        q1 = float(clean.quantile(0.25))
        q2 = float(clean.quantile(0.50))
        q3 = float(clean.quantile(0.75))
        min_val = float(clean.min())
        max_val = float(clean.max())
        value = float(clean.quantile(float(percentile) / 100.0))
        return {
            "percentile": round(float(percentile), 1),
            "value": round(value, 1),
            "q1": round(q1, 1),
            "q2": round(q2, 1),
            "q3": round(q3, 1),
            "min": round(min_val, 1),
            "max": round(max_val, 1),
        }

    result: dict = {
        "symbol": symbol,
        "window": (
            f"近{actual_years}年"
            if total >= _TRADING_DAYS_PER_YEAR
            else f"全部{total}个交易日"
        ),
        "years": actual_years,
        "trading_days": window_days,
        "data_date_range": {
            "from": str(window_df["数据日期"].iloc[0]),
            "to": str(window_df["数据日期"].iloc[-1]),
        },
    }

    metric_map = [
        ("pe", "PE(TTM)", pe_percentile),
        ("ps", "市销率", ps_percentile),
        ("peg", "PEG值", peg_percentile),
    ]
    for result_key, col_name, pct in metric_map:
        if pct is not None:
            if col_name not in window_df.columns:
                notes.append(f"可比公司数据不含 {col_name} 列，{result_key} 已跳过")
                result[result_key] = None
            else:
                result[result_key] = _value_at_percentile(
                    window_df[col_name], pct, col_name
                )
        else:
            result[result_key] = None

    result["notes"] = notes
    return result
