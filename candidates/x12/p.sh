#!/bin/sh
# p.sh FILE..: balance and price
cd /Users/xxxx/auto-research/gigsy-escrow-research && .venv/bin/python candidates/x12/fix.py "$@" && nice -n 15 .venv/bin/python lab/r2/price.py round2 "$@" | grep -v ^reference
