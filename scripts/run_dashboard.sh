#!/usr/bin/env bash
# Start the dashboard on http://127.0.0.1:8050
set -e
cd "$(dirname "$0")/.."
python -m src.app.dashboard
