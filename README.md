# AI-Powered Energy Trading & Risk Intelligence Platform

[![Backend tests](https://github.com/Sumitkalamkar/energy-trading-risk-platform/actions/workflows/backend-tests.yml/badge.svg)](https://github.com/Sumitkalamkar/energy-trading-risk-platform/actions)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Status](https://img.shields.io/badge/status-in%20development-orange)

A full-stack, cloud-oriented application that combines **real UK electricity market data**, **simulated trading positions**, **quantitative risk analytics** and (planned) **GPT-powered explanations** in one interface.

> **Disclaimer:** Built for learning and portfolio purposes using public and simulated data. It is not a production trading system, does not give trading advice, and is not affiliated with or representative of any company's internal systems.

---

## Why this project exists

Energy trading teams need to watch fast-moving prices, understand how exposed their portfolio is, and assess what could go wrong, often across several tools. This project explores how a small, well-tested software system can bring those pieces together:

1. **Market data** from a public source (Elexon Insights)
2. **Positions and P&L** for simulated buy/sell trades
3. **Risk metrics**: exposure, volatility and historical Value at Risk (VaR)
4. **An AI analyst** that explains the *calculated* results in plain English

**Core design principle:** all financial calculations are done in deterministic, unit-tested Python. The language model only explains numbers it is given. It never calculates and never invents market events.

---

## Project status

| Phase | Scope | Status |
|---|---|---|
| 1 | Backend: market data, P&L, exposure, volatility, VaR, REST API, tests, CI | Done |
| 2 | Data hardening: live-source verification, caching, error handling | Planned |
| 3 | GPT analyst endpoint (server-side key, grounded prompts) | Planned |
| 4 | React + TypeScript dashboard | Planned |
| 5 | AWS deployment (Lambda, API Gateway, S3, CloudWatch) | Planned |
| 6 | Polish: diagrams, screenshots, demo video | Planned |

Detailed plan: [docs/ROADMAP.md](docs/ROADMAP.md) · Working practices: [docs/PROJECT_MANAGEMENT.md](docs/PROJECT_MANAGEMENT.md)

---

## Architecture

Current state (Phase 1) and target state are described in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md). Target design:

```mermaid
flowchart LR
    U[User browser] --> FE[React + TypeScript<br/>S3 static hosting]
    FE -->|HTTPS| APIGW[API Gateway<br/>throttling]
    APIGW --> L[Lambda: FastAPI backend]
    L --> E[(Elexon Insights API<br/>market prices)]
    L --> D[(DynamoDB<br/>simulated trades)]
    L --> O[OpenAI API<br/>explanations only]
    L --> CW[CloudWatch logs]
```

The browser never sees the OpenAI key; it stays on the backend.

---

## Features

- **Market dashboard (API ready):** daily volume-weighted prices, summary statistics, day-on-day change
- **Trading simulator:** create buy/sell positions with validated input
- **Risk engine:** net exposure, daily volatility, 1-day historical VaR at a chosen confidence level
- **Resilient data layer:** live Elexon data with a clearly-labelled fallback; every response reports its `source`
- **Automated tests and CI:** 27 pytest tests run on every push

## Tech stack

| Layer | Technology | Why |
|---|---|---|
| Backend | Python, FastAPI, Pydantic | Typed, validated REST APIs with automatic docs |
| Analytics | Pandas, NumPy | Time-series handling and risk maths |
| Testing | pytest, GitHub Actions | Repeatable quality checks |
| Frontend (planned) | React, TypeScript, Recharts | Interactive charts and forms |
| Cloud (planned) | AWS Lambda, API Gateway, S3, DynamoDB, CloudWatch | Low-cost serverless hosting |
| AI (planned) | OpenAI GPT API | Plain-English explanation of computed results |

Infrastructure is deliberately simple: no Kubernetes or microservices for a project of this size. See [ADR-0002](docs/adr/0002-serverless-over-kubernetes.md).

---

## Quick start (backend)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest -v
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.
Set `USE_SAMPLE_DATA=1` to run offline with the bundled sample.

## API

| Endpoint | Purpose |
|---|---|
| `GET /health` | Health check |
| `GET /api/market/prices` | Daily price history |
| `GET /api/market/summary` | Latest, average, min/max, daily change |
| `POST /api/trades` | Create a simulated trade |
| `GET /api/portfolio` | Positions, exposure and unrealised P&L |
| `GET /api/risk` | Net position, volatility, historical VaR |
| `POST /api/ai/analyse` | *(planned)* GPT explanation of results |

## Calculations

All implemented in `backend/app/services/` and covered by tests.

- Position value: `V = Q × P`
- Unrealised P&L: `direction × Q × (P_current − P_entry)` (buy = +1, sell = −1)
- Volatility: sample standard deviation of daily price changes
- 1-day historical VaR: apply each historical daily price change to the current net position; VaR is the loss at the (1 − confidence) percentile

Terms are explained in [docs/DOMAIN.md](docs/DOMAIN.md).

## Data sources

- **Live:** [Elexon Insights API](https://developer.data.elexon.co.uk/), Market Index Data (MID), GBP/MWh
- **Fallback / tests:** `data/sample_data.csv` is **synthetic** (a generated random walk), not real market data

## Limitations (known and intentional)

- VaR is a simplified historical estimate on daily prices. It excludes basis, liquidity, shape and delivery-period risk.
- P&L excludes fees, financing, delivery and settlement costs.
- Trades are stored in memory and reset on restart until DynamoDB is added.
- Electricity only. Gas requires a properly licensed dataset.

## Engineering decisions

Key choices are recorded as short Architecture Decision Records in [docs/adr/](docs/adr/).

## Use of AI tools

AI assistance was used while developing this project. All code is reviewed, run and tested by the author, and the in-app AI analyst is constrained to explain pre-computed results.

## Repository layout

```
backend/        FastAPI app, services, tests
frontend/       (planned) React + TypeScript UI
infrastructure/ (planned) AWS deployment configuration
data/           Synthetic sample dataset
docs/           Architecture, roadmap, decisions, domain notes
.github/        CI workflows, issue and PR templates
```

## License

MIT. See [LICENSE](LICENSE).
