"""Risk maths: volatility and simplified historical Value at Risk (VaR).

Assumptions (state these in interviews):
- Uses daily volume-weighted average prices, not intraday data.
- Historical simulation: replay past daily price changes against today's net position.
- Assumes the future resembles the sample window; ignores liquidity, basis and
  shape risk, and delivery-period structure.
- A simplified estimate, NOT a production risk model.
"""
import numpy as np
import pandas as pd

MIN_OBSERVATIONS = 30


def daily_price_changes(prices: pd.Series) -> np.ndarray:
    """Absolute day-on-day change in GBP/MWh."""
    return prices.diff().dropna().to_numpy()


def volatility(changes: np.ndarray) -> float:
    """Sample standard deviation of daily price changes (GBP/MWh)."""
    if len(changes) < 2:
        raise ValueError("Need at least 2 price changes to compute volatility")
    return float(np.std(changes, ddof=1))


def historical_var(net_quantity_mwh: float, changes: np.ndarray, confidence: float = 0.95) -> float:
    """One-day historical VaR in GBP, returned as a positive loss number.

    Each historical price change is applied to the current net position to get
    a distribution of hypothetical daily P&L. VaR is the loss at the
    (1 - confidence) percentile of that distribution.
    """
    if not 0 < confidence < 1:
        raise ValueError("confidence must be between 0 and 1")
    if len(changes) < MIN_OBSERVATIONS:
        raise ValueError(f"Need at least {MIN_OBSERVATIONS} observations for VaR, got {len(changes)}")
    pnl = net_quantity_mwh * changes
    cutoff = np.percentile(pnl, (1 - confidence) * 100)
    return float(max(0.0, -cutoff))
