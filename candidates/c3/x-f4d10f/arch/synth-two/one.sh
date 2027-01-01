#!/bin/bash
# one.sh BIN LIST NAME ARGS..: one line of a list of shapes
cd "$(dirname "$0")"; X=$1; l=$(grep "^$3 " "$2"); shift 3; s=$(cut -d'|' -f2 <<<"$l"); s=${s# }; $X "${s% }" $(cut -d'|' -f3 <<<"$l") "$@"
