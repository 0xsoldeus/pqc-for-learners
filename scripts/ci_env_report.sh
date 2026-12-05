#!/usr/bin/env bash
set -euo pipefail
mkdir -p artifacts
python scripts/env_report.py --output artifacts/mechanisms.json
