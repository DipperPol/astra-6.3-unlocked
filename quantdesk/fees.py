"""Desk 09 · Fees: what the middleman costs you, in plain math."""
from __future__ import annotations
import math


def fee_drag(years: float, annual_fee: float, gross_return: float = 0.07) -> float:
    """Share of final wealth lost to a yearly % fee.

    1 - ((1+g-f)/(1+g))**years. A 1% fee for 30 years at 7% eats ~24% of the end balance.
    """
    return 1.0 - ((1.0 + gross_return - annual_fee) / (1.0 + gross_return)) ** years


def cost_drag(turnover_per_year: float, cost_bps_per_side: float) -> float:
    """Yearly return lost to trading costs: turnover x 2 sides x cost."""
    return turnover_per_year * 2.0 * cost_bps_per_side / 1e4


def breakeven_hit_rate(win: float, loss: float, cost: float = 0.0) -> float:
    """Win rate you need to break even when a win pays `win`, a loss costs `loss`, plus `cost` per trade."""
    return (loss + cost) / (win + loss)


def margin_cost(borrowed: float, rate: float, days: float) -> float:
    """Interest on borrowed money, simple daily accrual (365-day year)."""
    return borrowed * rate * days / 365.0


def spread_cost(bid: float, ask: float) -> float:
    """Cost of a round trip that crosses the spread, as a fraction of the mid."""
    mid = 0.5 * (bid + ask)
    return (ask - bid) / mid
