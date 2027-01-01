#!/bin/bash
# all.sh JOBS: every line "NAME UNDER ARGS.." to the end, one after another, each in its own slot; a line that is finished already is passed over at once
cd "$(dirname "$0")"; while read -r n u a; do [ -z "$n" ] && continue; grep -qx E "state/$n-$u.s" 2>/dev/null && continue; ../../x-398a15/slot.sh ./long.sh $n $u $a < /dev/null || echo "!! $n $u stopped with $?" >> long.log; done < "$1"; echo "ALL DONE" >> long.log
