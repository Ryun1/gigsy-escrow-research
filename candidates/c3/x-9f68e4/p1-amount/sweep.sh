#!/bin/bash
# sweep.sh LIST LOG TOOL: every line of LIST through turn.sh, a turn at a time through slot.sh. Safe to stop (touch stop) and start again.
cd "$(dirname "$0")" || exit 1; touch "$2"
left() { while read -r l; do [ -n "$l" ] && ! grep -qxF "## $l" "$2" && return 0; done < "$1"; return 1; }
while left "$1" "$2"; do [ -e stop ] && exit 3; ../slot.sh ./turn.sh "$1" "$2" "$3" || { r=$?; [ $r = 75 ] && exit 75; [ $r = 3 ] && exit 3; }; done
