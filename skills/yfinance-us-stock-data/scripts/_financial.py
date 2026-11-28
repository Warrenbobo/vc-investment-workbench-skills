"""美股财务数据：利润表、资产负债表、现金流量表。"""
import yfinance as yf
import pandas as pd


def get_us_income_statement(symbol: str, quarterly: bool = False) -> pd.DataFrame:
    """获取美股利润表。

    参数:
        symbol: 美股代码（如 "AAPL"）。
        quarterly: False=年度（默认），True=季度。

    返回:
        DataFrame，行=指标（Total Revenue、Net Income、Basic EPS 等），列=报告期。
    """
    ticker = yf.Ticker(symbol)
    return ticker.quarterly_income_stmt if quarterly else ticker.income_stmt


def get_us_balance_sheet(symbol: str, quarterly: bool = False) -> pd.DataFrame:
    """获取美股资产负债表。

    参数:
        symbol: 美股代码（如 "AAPL"）。
        quarterly: False=年度（默认），True=季度。

    返回:
        DataFrame，行=指标（Total Assets、Total Liabilities、Total Equity 等），列=报告期。
    """
    ticker = yf.Ticker(symbol)
    return ticker.quarterly_balance_sheet if quarterly else ticker.balance_sheet


def get_us_cash_flow(symbol: str, quarterly: bool = False) -> pd.DataFrame:
    """获取美股现金流量表。

    参数:
        symbol: 美股代码（如 "AAPL"）。
        quarterly: False=年度（默认），True=季度。

    返回:
        DataFrame，行=指标（Operating Cash Flow、Free Cash Flow、Capital Expenditure 等），列=报告期。
    """
    ticker = yf.Ticker(symbol)
    return ticker.quarterly_cashflow if quarterly else ticker.cashflow