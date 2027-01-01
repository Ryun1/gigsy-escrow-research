#!/bin/bash
# sweep.sh LIST LOG [PARTS=8] [ARGS..]: runs every line of LIST (made by shapes.py) that LOG doesn't have yet, one at a time through slot.sh, 50 seconds each; a line that's cut off is done again in PARTS parts (0: only noted as cut off; cut.sh makes a list of those). Safe to stop and start again.
cd "$(dirname "$0")" || exit 1; L=$1; O=$2; P=${3:-8}; shift 3; touch "$O"
run() { ../../slot.sh core/core2-v3 "$@" --secs 50 --show 3 | cut -c1-700; [ "${PIPESTATUS[0]}" = 75 ] && return 75; return 0; }
while IFS='|' read -r n s o; do n=${n% }; grep -qF "## $n $*" "$O" && continue; s=${s# }; s=${s% }; r=$(run "$s" $o "$@") || exit 75
  if [ "$P" -gt 0 ] && grep -q 'CUT OFF' <<<"$r"; then r=""; for i in $(seq 0 $((P - 1))); do q=$(run "$s" $o "$@" --split 14 --part "$i/$P") || exit 75; r+="part $i/$P: $q"$'\n'; done; fi
  printf '## %s %s\n%s\n' "$n" "$*" "$r" >> "$O"; done < "$L"
