#!/bin/bash
# c.sh NAME..: writes and checks layouts from v.py
cd "$(dirname "$0")"; ../../../../.venv/bin/python v.py; for n in "$@"; do printf "$n "; ../../../../lab/c3/moves.sh counter "$PWD/$n.src" --check; done
