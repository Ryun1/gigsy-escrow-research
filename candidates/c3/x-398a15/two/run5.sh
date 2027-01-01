#!/bin/bash
# run5.sh: what's left, one at a time through slot.sh: checks of the nearest layouts, five searches, three runs of moves.sh
cd "$(dirname "$0")"; R=$(cd ../../../..; pwd); W=candidates/c3/x-398a15/two; cd "$R"
$W/../slot.sh bash -c "for f in j-once o-sig j-stack maj-rest; do .venv/bin/python lab/r2/tohex.py $W/\$f.src >/dev/null; .venv/bin/python candidates/c3/w-0d26ba-orch/batch.py two-of-three $W/\$f.hex | grep -v '^--\|theirs (' | cut -c1-300; done; node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs candidates/c3/w-0d26ba-orch/people.mjs two-of-three $W/j-once.hex" > $W/log/checks.txt 2>&1
cd $W; sed -n '/^G=/,/^T=/p' run2.sh > log/head.sh; . log/head.sh; r(){ grep -q finished log/$1.txt 2>/dev/null || ./s.sh "$@"; }
for n in j-end2 j-endb uc-hitmiss2 one-w2 uc-all; do T=120; eval "$(grep "^r $n " run2.sh)"; done
for f in j-once h-test j-dummy; do ../slot.sh ../../../../lab/c3/moves.sh two-of-three $f.src 90 > log/moves-$f.txt 2>&1; done
echo ALLDONE
