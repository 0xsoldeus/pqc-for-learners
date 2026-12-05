#!/usr/bin/env bash
# Build pinned liboqs into the one supported CI prefix: /usr/local.
set -Eeuo pipefail
set -x

readonly LIBOQS_VERSION="${LIBOQS_VERSION:-0.16.0}"
readonly OQS_INSTALL_PATH="${OQS_INSTALL_PATH:-/usr/local}"
readonly OQS_ALGS_ENABLED="${OQS_ALGS_ENABLED:-STD}"

if [[ "$OQS_INSTALL_PATH" != "/usr/local" ]]; then
  printf 'OQS_INSTALL_PATH must be /usr/local (received %s)\n' "$OQS_INSTALL_PATH" >&2
  exit 2
fi

if [[ -f /usr/local/lib/liboqs.so && -f /usr/local/include/oqs/oqs.h ]]; then
  echo "Native liboqs cache contents found in /usr/local."
  sudo ldconfig
  ls -l /usr/local/lib/liboqs*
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
