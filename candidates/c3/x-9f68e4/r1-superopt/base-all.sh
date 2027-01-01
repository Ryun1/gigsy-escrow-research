#!/bin/bash
# base-all.sh: lab/c3/moves.sh for 60 s from each control's start
D="$(cd "$(dirname "$0")" && pwd)"; C=$D/../..
while read -r n f; do "$D/../slot.sh" "$D/base.sh" "$n" "$C/$f" 60; done <<L
swap swap/best-6321.src
shop shop/best-5990.src
counter counter/best-7905.src
L
