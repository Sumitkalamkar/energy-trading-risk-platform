# Roadmap

Each phase ends in a working, committed state of the repository. Dates are intentionally not fixed; phases are completed in order as time allows.

## Phase 1: Core backend (Done)
- [x] Project structure, FastAPI skeleton, `/health`
- [x] Elexon MID fetcher with fallback and daily VWAP aggregation
- [x] P&L, exposure, volatility, historical VaR
- [x] REST endpoints with validation
- [x] 27 unit/API tests, GitHub Actions CI

## Phase 2: Data hardening
- [ ] Verify live Elexon responses end to end (record real response shape)
- [ ] Add short-lived caching to avoid repeated API calls
- [ ] Distinguish "API down" from "no data" in errors and logs
- [ ] Contract test using a saved real Elexon response
- **Done when:** `source` is `elexon` in normal use and failures are logged clearly.

## Phase 3: GPT analyst
- [ ] `POST /api/ai/analyse` with grounded, structured prompt
- [ ] Key via environment variable; never logged
- [ ] Request size limit and per-user rate limit
- [ ] Tests with the model call mocked
- **Done when:** answers reference only supplied numbers and flag missing information.

## Phase 4: Frontend
- [ ] React + TypeScript project, API client layer
- [ ] Price chart (Recharts), summary cards
- [ ] Trade form with validation, portfolio table
- [ ] Risk panel and AI analyst chat box
- **Done when:** a user can create a trade and see P&L, VaR and an explanation in the UI.

## Phase 5: AWS deployment
- [ ] Budget alert and dedicated IAM user/role first
- [ ] Backend on Lambda + API Gateway
- [ ] Frontend on S3
- [ ] DynamoDB for trades
- [ ] CloudWatch logs, throttling
- **Done when:** a public demo URL works and costs are verified.

## Phase 6: Presentation
- [ ] Architecture diagram image, screenshots, demo video
- [ ] README final pass, limitations and decisions reviewed

## Future ideas (not committed)
- Natural gas prices (needs a properly licensed dataset)
- Stress-test scenarios, Expected Shortfall
- Authentication and multi-user portfolios
