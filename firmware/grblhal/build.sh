#!/usr/bin/env bash
# Builds grblHAL for the plotter: ./build.sh [work folder]   (default: ~/.cache/plotter-grblhal)
# Needs git, cmake, ninja and the ARM compiler:
#   sudo apt install git cmake ninja-build python3 gcc-arm-none-eabi libnewlib-arm-none-eabi libstdc++-arm-none-eabi-newlib
# Result: desk-pen-plotter-grblhal.uf2 in the work folder.
set -euo pipefail

GRBLHAL=649e7a33d84aa64ce32069ccc81ae574ffa3809a    # github.com/grblHAL/RP2040, 2026-12-21
SDK=2.1.1                                           # Pico SDK, the version grblHAL uses

here=$(cd "$(dirname "$0")" && pwd)
work=${1:-$HOME/.cache/plotter-grblhal}
mkdir -p "$work"
cd "$work"

[ -d pico-sdk ] || git clone -q --depth 1 -b "$SDK" https://github.com/raspberrypi/pico-sdk
git -C pico-sdk submodule update -q --init --depth 1
[ -d RP2040 ] || git clone -q https://github.com/grblHAL/RP2040
git -C RP2040 checkout -q -f "$GRBLHAL"
git -C RP2040 submodule update -q --init --recursive
git -C RP2040 apply "$here/board-map.patch"

export PICO_SDK_PATH="$work/pico-sdk"
export CXXFLAGS="-include cstdint ${CXXFLAGS:-}"    # new host GCC: the SDK's pioasm lacks this include
rm -rf build
cmake -S RP2040 -B build -G Ninja -DPICO_BOARD=pico -DCMAKE_BUILD_TYPE=Release \
      -DCMAKE_PROJECT_INCLUDE="$here/machine.cmake"
ninja -C build
cp build/grblHAL.uf2 desk-pen-plotter-grblhal.uf2
echo "$work/desk-pen-plotter-grblhal.uf2"
