#!/bin/bash
cd "$(dirname "$0")/enum" && rustc -O -C target-cpu=native -A warnings knots-h.rs -o knots-h || exit 1
cd .. && python3 helpers.py 470 > out/helpers.log 2>&1
