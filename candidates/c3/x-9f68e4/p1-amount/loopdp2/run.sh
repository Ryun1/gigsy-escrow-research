#!/bin/bash
# run.sh CPU_SECONDS ARGS..: one run of floor with a hard limit. A run that was cut off says so: no output is not a result.
s=$1; shift; ulimit -t "$s"; echo "== loopdp2 $*"; "$(dirname "$0")/target/release/loopdp2" "$@" | cut -c1-1200; r=${PIPESTATUS[0]}; [ "$r" = 0 ] && echo "   finished" || echo "   CUT OFF (exit $r): says nothing"
