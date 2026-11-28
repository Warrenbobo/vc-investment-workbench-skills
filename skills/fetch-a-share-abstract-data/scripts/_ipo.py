"""A股 IPO 发行数据：发行价、发行股本、发行市盈率、上市市值（IPO 定价锚）。"""


def get_a_stock_ipo_info(symbol: str) -> dict:
    """获取 A 股个股的 IPO 发行数据（发行价 / 发行股本 / 发行市盈率 / 上市市值）。

    数据源：新浪财经「发行与分配-新股发行」（akshare ``stock_ipo_info``）。
    用途：未上市标的估值择锚时，作为「IPO 定价锚」的一手数据——
    上市市值 = 发行价 × 首发后总股本；上市 PS 需另配上市前一年营收
    （可用 ``get_a_stock_financial_abstract`` 或招股书，见 SKILL.md 说明）。

    参数:
        symbol: A 股 6 位代码（如 "002845"）。

    返回:
        dict，关键字段：
        - symbol: 股票代码
        - exchange / lead_underwriter: 上市地 / 主承销商
        - issue_price: 发行价（元）
        - issue_pe: 发行市盈率（按发行后总股本）
        - pre_ipo_shares / post_ipo_shares / issue_shares: 首发前/后总股本、实际发行量（股）
        - proceeds_actual: 实际募集资金合计（元）
        - listing_date: 上市日期（YYYY-MM-DD）
        - listing_market_cap: 上市市值 = 发行价 × 首发后总股本（元）
        - source: 数据源说明
    """
    import akshare as ak

    df = ak.stock_ipo_info(stock=symbol)
    if df is None or df.empty:
        return {"symbol": symbol, "error": "no_data", "source": "新浪财经·新股发行"}

    # item-value 两列 → dict
    kv = dict(zip(df["item"].astype(str), df["value"]))

    def _num(key: str) -> float | None:
        v = kv.get(key)
        if v is None:
            return None
        try:
            return float(str(v).replace(",", ""))
        except (TypeError, ValueError):
            return None

    issue_price = _num("发行价(元)")
    post_shares_wan = _num("首发后总股本（万股）")
    pre_shares_wan = _num("首发前总股本（万股）")
    issue_shares_wan = _num("实际发行量（万股）")
    proceeds_wan = _num("实际募集资金合计（万元）")

    post_shares = post_shares_wan * 1e4 if post_shares_wan is not None else None
    pre_shares = pre_shares_wan * 1e4 if pre_shares_wan is not None else None
    issue_shares = issue_shares_wan * 1e4 if issue_shares_wan is not None else None
    proceeds = proceeds_wan * 1e4 if proceeds_wan is not None else None

    listing_mcap = (
        issue_price * post_shares
        if issue_price is not None and post_shares is not None
        else None
    )

    return {
        "symbol": symbol,
        "exchange": kv.get("上市地"),
        "lead_underwriter": kv.get("主承销商"),
        "issue_price": issue_price,
        "issue_pe": _num("发行市盈率（按发行后总股本）"),
        "pre_ipo_shares": pre_shares,
        "post_ipo_shares": post_shares,
        "issue_shares": issue_shares,
        "proceeds_actual": proceeds,
        "listing_date": str(kv.get("上市日期")),
        "listing_market_cap": listing_mcap,
        "source": "新浪财经·新股发行（akshare stock_ipo_info）",
    }
