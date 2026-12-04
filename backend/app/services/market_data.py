"""Market data: Elexon Insights MID (Market Index Data) with a CSV fallback.

Elexon Insights API: https://developer.data.elexon.co.uk/
MID returns half-hourly prices (GBP/MWh) and volumes (MWh). We keep the APX
provider rows with non-zero volume and aggregate to daily volume-weighted prices.
"""
import os
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import requests

ELEXON_MID_URL = "https://data.elexon.co.uk/bmrs/api/v1/datasets/MID"
SAMPLE_PATH = Path(__file__).resolve().parents[3] / "data" / "sample_data.csv"
CHUNK_DAYS = 7  # keep each request window small
TIMEOUT_SECONDS = 15


def load_sample() -> pd.DataFrame:
    df = pd.read_csv(SAMPLE_PATH, parse_dates=["date"])
    return df.sort_values("date").reset_index(drop=True)


def _fetch_chunk(start: date, end: date) -> list[dict]:
    params = {"from": start.isoformat(), "to": end.isoformat(), "format": "json"}
    resp = requests.get(ELEXON_MID_URL, params=params, timeout=TIMEOUT_SECONDS)
    resp.raise_for_status()
    return resp.json().get("data", [])


def fetch_elexon(start: date, end: date) -> pd.DataFrame:
    rows: list[dict] = []
    cursor = start
    while cursor <= end:
        chunk_end = min(cursor + timedelta(days=CHUNK_DAYS - 1), end)
        rows.extend(_fetch_chunk(cursor, chunk_end))
        cursor = chunk_end + timedelta(days=1)
    if not rows:
        raise ValueError("Elexon returned no data")
    return to_daily(pd.DataFrame(rows))


def to_daily(raw: pd.DataFrame) -> pd.DataFrame:
    """Half-hourly MID rows -> daily volume-weighted average price."""
    df = raw[(raw["dataProvider"] == "APXMIDP") & (raw["volume"] > 0)].copy()
    if df.empty:
        raise ValueError("No usable MID rows (APXMIDP with volume > 0)")
    df["date"] = pd.to_datetime(df["settlementDate"])
    df["notional"] = df["price"] * df["volume"]
    daily = df.groupby("date").agg(notional=("notional", "sum"), volume=("volume", "sum")).reset_index()
    daily["price"] = daily["notional"] / daily["volume"]
    return daily[["date", "price", "volume"]].sort_values("date").reset_index(drop=True)


def get_daily_prices(days: int = 90) -> tuple[pd.DataFrame, str]:
    """Return (daily prices, source). Falls back to the sample CSV on any failure."""
    if os.getenv("USE_SAMPLE_DATA") == "1":
        return load_sample().tail(days), "sample"
    try:
        end = date.today()
        return fetch_elexon(end - timedelta(days=days), end), "elexon"
    except Exception:
        return load_sample().tail(days), "sample"


def market_summary(df: pd.DataFrame) -> dict:
    prices = df["price"]
    latest, previous = float(prices.iloc[-1]), float(prices.iloc[-2])
    return {
        "latest_price": latest,
        "previous_price": previous,
        "daily_change_pct": (latest - previous) / previous * 100,
        "average_price": float(prices.mean()),
        "min_price": float(prices.min()),
        "max_price": float(prices.max()),
        "observations": int(len(prices)),
    }
