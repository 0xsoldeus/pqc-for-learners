#!/usr/bin/env bash
set -euo pipefail
mkdir -p artifacts
log=artifacts/mlkem-math.log
set +e
python 02-key-encapsulation/mlkem_math.py 2>&1 | tee "\${log}"
status=\${PIPESTATUS[0]}
set -e
if [[ "\${status}" -ne 0 ]]; then
  { echo "### ML-KEM arithmetic self-test failure"; tail -n 100 "\${log}"; } >> "\${GITHUB_STEP_SUMMARY}"
  exit "\${status}"
fi
