#!/bin/sh
cd /Users/xxxx/auto-research/gigsy-escrow-research
for f in "$@"; do python3 candidates/r2-cross/bal.py candidates/r2-cross/$f.src && .venv/bin/python lab/r2/check.py round2 candidates/r2-cross/$f.src | grep -v "quick test only"| cut -c1-400; done
