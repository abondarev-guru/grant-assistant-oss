# Contributing to grant-assistant-oss

Thank you for considering a contribution. This project is built **with and for** the nonprofit sector — and that includes contributors who are not engineers.

## Ways to contribute

### 1. Add a donor template (no coding required)

Donor adapters are the most valuable asset in the project. If you have written or reviewed applications for a public funder, you can add an adapter:

1. Open an issue using the **Donor template request** template.
2. Share publicly available links to the funder's guidance and evaluation rubric.
3. We will pair you with a maintainer to translate the guidance into a YAML adapter.

### 2. Pilot the tool with your organisation

If you are a nonprofit or social enterprise:

- Try `grant-assistant draft` on a real (non-confidential) brief.
- Open a feedback issue describing what was useful, what was wrong, and what you would change.
- We will not ask you to upload sensitive content — feedback on structure and tone is enough.

### 3. Code contributions

1. Fork the repository.
2. Create a branch from `main` (`feature/short-description`).
3. Run the smoke tests: `pytest tests/`.
4. Open a PR referencing the issue you are addressing.
5. PRs are reviewed by at least one maintainer; we aim for a first response within 5 working days.

## Style

- Python 3.10+, type hints encouraged, formatted with `ruff format`.
- Public functions and classes have docstrings.
- New features ship with at least one smoke test.
- Commit messages: imperative mood, present tense (`Add USAID DRG adapter`, not `Added`).

## Code of conduct

Be kind. Assume good faith. The project exists to serve mission-driven organisations; behave like the people we are trying to help.

See [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) for the long version.
