#!/bin/bash
# controls.sh: three older programs, same settings; each must reach the known later step (the pick) by itself. Logs in control/.
D="$(cd "$(dirname "$0")" && pwd)"; C=$D/../..; mkdir -p $D/control
while read -r n f; do "$D/../slot.sh" "$D/mend.sh" "$n" "$C/$f" --guard --secs 200 --w 33 --each 1.5 -v > "$D/control/$n-$(basename "$f" .src).log" 2>&1; done <<L
swap swap/best-6321.src
shop shop/best-5990.src
counter counter/best-7905.src
counter counter/best-7937.src
L
