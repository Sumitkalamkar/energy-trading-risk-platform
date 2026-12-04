# Initial Backlog

Create these as GitHub issues, assign the milestone, and move them across the board as work progresses.

## Phase 2: Data hardening
1. **Verify live Elexon response shape** (`type:feature`, high). Run the fetcher, save a real response sample. *AC:* sample stored in `backend/tests/fixtures`.
2. **Add response caching** (medium). *AC:* repeated calls within 15 min do not hit Elexon.
3. **Structured logging for data source failures** (medium). *AC:* log distinguishes timeout, HTTP error and empty data.
4. **Contract test using saved Elexon response** (medium). *AC:* `to_daily` tested against real fixture.

## Phase 3: GPT analyst
5. **Design the structured prompt** (high). *AC:* prompt includes only computed values and explicit rules.
6. **Implement `POST /api/ai/analyse`** (high). *AC:* returns explanation plus disclaimer; model call mocked in tests.
7. **Rate limiting and input size cap** (high). *AC:* excess requests return 429.

## Phase 4: Frontend
8. **Scaffold React + TypeScript app** (high).
9. **Price chart and summary cards** (high).
10. **Trade form and portfolio table** (high).
11. **Risk panel** (medium).
12. **AI analyst chat box** (medium).

## Phase 5: AWS
13. **Set up AWS Budget alert and IAM role** (high). *AC:* alert configured before any deployment.
14. **Deploy backend to Lambda + API Gateway** (high).
15. **Host frontend on S3** (medium).
16. **Move trades to DynamoDB** (medium).

## Phase 6: Presentation
17. **Architecture diagram image** (medium).
18. **Screenshots and demo video** (medium).
19. **Final README review** (medium).
