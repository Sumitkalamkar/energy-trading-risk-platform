# Contributing

This is a personal portfolio project, but it follows normal team practices.

1. Create an issue describing the change and acceptance criteria.
2. Branch from `main`: `feature/<short-name>` or `fix/<short-name>`.
3. Write or update tests; run `python -m pytest` in `backend/`.
4. Open a pull request using the template. CI must pass.
5. Update docs (README, roadmap, ADRs) when behaviour or decisions change.

Never commit secrets (API keys, `.env`). See [docs/PROJECT_MANAGEMENT.md](docs/PROJECT_MANAGEMENT.md).
