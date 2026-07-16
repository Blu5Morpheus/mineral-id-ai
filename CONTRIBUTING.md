# Contributing

This is a research repository under active development. Contributions,
issues, and questions are welcome.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Before opening a PR

```bash
ruff check .     # lint
black .          # format
pytest -q        # tests
```

## Scope note

Modules that raise `NotImplementedError` mark research surfaces that are
intentionally unsettled — see the roadmap and open questions in the README
before building on them. If you implement one, please include a validation
test against a known result rather than an implementation alone.
