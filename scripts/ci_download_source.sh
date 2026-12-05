#!/usr/bin/env bash
set -euo pipefail
curl --fail --location --retry 3 "https://api.github.com/repos/\${GITHUB_REPOSITORY}/tarball/\${GITHUB_SHA}" --output source.tar.gz
tar -xzf source.tar.gz --strip-components=1
rm source.tar.gz
