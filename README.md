# Pipeline demo

A small FastAPI app with a DevSecOps pipeline in GitHub Actions.

## Run locally (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m pytest
.venv\Scripts\python -m uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs.

## Pipeline checks

Runs on every pull request, on pushes to `main`, and every Monday.

| Job | Tool | Fails the build on |
|---|---|---|
| Lint and test | Ruff, pytest | Lint, formatting or test failures |
| Secret scan | Gitleaks | Any secret found in git history |
| Dependency scan | pip-audit | Any known vulnerability |
| Static analysis | Semgrep | Nothing yet (report only) |

Dependabot opens weekly update pull requests for Python packages and GitHub Actions.
