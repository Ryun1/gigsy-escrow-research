#!/bin/bash
# refill.sh LEVEL FILE.src [OPTIONS]: takes each part of a program out and tries every replacement of the same size or less, against 3,000 of the judge's transactions. Finds go to candidates/c3/LEVEL/found/.
# Options: --lo 12 --hi 48 (size of the parts, in bits), --kept 1 (keep one inner piece), --secs 20 (each part), --total 800 (all), --slack 8 (let it grow), --with sha2_256,sndPair (builtins the program doesn't use yet), --more.
# A find has only passed those 3,000: run any.sh on it.
cd "$(dirname "$0")/../.." || exit 1; L=$1; F=$2; shift 2; W=lab/c3/work; D=$W/$L.json; C=$W/$L.cases
[ -s "$D" ] || node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs lab/c3/judge.mjs "$L" dump 3000 "$D" || exit 1
[ -s "$C" ] && [ "$C" -nt "$D" ] && [ "$C" -nt lab/c3/c3.py ] || .venv/bin/python lab/c3/cases.py cases "$D" "$C" || exit 1
.venv/bin/python lab/c3/cases.py tok "$F" || exit 1; O=candidates/c3/$L; mkdir -p "$O/found"; T=$PWD/${F%.src}.tok; [[ $F = /* ]] && T=${F%.src}.tok
cd "$O" && exec nice -n 10 "$OLDPWD/lab/c3/refill/target/release/refill" "$OLDPWD/$C" "$T" "$@"
