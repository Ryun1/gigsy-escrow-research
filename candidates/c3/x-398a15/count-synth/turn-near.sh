#!/bin/bash
# turn.sh: works through jobs-near.txt (NAME ARGS.. a line) for one turn of 520 seconds in a slot; a job whose log ends in "finished" is skipped
cd "$(dirname "$0")"; mkdir -p runs3; T=$SECONDS
while read -r n a; do [ -z "$n" ] || [[ $n == \#* ]] && continue; L=runs3/$n.log; grep -q "^finished" "$L" 2>/dev/null && continue
  left=$((520 - SECONDS + T)); [ $left -lt 20 ] && exit 0
  { echo "== $n: $a"; date; ./${BIN:-./synth-v3} $a --step 1000 --secs $left --hist; echo "exit $?"; date; } > "$L.new" 2>&1; mv "$L.new" "$L"
  if grep -q "^exit 0" "$L" && grep -q "^bound" "$L" && ! grep -q "OVER THE LIMIT" "$L"; then echo finished >> "$L"
  elif [ $left -gt 480 ]; then mv "$L" "runs3/$n.toolong.log"; echo "finished: NOT COMPLETE, too long for one turn" > "$L"; fi
done < jobs-near.txt; touch runs3/neardone
