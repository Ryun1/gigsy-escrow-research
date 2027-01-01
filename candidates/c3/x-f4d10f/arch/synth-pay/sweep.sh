#!/bin/bash
# sweep.sh [LIST=sweep.txt]: runs each line of the list that's not yet in sweep.log, one at a time through slot.sh (60 seconds of CPU at most each). Safe to stop and start again.
cd "$(dirname "$0")" || exit 1; touch sweep.log
while read -r l; do [ -z "$l" ] && continue; grep -qxF "## $l" sweep.log && continue
  o=$(../../slot.sh loopdp/run.sh 60 $l 2>/dev/null) || { [ $? = 75 ] && exit 75; }; printf '## %s\n%s\n' "$l" "$o" >> sweep.log; done < ${1:-sweep.txt}
