"""Desk 11 · Fixed income: price, yield, duration, convexity."""
from __future__ import annotations
import numpy as np
from scipy.optimize import brentq


def _flows(face, coupon_rate, years, freq):
    n = int(round(years * freq))
    t = np.arange(1, n + 1) / freq
    cf = np.full(n, face * coupon_rate / freq)
    cf[-1] += face
    return t, cf


def bond_price(face: float, coupon_rate: float, ytm: float, years: float, freq: int = 2) -> float:
    """P = sum CF_t / (1 + y/f)^(f t)."""
    t, cf = _flows(face, coupon_rate, years, freq)
    return float(np.sum(cf / (1 + ytm / freq) ** (freq * t)))


def bond_ytm(price: float, face: float, coupon_rate: float, years: float, freq: int = 2) -> float:
    """Yield to maturity: the y that makes bond_price(y) = price."""
    return float(brentq(lambda y: bond_price(face, coupon_rate, y, years, freq) - price, -0.99, 5.0))


def macaulay_duration(face: float, coupon_rate: float, ytm: float, years: float, freq: int = 2) -> float:
    """D = sum t * PV(CF_t) / P, in years."""
    t, cf = _flows(face, coupon_rate, years, freq)
    pv = cf / (1 + ytm / freq) ** (freq * t)
    return float(np.sum(t * pv) / np.sum(pv))


def modified_duration(face: float, coupon_rate: float, ytm: float, years: float, freq: int = 2) -> float:
    """D_mod = D_mac / (1 + y/f): % price drop per 1.00 rise in yield."""
    return macaulay_duration(face, coupon_rate, ytm, years, freq) / (1 + ytm / freq)


def convexity(face: float, coupon_rate: float, ytm: float, years: float, freq: int = 2) -> float:
    """C = sum t (t + 1/f) PV(CF_t) / (P (1 + y/f)^2)."""
    t, cf = _flows(face, coupon_rate, years, freq)
    pv = cf / (1 + ytm / freq) ** (freq * t)
    return float(np.sum(t * (t + 1 / freq) * pv) / (np.sum(pv) * (1 + ytm / freq) ** 2))
