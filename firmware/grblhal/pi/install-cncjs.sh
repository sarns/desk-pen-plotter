#!/usr/bin/env bash
# Installs CNCjs on the Raspberry Pi in ~/cncjs, with its own Node.js. No root needed.
# Does NOT start or enable it, and does not touch the serial port or the jog UI.
set -euo pipefail

NODE=v24.24.0       # CNCjs 1.14.2 needs Node 24.22 or newer
CNCJS=1.14.2

[ "$(uname -m)" = aarch64 ] && [ "$(getconf LONG_BIT)" = 64 ] ||
    { echo "needs a 64-bit Raspberry Pi OS (no Node 24 for 32 bit)"; exit 1; }

here=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/cncjs && cd ~/cncjs
file=node-$NODE-linux-arm64.tar.xz
if [ "$(node/bin/node --version 2>/dev/null)" != "$NODE" ]; then
    curl -fsSLO "https://nodejs.org/dist/$NODE/$file"
    curl -fsSL "https://nodejs.org/dist/$NODE/SHASUMS256.txt" | grep " $file\$" | sha256sum -c -
    rm -rf node && mkdir node && tar xJf "$file" --strip-components=1 -C node
    rm "$file"
fi
PATH=$PWD/node/bin:$PATH npm install --no-audit --no-fund "cncjs@$CNCJS"
PATH=$PWD/node/bin:$PATH node node_modules/cncjs/bin/cncjs --version

mkdir -p ~/.config/systemd/user
cp "$here/cncjs.service" ~/.config/systemd/user/
systemctl --user daemon-reload
echo "installed, not started. After flashing grblHAL: systemctl --user start cncjs"
