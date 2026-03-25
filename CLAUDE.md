# Project

## Build & Test
- Run: `uv run python -m {{project_name}}`
- Test: `uv run pytest`
- Lint: `uv run ruff check .`
- Format: `uv run ruff format .`

## Architecture
- Source code in `src/{{project_name}}/`
- Tests in `tests/`
- Entry point: `src/{{project_name}}/__main__.py`
