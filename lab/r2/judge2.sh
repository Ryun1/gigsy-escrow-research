#!/bin/sh
# lab/r2/judge2.sh FILE.src.. [--random N]: compile each .src to a .hex beside it, then ask Round 2's own judge. Run from the repo root.
F=""; for f in "$@"; do case $f in *.src) .venv/bin/python lab/r2/tohex.py "$f" || exit 1; F="$F ${f%.src}.hex";; *) F="$F $f";; esac; done
exec node lab/r2/official.mjs $F
