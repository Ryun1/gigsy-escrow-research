#!/bin/bash
# moves.sh LEVEL FILE.src [SECS=40] [WIDTH=40] [OPTIONS]: restructures a whole program (shares, inlines, moves work out of loops, merges, reorders..), several steps deep, keeping dearer steps on the way.
# Every find ("  FOUND PRICE BITS bits: SRC") is right on all the judge's transactions in lab/c3/work/LEVEL.cases; still run any.sh on it. A start that's wrong somewhere gets repaired if it can be.
# Options: --seed N (another random part), --slack 110 (how much dearer than the best a step may be), --calm 3 (levels without a gain before it begins again, wider), --same 4, --loose 24 (nearly right programs kept). moves.sh LEVEL FILE.src --check: price and wrong answers only.
cd "$(dirname "$0")/../.." || exit 1; L=$1; F=$2; shift 2; W=lab/c3/work; D=$W/$L.json; C=$W/$L.cases; B=lab/c3/moves/target/release/moves; A=()
[[ $1 =~ ^[0-9]+$ ]] && { A+=(--secs "$1"); shift; }; [[ $1 =~ ^[0-9]+$ ]] && { A+=(--width "$1"); shift; }
[ -s "$D" ] || node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs lab/c3/judge.mjs "$L" dump 3000 "$D" >&2 || exit 1
[ -s "$C" ] && [ "$C" -nt "$D" ] && [ "$C" -nt lab/c3/c3.py ] || .venv/bin/python lab/c3/cases.py cases "$D" "$C" >&2 || exit 1
[ -x "$B" ] || (cd lab/c3/moves && cargo build --release -q) || exit 1
T=$(mktemp -d /tmp/moves.XXXXXX); cp "$F" "$T/p.src"; .venv/bin/python lab/c3/cases.py tok "$T/p.src" || exit 1
exec nice -n 10 "$B" "$C" "$T/p.tok" "${A[@]}" "$@"
