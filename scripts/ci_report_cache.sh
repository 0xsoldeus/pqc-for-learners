#!/usr/bin/env bash
set -euo pipefail
key="\${RUNNER_OS}-\${RUNNER_ARCH}-ubuntu-24.04-liboqs-\${LIBOQS_VERSION}-\${OQS_ALGS_ENABLED}-liboqs-python-\${LIBOQS_PYTHON_VERSION}-\${LIBOQS_BUILD_HASH}-v1"
if [[ "\${CACHE_HIT}" == "true" ]]; then echo "Cache restored from key: \${key}"; else echo "Cache not found for input keys: \${key}"; fi
