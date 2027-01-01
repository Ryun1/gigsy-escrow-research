#!/bin/bash
# turn.sh LIST LOG TOOL: one turn in a slot, 290 seconds at most: the lines of LIST not yet in LOG, one after another. A line cut off by the end of the turn isn't logged unless it had the whole turn (then: CUT OFF).
SECONDS=0; n=0
while read -r l <&3; do [ -z "$l" ] && continue; grep -qxF "## $l" "$2" && continue; [ -e stop ] && exit 3; left=$((285-SECONDS)); [ $n -gt 0 ] && [ $left -lt 100 ] && exit 0
  o=$("$3/run.sh" $left $l 2>/dev/null); if grep -q "CUT OFF" <<<"$o" && [ $n -gt 0 ]; then exit 0; fi; printf '## %s\n%s\n' "$l" "$o" >> "$2"; n=$((n+1)); done 3< "$1"
