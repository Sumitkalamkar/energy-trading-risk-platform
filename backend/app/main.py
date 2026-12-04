from fastapi import FastAPI, HTTPException, Query

from app.models.schemas import TradeCreate, TradeOut
from app.services import market_data, risk_engine, trading

app = FastAPI(title="Energy Trading & Risk Platform", version="0.1.0",
              description="Portfolio demo using public and simulated data. Not trading advice.")

# In-memory store for Layer 1. Replaced by DynamoDB in a later layer.
_trades: list[trading.Trade] = []


def _prices(days: int):
    df, source = market_data.get_daily_prices(days)
    if len(df) < 2:
        raise HTTPException(status_code=503, detail="Not enough price data available")
    return df, source


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/market/prices")
def prices(days: int = Query(90, ge=5, le=365)):
    df, source = _prices(days)
    points = [{"date": r.date.date().isoformat(), "price": round(r.price, 2), "volume": round(r.volume, 1)}
              for r in df.itertuples()]
    return {"source": source, "prices": points}


@app.get("/api/market/summary")
def summary(days: int = Query(90, ge=5, le=365)):
    df, source = _prices(days)
    return {"source": source, **market_data.market_summary(df)}


@app.post("/api/trades", response_model=TradeOut, status_code=201)
def create_trade(body: TradeCreate):
    trade = trading.Trade(id=len(_trades) + 1, **body.model_dump())
    _trades.append(trade)
    return TradeOut(**trade.__dict__)


@app.get("/api/portfolio")
def portfolio():
    df, source = _prices(30)
    current = float(df["price"].iloc[-1])
    return {
        "source": source,
        "trades": [{**t.__dict__, "unrealised_pnl": trading.unrealised_pnl(t, current)} for t in _trades],
        "summary": trading.portfolio_summary(_trades, current),
    }


@app.get("/api/risk")
def risk(days: int = Query(90, ge=31, le=365), confidence: float = Query(0.95, gt=0, lt=1)):
    df, source = _prices(days)
    changes = risk_engine.daily_price_changes(df["price"])
    net = trading.net_quantity(_trades)
    try:
        var = risk_engine.historical_var(net, changes, confidence)
        vol = risk_engine.volatility(changes)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    return {
        "source": source,
        "net_quantity_mwh": net,
        "daily_volatility_gbp_mwh": vol,
        "var_1d_gbp": var,
        "confidence": confidence,
        "method": "historical simulation on daily VWAP changes",
        "note": "Simplified estimate, not a production risk model.",
    }
