# AI Agent Instructions

Moonraker API is an async Python client for the Moonraker WebSocket API. The public client is in `moonraker_api/moonrakerclient.py`, constants are in `moonraker_api/const.py`, and WebSocket internals are in `moonraker_api/websockets/`. Tests live in `tests/`.

## Git Commit Guidelines

- Use Conventional Commits (`feat:`, `fix:`, `deps:`, `chore:`, etc.) so semantic-release can classify changes. Never edit `CHANGELOG.md` directly; semantic-release generates it.
- Do not amend, squash, or rebase commits already pushed to a PR branch after the PR opens. Add follow-up commits so reviewers can see what changed since their last review.
- Do not attribute AI agents in commits.
- Do not commit virtual environments, caches, coverage output, or generated release artifacts unless the release process explicitly requires them.

## Pull Requests

- Use `.github/PULL_REQUEST_TEMPLATE.md` as written. Do not edit the template file or add, remove, or rewrite its sections, comments, or checklist items in the PR description.
- In the `Verification` section, only mark existing checkboxes that apply. Do not add lines, and leave all unchecked items in place.
- Open an issue describing the change before submitting a PR. Describe the change and list the test commands run under `Proposed changes`; link related issues under `Related issues`.
- Call out backward-incompatible changes and explain how users should migrate. Use `feat!:` or a `BREAKING CHANGE:` footer as appropriate.

## Code Review

- Start review comments with a short sentence summarizing the suggested fix. Focus on correctness, compatibility, and maintainability; leave mechanical style and formatting to Ruff.
- Flag comments that explain what straightforward code does instead of why it does it.
- Keep dependency-bump PRs limited to the bump and changes it requires.
- Check that contributor PR descriptions retain every template section and checklist item, including unchecked boxes. Skip the template check for automated dependency-bot PRs, not the rest of the review.

## Development Commands

Reuse the repository's virtual environment if it exists. Otherwise, create and populate it:

```bash
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements-dev.txt
```

With the virtual environment active, run the same lint and format checks as CI:

```bash
ruff check .
ruff format --check .
```

Run `ruff format .` to apply formatting. Install Node dependencies only for release tooling: `npm ci` requires Node 24 or later.

## Python Compatibility

- Keep code compatible with the minimum declared in `setup.py` (currently Python 3.10). Do not raise it incidentally.
- The GitHub Actions matrix covers Python 3.10 through 3.14. Report which Python versions you actually tested.

## Testing

- Use `python -m pytest` from the active virtual environment. `asyncio_mode = auto` is configured in `setup.cfg`. Run affected test files first; for full coverage, run `python -m pytest --cov-report=xml --cov=moonraker_api tests/`.
- Name test files `test_*.py`. Reuse fixtures in `tests/conftest.py`, sample payloads in `tests/data.py`, and the fake aiohttp Moonraker services in `tests/common.py` instead of calling a live server.
- Add or update async coverage for changes to WebSocket connections, requests, notifications, and error handling.
- Prefer concrete types. If a test needs a fixture but does not use its value, prefer `@pytest.mark.usefixtures`. Use named `pytest.param` cases to cover different inputs or outcomes without branching inside the test.

## GitHub Actions Workflows

- Validate an edited workflow with `actionlint` before submitting it.

## Good Practices

- Use four-space indentation, `snake_case` for functions and variables, `PascalCase` for classes and enums, and explicit `async`/`await` for network behavior. Add type hints to public async methods.
- Keep public API changes intentional. Use descriptive exception names such as `ClientNotConnectedError` and uppercase WebSocket state constants in `const.py`.
- Use direct dictionary access when validation guarantees the key exists. Keep `try` blocks limited to operations expected to raise the exceptions being handled.
- Keep comments short and explain non-obvious constraints or workarounds, not what the next line does. Avoid decorative divider comments.

## Documentation and Security

- For public API changes, update `README.md` examples and add coverage. Otherwise, do not edit the README or other documentation unless requested. Keep documentation edits narrowly scoped.
- Do not publish API keys, printer hostnames, or private network details. Use test fixtures and mocks for credentials. Remove sensitive information from logs or captures before sharing them.

## AI Policy

Follow the repository's [AI policy](AI_POLICY.md). Autonomous AI contributions are not accepted. A human must review, understand, and be able to explain every change before submission. Do not autonomously open issues or pull requests or post unreviewed comments. Do not use AI to generate answers to maintainers' questions; grammar and clarity edits to a human-written answer are allowed.
