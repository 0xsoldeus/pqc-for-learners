#!/usr/bin/env bash
set -euo pipefail
mkdir -p artifacts
log=artifacts/notebook-tests.log
set +e
python -m pytest -q tests/test_notebooks.py --junitxml=artifacts/junit-notebooks.xml 2>&1 | tee "\${log}"
status=\${PIPESTATUS[0]}
set -e
if [[ "\${status}" -ne 0 ]]; then
  { echo "### Notebook execution failure (last 120 log lines)"; tail -n 120 "\${log}"; } >> "\${GITHUB_STEP_SUMMARY}"
  exit "\${status}"
fi
