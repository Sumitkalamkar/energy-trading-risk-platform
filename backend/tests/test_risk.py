import numpy as np
import pandas as pd
import pytest
from app.services.risk_engine import daily_price_changes, historical_var, volatility


def test_daily_price_changes():
    changes = daily_price_changes(pd.Series([10.0, 12.0, 11.0]))
    assert list(changes) == [2.0, -1.0]


def test_volatility_known_value():
    # sample std of [1,2,3,4,5] is sqrt(2.5)
    assert volatility(np.array([1, 2, 3, 4, 5])) == pytest.approx(2.5 ** 0.5)


def test_var_known_value():
    changes = np.arange(-50, 50, dtype=float)  # 100 evenly spaced changes
    var = historical_var(10, changes, 0.95)
    # 5th percentile of 10*changes
    assert var == pytest.approx(-np.percentile(10 * changes, 5))
    assert var > 0


def test_var_scales_with_position_size():
    changes = np.random.default_rng(1).normal(0, 4, 100)
    assert historical_var(200, changes) == pytest.approx(2 * historical_var(100, changes))


def test_short_position_has_var_too():
    changes = np.random.default_rng(1).normal(0, 4, 100)
    assert historical_var(-100, changes) > 0


def test_flat_portfolio_has_zero_var():
    changes = np.random.default_rng(1).normal(0, 4, 100)
    assert historical_var(0, changes) == 0


def test_var_needs_enough_data():
    with pytest.raises(ValueError):
        historical_var(100, np.array([1.0, 2.0]))


def test_var_rejects_bad_confidence():
    with pytest.raises(ValueError):
        historical_var(100, np.zeros(50), confidence=1.5)
