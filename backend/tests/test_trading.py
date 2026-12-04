import pytest
from app.services.trading import Trade, net_quantity, portfolio_summary, position_value, unrealised_pnl


def test_position_value():
    assert position_value(100, 95) == 9500


def test_long_profit_matches_proposal_example():
    # 100 MWh bought at 80, now 95 -> 100 * 15 = 1500
    assert unrealised_pnl(Trade(1, "buy", 100, 80), 95) == 1500


def test_long_loss():
    assert unrealised_pnl(Trade(1, "buy", 100, 80), 70) == -1000


def test_short_gains_when_price_falls():
    assert unrealised_pnl(Trade(1, "sell", 100, 80), 70) == 1000


def test_net_quantity_nets_longs_and_shorts():
    trades = [Trade(1, "buy", 100, 80), Trade(2, "sell", 40, 82)]
    assert net_quantity(trades) == 60


def test_portfolio_summary():
    s = portfolio_summary([Trade(1, "buy", 100, 80)], 95)
    assert s["net_exposure_gbp"] == 9500
    assert s["total_unrealised_pnl"] == 1500


def test_invalid_side_raises():
    with pytest.raises(ValueError):
        unrealised_pnl(Trade(1, "hold", 100, 80), 95)
