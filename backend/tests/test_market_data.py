import pandas as pd
import pytest
from app.services.market_data import to_daily


def _raw(rows):
    return pd.DataFrame(rows, columns=["settlementDate", "dataProvider", "price", "volume"])


def test_to_daily_is_volume_weighted():
    raw = _raw([
        ("2025-01-01", "APXMIDP", 100.0, 10.0),
        ("2025-01-01", "APXMIDP", 50.0, 30.0),
    ])
    daily = to_daily(raw)
    assert daily.loc[0, "price"] == pytest.approx((100 * 10 + 50 * 30) / 40)
    assert daily.loc[0, "volume"] == 40


def test_to_daily_ignores_zero_volume_and_other_providers():
    raw = _raw([
        ("2025-01-01", "N2EXMIDP", 0.0, 0.0),
        ("2025-01-01", "APXMIDP", 90.0, 0.0),
        ("2025-01-01", "APXMIDP", 80.0, 5.0),
    ])
    assert to_daily(raw).loc[0, "price"] == 80.0


def test_to_daily_raises_when_nothing_usable():
    with pytest.raises(ValueError):
        to_daily(_raw([("2025-01-01", "N2EXMIDP", 0.0, 0.0)]))
