# ADR-0004: Sample-data fallback and in-memory trade storage first

**Status:** Accepted (storage decision to be revisited in Phase 5)

**Context:** The app must be testable offline and shippable in small steps.

**Decision:** Use a synthetic CSV fallback when the live API fails, and report `source` in every response so it is never mistaken for real data. Store trades in memory until DynamoDB is added.

**Consequences:** Reliable tests and demos. The fallback can hide live-API failures, so logging and the `source` field are required. Trades reset on restart until Phase 5.
