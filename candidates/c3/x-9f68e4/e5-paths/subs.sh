#!/bin/sh
# subs.sh SECS LINES [args]: every control's states searched again, a summary each
cd "$(dirname "$0")"; S=$1; H=$2; shift 2; T=${TMPDIR:-/tmp}
for f in ${N:-best-10289 early-w s8-named s8h pick3-named pick3 pick2 a1 m5 m2 skelA}; do echo "== $f"; ./engine/target/release/paths --sub known/$f.src --upto 9000 --secs $S "$@" --hist 2>&1 | cut -c1-230 > "$T/sub-$f.txt"; grep -E "^ +ok" "$T/sub-$f.txt" | tail -1; grep -v "^   ok" "$T/sub-$f.txt" | grep -v "^known" | head -$H; done
