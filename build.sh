#!/bin/bash
set -e

export HF_HOME="$PWD/.hf_cache"

echo "Creating virtual environment..."
if command -v uv >/dev/null 2>&1; then
  uv venv .venv --allow-existing
  echo "Installing dependencies with uv..."
  uv pip install --python .venv/bin/python -r requirements-app.txt
else
  python3 -m venv .venv
  echo "Installing dependencies with pip..."
  .venv/bin/pip install -r requirements-app.txt
fi

echo "Pre-downloading model from HuggingFace Hub..."
if ! .venv/bin/python -c "import model_setup; print('Model ready at', model_setup.paths['deepfake_detector.keras'])"; then
  echo "WARNING: model pre-download failed; the app will download it on first start instead."
fi

echo "Build complete."
