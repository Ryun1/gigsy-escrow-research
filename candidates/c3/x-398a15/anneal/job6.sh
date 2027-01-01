#!/bin/bash
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job6.sh"
export IN; ./blind.sh 300 escrow 10288.57 starts/esc-v4a.src starts/esc-l9.src; ./front.sh 190 escrow; echo done
