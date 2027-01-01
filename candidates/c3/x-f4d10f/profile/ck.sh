#!/bin/bash
# ck.sh NAME FILE..   exact price (prof.py's engine) and wrong answers
cd "$(dirname "$0")/../../../.."; n=$1; shift; for f in "$@"; do .venv/bin/python candidates/c3/x-f4d10f/profile/prof.py $n $f 2>&1 | head -1 | cut -c1-110; lab/c3/moves.sh $n $f --check 2>&1 | tail -1 | cut -c1-200; done
