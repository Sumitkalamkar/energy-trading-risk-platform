# ADR-0003: Daily VWAP prices and simplified historical VaR

**Status:** Accepted

**Context:** Elexon MID gives half-hourly prices and volumes. Risk needs a simple, explainable method suitable for a demo.

**Decision:** Aggregate to a daily volume-weighted average price and compute 1-day historical-simulation VaR on daily price changes, requiring at least 30 observations.

**Consequences:** Easy to test and explain. Limitations are documented: no intraday risk, no delivery-period or shape risk, and it assumes the past window represents the future. It is labelled a simplified estimate, not a production model.
