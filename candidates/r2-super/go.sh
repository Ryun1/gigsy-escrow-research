#!/bin/zsh
# go.sh TAG HH:MM TEMP WILD SEED : one search round over exact.tok
END=$(date -j -u -f "%Y-%m-%d %H:%M" "2026-12-28 $2" +%s)
exec ./target/release/superopt search exact.tok $END 4 $3 $4 $5 $1 > $1.log 2>&1
