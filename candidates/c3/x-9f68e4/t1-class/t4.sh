#!/bin/bash
while read -r a; do echo "$a: $(./run.sh n1.txt K-g02r-h10r --under 5086.72 --secs 3 $a | cut -c1-160 | tr '\n' ' ')"; done <<'L'

--ahead 3
--ahead 8
--ahead 20
--ahead 20 --aref 6
--bc --ahead 8
L
