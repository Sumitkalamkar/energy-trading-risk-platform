# Project Management

How this project is planned and delivered, using the same lightweight practices used in professional teams.

## Workflow
- **Board:** GitHub Projects with columns `Backlog → Ready → In progress → In review → Done`.
- **Issues:** every task is an issue with acceptance criteria (see templates in `.github/ISSUE_TEMPLATE`).
- **Milestones:** one per roadmap phase.
- **Labels:** `type:feature`, `type:bug`, `type:docs`, `type:infra`, `phase:1` ... `phase:6`, `priority:high|medium|low`.

## Branching and commits
- `main` is always working and passes CI.
- Work on short-lived branches: `feature/ai-analyst-endpoint`, `fix/elexon-timeout`.
- Merge through pull requests, even when working alone.
- Commit messages: imperative and specific, e.g. `Add historical VaR with tests`. Prefix optional (`feat:`, `fix:`, `docs:`, `test:`).

## Definition of done
A task is done when:
1. Code is merged to `main` through a PR
2. New logic has tests and CI is green
3. Relevant docs (README, ADR, roadmap) are updated
4. No secrets are committed

## Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Elexon API format changes or is unavailable | Medium | High | Fallback dataset, contract test, clear logging |
| Unexpected AWS or OpenAI cost | Medium | Medium | Budget alerts, throttling, usage caps, tear down resources |
| AI gives misleading financial statements | Medium | High | Calculations in Python only, grounded prompts, disclaimer |
| Scope creep | High | Medium | Phased roadmap; extras only after core is deployed |
| Secret leaked to GitHub | Low | High | `.gitignore` for `.env`, server-side keys only |
| Limited time | Medium | Medium | Each phase leaves a working state |

## Backlog
See [BACKLOG.md](BACKLOG.md) for the initial list of issues to create.
