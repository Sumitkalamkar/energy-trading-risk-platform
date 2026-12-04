import pytest
from fastapi.testclient import TestClient

from app import main


@pytest.fixture(autouse=True)
def use_sample_data_and_reset(monkeypatch):
    monkeypatch.setenv("USE_SAMPLE_DATA", "1")
    main._trades.clear()


client = TestClient(main.app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_prices_and_summary():
    r = client.get("/api/market/prices?days=60")
    assert r.status_code == 200
    assert len(r.json()["prices"]) == 60
    s = client.get("/api/market/summary").json()
    assert s["min_price"] <= s["average_price"] <= s["max_price"]


def test_create_trade_and_portfolio():
    r = client.post("/api/trades", json={"side": "buy", "quantity_mwh": 100, "entry_price": 80})
    assert r.status_code == 201
    p = client.get("/api/portfolio").json()
    assert len(p["trades"]) == 1
    assert p["summary"]["net_quantity_mwh"] == 100


@pytest.mark.parametrize("body", [
    {"side": "hold", "quantity_mwh": 100, "entry_price": 80},
    {"side": "buy", "quantity_mwh": -5, "entry_price": 80},
    {"side": "buy", "quantity_mwh": 0, "entry_price": 80},
    {"side": "buy", "quantity_mwh": 100},
])
def test_invalid_trade_rejected(body):
    assert client.post("/api/trades", json=body).status_code == 422


def test_risk_with_position():
    client.post("/api/trades", json={"side": "buy", "quantity_mwh": 100, "entry_price": 80})
    r = client.get("/api/risk?days=100").json()
    assert r["var_1d_gbp"] > 0
    assert r["daily_volatility_gbp_mwh"] > 0


def test_risk_flat_portfolio_zero_var():
    assert client.get("/api/risk").json()["var_1d_gbp"] == 0
