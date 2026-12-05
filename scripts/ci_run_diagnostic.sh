#!/usr/bin/env bash
set -euo pipefail
diag="\${RUNNER_TEMP}/diag.json"
python scripts/diagnose_malformed_ct.py > "\${diag}"
cat "\${diag}"
{
  echo '### Malformed-ciphertext diagnostic'
  echo '~~~json'
  cat "\${diag}"
  echo '~~~'
} >> "\${GITHUB_STEP_SUMMARY}"
