# Domain Glossary

| Term | Meaning |
|---|---|
| **MWh** | Megawatt-hour, the unit of electrical energy traded. |
| **GBP/MWh** | Price of electricity per megawatt-hour in pounds. |
| **Long / buy** | You hold energy; you gain when the price rises. |
| **Short / sell** | You owe energy; you gain when the price falls. |
| **Net position** | Longs minus shorts, in MWh. A flat portfolio has net position 0. |
| **Exposure** | Money value of a position at the current price (`Q × P`). |
| **Unrealised P&L** | Paper profit or loss on an open position at today's price. |
| **Elexon / BMRS** | Operator of the GB balancing and settlement arrangements; publishes public market data. |
| **MID** | Market Index Data: wholesale short-term electricity prices and volumes. |
| **VWAP** | Volume-weighted average price: `sum(price × volume) / sum(volume)`. |
| **Volatility** | How much prices move; here the standard deviation of daily price changes. |
| **VaR** | Value at Risk: a loss level not expected to be exceeded on a given share of days (e.g. 95%). |
| **Historical VaR** | VaR estimated by replaying past observed price changes on today's position. |

## Reading a VaR result
"1-day 95% VaR of £5,000" means: using the historical window, on about 95% of days the loss on this position was at or below £5,000. On the worst ~5% of days it was larger, and VaR says nothing about how much larger.
