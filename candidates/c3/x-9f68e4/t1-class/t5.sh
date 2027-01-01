#!/bin/bash
# the old way against spends side by side, on a shape that finishes in 3 seconds
while read -r a; do echo "$a: $(./run.sh n1.txt K-g02r-h10r --under 5086.72 --secs 4 $a | cut -c1-160 | tr '\n' ' ')"; done <<'L'

--par 4
--par 8 --aref 6
L
