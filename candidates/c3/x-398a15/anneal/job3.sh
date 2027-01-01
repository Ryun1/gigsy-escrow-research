#!/bin/bash
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job3.sh"
export IN; TAG=near ./blind.sh 500 escrow 10288.57 starts/esc-s8.src starts/esc-pick3n.src; echo done
