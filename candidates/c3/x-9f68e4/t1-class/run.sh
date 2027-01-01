#!/bin/bash
# run.sh LIST NAME ARGS..: one shape of a list (later arguments win over the list's own)
cd "$(dirname "$0")"; l=$(grep -h "^$2 " "$1"); shift 2; s=$(cut -d'|' -f2 <<<"$l"); s=${s# }; exec ${X:-core/target/release/core2} "${s% }" "$@" $(cut -d'|' -f3 <<<"$l")
