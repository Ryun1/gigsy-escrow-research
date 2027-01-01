#!/bin/bash
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job7.sh"
export IN; TAG=l10 ./blind.sh 400 escrow 10288.57 starts/esc-l10.src starts/esc-a11.src; echo done
