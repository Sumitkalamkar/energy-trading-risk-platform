# Architecture

## Current state (Phase 1)

```mermaid
flowchart LR
    C[Client / Swagger UI] --> A[FastAPI app<br/>main.py]
    A --> M[market_data.py]
    A --> T[trading.py]
    A --> R[risk_engine.py]
    M -->|live| E[(Elexon Insights MID)]
    M -->|fallback| S[(data/sample_data.csv)]
    A --> MEM[(In-memory trade list)]
```

### Layers
- **API layer (`main.py`)**: routing, input validation (Pydantic), HTTP errors.
- **Services (`services/`)**: pure business logic with no HTTP concerns. `trading.py` and `risk_engine.py` have no I/O, which makes them easy to unit test.
- **Data access (`market_data.py`)**: the only module that talks to Elexon. Falls back to sample data and reports the `source` in every response.
- **Models (`models/schemas.py`)**: request/response contracts.

## Target state (Phases 3-5)

```mermaid
flowchart LR
    U[Browser] --> S3[S3 static site<br/>React + TypeScript]
    S3 --> G[API Gateway<br/>throttling, CORS]
    G --> L[Lambda<br/>FastAPI via Mangum]
    L --> E[(Elexon API)]
    L --> DDB[(DynamoDB)]
    L --> SM[Secrets / env config]
    L --> AI[OpenAI API]
    L --> CW[CloudWatch Logs]
```

### Security and cost controls (planned)
- Dedicated IAM role with least-privilege permissions
- OpenAI key stored server-side, never in the repo or the frontend
- API Gateway throttling and a per-request cap on AI calls
- AWS Budgets alert (alerts only; it does not stop charges)
- Tear down unused resources

## AI analyst data flow (Phase 3)

1. Backend computes P&L, exposure, volatility and VaR in Python.
2. Backend sends only those structured numbers plus the user's question to the model.
3. The prompt instructs the model to separate verified figures from interpretation, to say when data is missing, and not to claim knowledge of live market events.
4. Response is returned with a disclaimer.
