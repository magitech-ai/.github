# magitech-ai/.github

**New here? Read the [agents-home README](https://github.com/magitech-ai/agents-home#readme).**
It is the entry point for the agent home, skills, knowledge bundles, evidence
and audit records. (Private repo; Magitech members only.)

Org-wide defaults for the magitech-ai organization. GitHub treats this
specially named repository as the source of shared files for every repository
in the org that does not have its own copy.

## What lives here

- `.github/workflows/python-ci.yml` — reusable Python CI workflow
  (checkout → setup-uv → install → lint → test → re-check coverage at 100%
  by default). Called from a repo's own `ci.yml`.
- `pull_request_template.md` — default PR template for all org repos.
- `.github/ISSUE_TEMPLATE/` — default bug report, feature request, and
  issue config for all org repos.
- `SECURITY.md` — default security policy (private vulnerability reporting).
- `CONTRIBUTING.md` — default contributor guide.
- `brand/` — Magitech **Spark** brand kit (`BRAND-GUIDELINES.md`, interactive `brand-book.html`, vector/raster `logos/`, `tokens/`, `collateral/`).

## How a repo opts in

CI: add a thin `.github/workflows/ci.yml` that calls the shared workflow:

```yaml
name: CI

permissions:
  contents: read

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    name: Test & Lint
    uses: magitech-ai/.github/.github/workflows/python-ci.yml@main
    with:
      python-version: "3.12"
```

Repos with sibling checkouts (a `path` dependency on another org repo) pass
`checkout-path`, `working-directory`, and `pre-commands` that clone the
sibling, e.g. `git clone --depth 1 https://github.com/magitech-ai/anima.git anima`.

Dependabot: per-repo only — each repo carries its own
`.github/dependabot.yml` (uv ecosystem, daily). It cannot come from this repo.

## How a repo overrides

Any file a repo carries itself shadows the org default: its own
`pull_request_template.md`, `SECURITY.md`, `CONTRIBUTING.md`, or issue
templates win over these. The shared workflow is opt-in per repo; nothing is
forced on a repo that does not call it.

## Coverage floor

Python repos that opt into the shared workflow get a **100% coverage floor by
default**: `enforce-coverage` defaults to true, `coverage-floor` to 100, and the
`Enforce coverage floor` step runs `coverage report --fail-under=100` after
tests. That re-check is independent of pytest's own `addopts`, so a repo whose
pytest config loses the floor still fails CI. Branch coverage is measured when
the repo's test config enables `--cov-branch`; the workflow checks whatever the
test step produced.

This is opt-in, not org-wide. A repo may override `coverage-floor`, set
`enforce-coverage: false`, or use its own CI; non-Python repos have no such
floor. Check the calling repo's `ci.yml` and `pyproject.toml` for its actual
floor rather than assuming 100% across the organization.

## Not in this repo

- No publish/release workflows: no magitech-ai repo is on PyPI yet. They
  belong here as reusable workflows when the first repo publishes.
- No `dependabot.yml`: per-repo only (see above).
- No scorecard or other repo-specific jobs.
