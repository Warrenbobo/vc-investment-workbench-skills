"""美股估值与分析：估值指标、分析师目标价、增长预期、盈利预期。"""
import yfinance as yf
import pandas as pd


_VALUATION_KEYS = [
    "trailingPE",
    "forwardPE",
    "priceToBook",
    "priceToSales",
    "enterpriseToRevenue",
    "enterpriseToEbitda",
    "marketCap",
    "enterpriseValue",
    "beta",
    "fiftyTwoWeekHigh",
    "fiftyTwoWeekLow",
]


def get_us_valuation(symbol: str) -> dict:
    """获取美股估值指标（从 info 字典筛选）。

    参数:
        symbol: 美股代码（如 "AAPL"）。

    返回:
        dict，含 PE(TTM)、PE(Forward)、PB、PS、EV/EBITDA、市值、企业价值等。
    """
    info = yf.Ticker(symbol).info
    return {k: info.get(k) for k in _VALUATION_KEYS}


def get_us_analyst_targets(symbol: str) -> dict:
    """获取美股分析师目标价。

    参数:
        symbol: 美股代码（如 "AAPL"）。

    返回:
        dict，含 current、targetHighPrice、targetLowPrice、
        targetMeanPrice、targetMedianPrice、numberOfAnalystOpinions。
    """
    return yf.Ticker(symbol).analyst_price_targets


def get_us_growth_estimates(symbol: str) -> pd.DataFrame:
    """获取美股增长预期。

    参数:
        symbol: 美股代码（如 "AAPL"）。

    返回:
        DataFrame，含营收和盈利增长预期。
    """
    return yf.Ticker(symbol).growth_estimates


def get_us_earnings_estimates(symbol: str) -> pd.DataFrame:
    """获取美股盈利预期。

    参数:
        symbol: 美股代码（如 "AAPL"）。

    返回:
        DataFrame，含季度/年度 EPS 和营收预期。
    """
    return yf.Ticker(symbol).earnings_estimate