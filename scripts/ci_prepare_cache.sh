#!/usr/bin/env bash
set -euo pipefail
sudo mkdir -p /usr/local/lib /usr/local/include/oqs /usr/local/lib/cmake/liboqs /usr/local/lib/pkgconfig
sudo chown "$USER":"$USER" /usr/local/lib
sudo chown -R "$USER":"$USER" /usr/local/include/oqs /usr/local/lib/cmake/liboqs /usr/local/lib/pkgconfig
