#!/bin/sh
# go.sh V TAG SECONDS [SEED] [TEMP] [WILD]: one Rust search round over V/seeds.tok (V like r2fix-e/so-EA), 3 threads. The clock starts after the cases load.
cd "$(dirname "$0")/../$1" || exit 1
SR=${SR:-1} ../../r2fix-a/rs/target/release/superopt search seeds.tok $(( $(date +%s) + $3 )) 3 ${5:-14} ${6:-0.3} ${4:-1} $2 > $2.log 2>&1
grep NEW $2.log | tail -1; tail -1 $2.log | cut -c1-200
