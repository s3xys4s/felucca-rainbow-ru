#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Compare all measured DSP routines with a separately built pristine Rainbow.

The original tests/target_budget.txt predates Rainbow's current audio ISR.
Use the same compiler, SDK, flags and board for the two builds; do not supply
the localized image as its own reference. This is not a real-time hardware test.
"""
import json
import sys
from pathlib import Path
from target_budget import functions, cost

assert len(sys.argv) == 3, 'usage: ru_target_compare.py ORIGINAL.dis RUSSIAN.dis'
before, after = (Path(x).resolve() for x in sys.argv[1:])
assert before != after, 'reference must be a separate pristine build'
a = {n: cost(insns) for n, insns in functions(before).items() if insns}
b = {n: cost(insns) for n, insns in functions(after).items() if insns}
assert a and a == b, json.dumps({'original': a, 'Russian': b}, indent=2)
print('RU target: all %d DSP routines have identical instruction, loop, divide, call and weighted cost counts.' % len(a))
print('Audio ISR cost: %d in each; no DSP baseline was inferred from the Russian build.' % a['fm1_alnk0_irq']['cost'])
