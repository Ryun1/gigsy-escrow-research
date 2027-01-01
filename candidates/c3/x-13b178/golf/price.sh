#!/bin/bash
# price.sh FILE.src ..  price, bits, steps, wrong answers (398a15's p.py)
cd "$(dirname "$0")"; nice -n 10 /Users/xxxx/auto-research/gigsy-escrow-research/.venv/bin/python ../../x-398a15/two5/p.py "$@"
