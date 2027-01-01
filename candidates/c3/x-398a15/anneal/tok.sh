#!/bin/bash
# tok.sh OUT.tok FILE.src..: programs as tokens, one a line
O=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); shift; cd "$(dirname "$0")/../../../.." || exit 1
.venv/bin/python - "$O" "$@" <<'P'
import sys
sys.path[:0]=['lab/c3','lab/r2','lab']; import cases,uplc
open(sys.argv[1],'w').write(''.join(cases.tok(uplc.parse(open(f).read()))+'\n' for f in sys.argv[2:]))
P
