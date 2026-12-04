#!/usr/bin/env bash
# Build the pinned liboqs release into the single CI prefix /usr/local.
set -Eeuo pipefail
set -x

readonly LIBOQS_VERSION="${LIBOQS_VERSION:-0.16.0}"
readonly OQS_INSTALL_PATH="${OQS_INSTALL_PATH:-/usr/local}"
readonly OQS_ALGS_ENABLED="${OQS_ALGS_ENABLED:-STD}"

if [[ "$OQS_INSTALL_PATH" != "/usr/local" ]]; then
  echo "OQS_INSTALL_PATH must be /usr/local; got: $OQS_INSTALL_PATH" >&2
  exit 2
fi

if [[ -f /usr/local/lib/liboqs.so ]]; then
  echo "Found restored liboqs shared library in /usr/local; skipping rebuild."
  exit 0
fi

build_root="$(mktemp -d)"
trap 'rm -rf "$build_root"' EXIT

git clone --depth 1 --branch "$LIBOQS_VERSION" --single-branch \
  https://github.com/open-quantum-safe/liboqs.git "$build_root/liboqs"

cd "$build_root/liboqs"
cmake -S . -B build -GNinja \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_INSTALL_PREFIX=/usr/local \
  -DBUILD_SHARED_LIBS=ON \
  -DOQS_BUILD_ONLY_LIB=ON \
  -DOQS_ALGS_ENABLED="$OQS_ALGS_ENABLED"

cmake --build build -j"$(nproc)"
sudo cmake --install build
sudo ldconfig
ls -l /usr/local/lib/liboqs*
