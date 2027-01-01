#!/bin/bash
# mend.sh NAME FILE.src [options]: runs mend on a program with that contract's transactions; run it through ../slot.sh
cd "$(dirname "$0")/../../../.." || exit 1; D=candidates/c3/x-9f68e4/r1-superopt; N=$1; F=$2; shift 2; T=$D/tok/$N-$(basename "$F" .src); mkdir -p $D/tok; cp "$F" "$T.src"
.venv/bin/python lab/c3/cases.py tok "$T.src" && exec $D/mend/${MEND:-mend-v1} lab/c3/work/$N.cases "$T.tok" "$@"
