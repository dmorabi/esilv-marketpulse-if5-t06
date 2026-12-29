#!/usr/bin/env bash
# Run the same checks as GitHub Actions
set -e
cd "$(dirname "$0")/.."
ruff check .
ruff format --check .
python -m pytest -q
