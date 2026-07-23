#!/bin/bash
set -e

echo "Installing dependencies..."
pip install --break-system-packages -r requirements.txt
echo "Build complete."
