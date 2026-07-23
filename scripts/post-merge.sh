#!/bin/bash
set -e

# Idempotent post-merge setup: sync Python deps into the project venv.
if [ ! -x .venv/bin/python ]; then
  if command -v uv >/dev/null 2>&1; then
    uv venv .venv --allow-existing
  else
    python3 -m venv .venv
  fi
fi

if command -v uv >/dev/null 2>&1; then
  uv pip install --python .venv/bin/python -r requirements-app.txt
else
  .venv/bin/pip install -r requirements-app.txt
fi

echo "Post-merge setup complete."
