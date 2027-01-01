#!/bin/bash
# run.sh NAME UNDER SECS ARGS..: one template of t/ (run it through ../../x-398a15/slot.sh when it takes over 10 seconds)
cd "$(dirname "$0")"; n=$1; u=$2; s=$3; shift 3; echo "== $n under $u, $s s $*"; exec ${X:-./target/release/typed} t/$n.t --under $u --secs $s "$@"
