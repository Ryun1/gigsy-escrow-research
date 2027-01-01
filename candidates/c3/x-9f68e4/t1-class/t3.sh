#!/bin/bash
for n in K-g01r-h01r K-g10r-h11r; do for a in "" "--ahead 3" "--ahead 8" "--ahead 20" "--ahead 60" "--ahead 20 --aref 6" "--bc --ahead 20"; do echo "$n $a: $(./run.sh n1.txt $n --under 5086.72 --secs 15 $a | cut -c1-160 | tr '\n' ' ')"; done; done
