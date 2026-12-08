#!/usr/bin/env bash
set -euo pipefail

arch="$(dpkg --print-architecture)"
curl -fsSL "https://github.com/gemfury/cli/releases/download/v1.0.1/fury-cli_1.0.1_linux_${arch}.deb" -o /tmp/fury.deb
sudo apt-get install -y /tmp/fury.deb
rm -f /tmp/fury.deb

uv python install 3.14
uv sync --dev
