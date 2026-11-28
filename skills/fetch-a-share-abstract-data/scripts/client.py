"""A股关键数据客户端 — 单一入口，按需导入。"""
from scripts._financial import get_a_stock_financial_abstract
from scripts._financial import get_a_stock_financial_indicator_names
from scripts._ipo import get_a_stock_ipo_info
from scripts._valuation import get_a_stock_daily_valuation
from scripts._valuation import get_a_stock_valuation_quantile
from scripts._valuation import get_target_valuation_percentile
from scripts._valuation import get_valuation_at_percentile

__all__ = [
    "get_a_stock_daily_valuation",
    "get_a_stock_valuation_quantile",
    "get_target_valuation_percentile",
    "get_valuation_at_percentile",
    "get_a_stock_financial_abstract",
    "get_a_stock_financial_indicator_names",
    "get_a_stock_ipo_info",
]
