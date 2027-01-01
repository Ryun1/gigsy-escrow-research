#!/bin/bash
# ps.sh FILE.src..: name | price, bits | wrong | steps of the scored runs
cd "$(dirname "$0")"; ./p.sh "$@"; ../../../../.venv/bin/python steps.py "$@"
