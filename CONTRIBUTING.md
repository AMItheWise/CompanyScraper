# Contributing

Thanks for your interest in improving CompanyScraper.

## Development Setup
1. Create and activate a virtual environment.
2. Install dependencies.
3. Install the package in editable mode.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -3 -m pip install --upgrade pip
py -3 -m pip install -r requirements-dev.txt
py -3 -m pip install -e .
```

## Quality Gate
Before opening a pull request, run:

```powershell
py -3 -m pytest -q
py -3 -m ruff check .
py -3 -m mypy src
```

## Pull Request Guidelines
- Keep changes focused and small.
- Add tests for behavioral changes.
- Update `README.md` when usage or architecture changes.
- Use clear commit messages that explain intent.