#!/bin/bash
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job4.sh"
export IN; ./blind.sh 250 counter 7720.39 ../count-synth/found/e7746-tail-returned.src ../count-two/k2.src ../count-hand/s1.src; ./front.sh 240 counter; echo done
