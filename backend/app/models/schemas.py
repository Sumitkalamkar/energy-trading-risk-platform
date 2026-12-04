"""Request/response models. Pydantic validates input before it reaches business logic."""
from typing import Literal
from pydantic import BaseModel, Field


class TradeCreate(BaseModel):
    side: Literal["buy", "sell"]
    quantity_mwh: float = Field(gt=0, le=1_000_000, description="Contracted quantity in MWh")
    entry_price: float = Field(gt=-500, lt=10_000, description="Entry price in GBP/MWh")


class TradeOut(TradeCreate):
    id: int
