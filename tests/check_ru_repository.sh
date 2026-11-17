#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# No MIDI device is opened by these checks.
set -eu
cd "$(dirname "$0")/.."
export KID_LANG=ru
python3 tools/check_ru_release.py
python3 -c 'import sys; sys.path.insert(0, "tools"); import build; build.generate()'
python3 tools/gen_kid_lang.py ru build/gen/kid_lang.c
mkdir -p build/host
cc -O1 -w -Ibuild/gen -Ifirmware/src -o build/host/ru_test tests/ru_test.c -lm
build/host/ru_test
