#!/usr/bin/env bash
set -euo pipefail
shellcheck scripts/*.sh
docker run --rm -v "$PWD:/repo" -w /repo rhysd/actionlint:1.7.12 .github/workflows/*.yml
