#!/bin/bash
# run.sh CPU_SECONDS ARGS..: one run of floor with a hard limit. A run that was cut off says so: no output is not a result.
s=$1; shift; ulimit -t "$s"; echo "== floor $*"; "$(dirname "$0")/target/release/floor" "$@" | cut -c1-420; r=${PIPESTATUS[0]}; [ "$r" = 0 ] && echo "   finished" || echo "   CUT OFF (exit $r): says nothing"
