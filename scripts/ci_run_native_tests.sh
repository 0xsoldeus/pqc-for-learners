#!/usr/bin/env bash
set -euo pipefail
mkdir -p artifacts
log=artifacts/native-tests.log
set +e
python -m pytest -q tests/test_timing_analysis.py tests/test_hybrid_kex.py tests/test_signature_envelope.py --junitxml=artifacts/junit-native.xml 2>&1 | tee "\${log}"
status=\${PIPESTATUS[0]}
set -e
if [[ "\${status}" -ne 0 ]]; then
  { echo "### Native test failure (last 100 log lines)"; tail -n 100 "\${log}"; } >> "\${GITHUB_STEP_SUMMARY}"
  exit "\${status}"
fi
