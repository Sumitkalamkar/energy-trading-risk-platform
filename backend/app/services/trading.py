"""Trading maths. Pure functions, no I/O, so they are easy to test.

Convention: a 'buy' (long) position gains when price rises, a 'sell' (short)
position gains when price falls.
    PnL = direction * Q * (P_current - P_entry)
Excludes fees, financing, delivery and settlement costs.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Trade:
    id: int
    side: str  # "buy" or "sell"
    quantity_mwh: float
    entry_price: float


def direction(side: str) -> int:
    if side == "buy":
        return 1
    if side == "sell":
        return -1
    raise ValueError(f"side must be 'buy' or 'sell', got {side!r}")


def position_value(quantity_mwh: float, price: float) -> float:
    """V = Q * P"""
    return quantity_mwh * price


def unrealised_pnl(trade: Trade, current_price: float) -> float:
    return direction(trade.side) * trade.quantity_mwh * (current_price - trade.entry_price)


def net_quantity(trades: list[Trade]) -> float:
    """Signed MWh exposure: longs positive, shorts negative."""
    return sum(direction(t.side) * t.quantity_mwh for t in trades)


def portfolio_summary(trades: list[Trade], current_price: float) -> dict:
    net = net_quantity(trades)
    return {
        "trade_count": len(trades),
        "net_quantity_mwh": net,
        "current_price": current_price,
        "net_exposure_gbp": position_value(net, current_price),
        "gross_exposure_gbp": sum(position_value(t.quantity_mwh, current_price) for t in trades),
        "total_unrealised_pnl": sum(unrealised_pnl(t, current_price) for t in trades),
    }
