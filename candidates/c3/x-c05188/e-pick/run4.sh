#!/bin/bash
# every row alone, and the best twenty of each start, on all stored cases
cd "$(dirname "$0")"; P=../../../../.venv/bin/python; $P rows.py 0 1 > rows.txt 2>&1
cd ../../../..; for n in d6 two; do candidates/c3/tools-b87ff1/check.sh escrow candidates/c3/x-c05188/e-pick/built/$n-*.src > candidates/c3/x-c05188/e-pick/check-$n.txt 2>&1; done
