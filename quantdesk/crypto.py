"""Desk 13 · Crypto: funding, basis, liquidation, LP math."""
from __future__ import annotations
import math


def funding_apr(rate_per_period: float, periods_per_day: int = 3) -> float:
    """Perp funding to a simple yearly rate: rate x periods/day x 365."""
    return rate_per_period * periods_per_day * 365


def basis_annualized(futures: float, spot: float, days_to_expiry: float) -> float:
    """Cash-and-carry yield: (F/S - 1) x 365 / days."""
    return (futures / spot - 1.0) * 365.0 / days_to_expiry


def liquidation_price(entry: float, leverage: float, side: str = "long", maint_margin: float = 0.005) -> float:
    """Isolated margin, linear contract: long liq = entry (1 - 1/L + mm), short = entry (1 + 1/L - mm)."""
    if side == "long":
        return entry * (1 - 1 / leverage + maint_margin)
    return entry * (1 + 1 / leverage - maint_margin)


def impermanent_loss(price_ratio: float) -> float:
    """Uniswap v2 50/50 pool vs holding: 2 sqrt(k)/(1+k) - 1, k = P_new/P_old."""
    return 2 * math.sqrt(price_ratio) / (1 + price_ratio) - 1


def apr_to_apy(apr: float, compounds_per_year: int = 365) -> float:
    """APY = (1 + APR/n)^n - 1."""
    return (1 + apr / compounds_per_year) ** compounds_per_year - 1
