---
name: Deployment Python environment
description: Why deployments failed and how the Python env must be set up for publishing
---

- The workspace `.venv` is NOT copied into the deployment image — the run command can never rely on a dev-created venv existing in production. It must be recreated in the deployment build step.
- Without a Python module in `.replit` (`modules = [...]`), the deployment build/runtime has NO `python3`, `pip`, or `uv` on PATH at all. Installing `python-base-3.13` fixed this.
- `installLanguagePackages` (pip against Nix python) fails with externally-managed-environment; use a venv (`uv venv` or `python3 -m venv` + venv pip) instead.
- A `requirements.txt` at the repo root triggers an automatic `pip install -r requirements.txt` step during deployment builds, which fails against Nix python (externally-managed) before any custom build command runs. The deps file was renamed (`requirements-app.txt`) so only build.sh installs packages.
- **How to apply:** build.sh creates `.venv` (uv if present, else python3 -m venv) from requirements.txt, then pre-downloads the ~160MB HF model with `HF_HOME=$PWD/.hf_cache` so cold starts pass health checks. Run command: `.venv/bin/python app.py` with the same HF_HOME.
