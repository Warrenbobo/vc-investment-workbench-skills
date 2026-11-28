"""美股行情数据：个股信息、历史行情。"""
import yfinance as yf
import pandas as pd


def get_us_stock_info(symbol: str) -> dict:
    """获取美股个股基本信息与估值快照。

    参数:
        symbol: 美股代码（如 "AAPL"、"MSFT"）。

    返回:
        dict，关键字段：marketCap、trailingPE、forwardPE、
        priceToBook、sector、industry、totalRevenue。
    """
    return yf.Ticker(symbol).info


def get_us_stock_hist(
    symbol: str,
    period: str = "1y",
    interval: str = "1d",
    start: str | None = None,
    end: str | None = None,
) -> pd.DataFrame:
    """获取美股历史行情。

    参数:
        symbol: 美股代码（如 "AAPL"）。
        period: 预定义周期，"1d"/"5d"/"1mo"/"3mo"/"6mo"/"1y"/"2y"/"5y"/"10y"/"max"。
        interval: 数据粒度，"1d"/"1wk"/"1mo" 等。
        start: 起始日期（"YYYY-MM-DD"），与 period 互斥。
        end: 结束日期（"YYYY-MM-DD"），与 period 互斥。

    返回:
        DataFrame。关键列：Open、High、Low、Close、Volume、
        Dividends、Stock Splits。Close 已自动复权。
    """
    ticker = yf.Ticker(symbol)
    kwargs = {"period": period, "interval": interval}
    if start is not None:
        kwargs["start"] = start
    if end is not None:
        kwargs["end"] = end
    return ticker.history(**kwargs)