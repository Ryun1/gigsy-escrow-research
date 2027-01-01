#!/bin/bash
# lazy.sh NAME FILE.src [options]: run it through ../../x-398a15/slot.sh when it takes more than 10 s
cd "$(dirname "$0")/../../../.." || exit 1; D=candidates/c3/x-13b178/papers; mkdir -p $D/tok; T=$D/tok/$1-$(basename "$2" .src); grep -v '^#' "$2" > $T.src; N=$1; shift 2
.venv/bin/python lab/c3/cases.py tok $T.src > /dev/null && exec $D/${LAZY:-lazy-v4} lab/c3/work/$N.cases $T.tok "$@"
