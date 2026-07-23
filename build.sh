#!/bin/bash
set -e

export HF_HOME="$PWD/.hf_cache"

echo "Pre-downloading model from HuggingFace Hub..."
.venv/bin/python -c "import model_setup; print('Model ready at', model_setup.paths['deepfake_detector.keras'])"

echo "Build complete."
