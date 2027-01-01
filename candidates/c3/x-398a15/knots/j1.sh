#!/bin/bash
cd "$(dirname "$0")/enum" && { [ knots3 -nt knots.rs ] || rustc -O -C target-cpu=native -A warnings knots.rs -o knots3 || exit 1; }
cd .. && python3 turn.py 330 >> out/turns.log 2>&1
