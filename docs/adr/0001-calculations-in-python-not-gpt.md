# ADR-0001: Financial calculations live in Python, not in the language model

**Status:** Accepted

**Context:** The app explains P&L and risk with a GPT model. Language models can make arithmetic errors and can state plausible but false facts.

**Decision:** All numbers (P&L, exposure, volatility, VaR) are computed in tested Python. The model only receives the computed results and explains them.

**Consequences:** Results are reproducible and unit-testable. The model's role is limited to explanation, and prompts must forbid inventing market events. The cost is extra prompt-design work.
