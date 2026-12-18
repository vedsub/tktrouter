# AGENTS.md

## Project
- **Project**: Google ADK Multi-Agent Ticket Classifier and Router (`p06_ticket_router`).
- **Model**: Always use `openai/gpt-4o-mini` via `LiteLlm` (`OPENAI_API_KEY`).

## Package Layout
- `ticket_router/` is an ADK agent package exposing `root_agent` in `ticket_router/agent.py` and `from . import agent` in `ticket_router/__init__.py`.

## Testing
- Run offline tests with `python -m pytest -q`.
- Mark live API tests with `@pytest.mark.live` so they are skipped by default.

## Workflow
- Build strictly one step at a time. Do not scaffold future steps until asked.
- Always run `pytest` after edits to verify.

## Git
- Use Conventional Commits (e.g., `feat(p06): ...`).
