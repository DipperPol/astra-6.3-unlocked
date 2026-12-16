"""Desk 12 · Factors: is it skill or just market exposure?"""
from __future__ import annotations
import numpy as np


def capm_beta(asset_returns, market_returns) -> float:
    """beta = Cov(r_a, r_m) / Var(r_m)."""
    a, m = np.asarray(asset_returns, float), np.asarray(market_returns, float)
    return float(np.cov(a, m, ddof=1)[0, 1] / np.var(m, ddof=1))


def jensen_alpha(asset_returns, market_returns, rf: float = 0.0, periods: int = 252) -> float:
    """alpha = mean(r_a - rf) - beta * mean(r_m - rf), annualised."""
    a, m = np.asarray(asset_returns, float) - rf, np.asarray(market_returns, float) - rf
    b = capm_beta(a, m)
    return float((a.mean() - b * m.mean()) * periods)


def treynor_ratio(asset_returns, market_returns, rf: float = 0.0, periods: int = 252) -> float:
    """(mean excess return, annualised) / beta."""
    a = np.asarray(asset_returns, float) - rf
    return float(a.mean() * periods / capm_beta(asset_returns, market_returns))


def information_ratio(asset_returns, benchmark_returns, periods: int = 252) -> float:
    """IR = sqrt(P) * mean(r_a - r_b) / std(r_a - r_b)."""
    d = np.asarray(asset_returns, float) - np.asarray(benchmark_returns, float)
    return float(np.sqrt(periods) * d.mean() / d.std(ddof=1))


def fundamental_law_ir(ic: float, breadth: float) -> float:
    """Grinold (1989): IR ~ IC * sqrt(breadth)."""
    return float(ic * np.sqrt(breadth))
