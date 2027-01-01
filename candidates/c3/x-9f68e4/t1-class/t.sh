#!/bin/bash
for n in K-g01r-h01r K-g02r-h10r K-g10r-h11r; do for a in "" "--bc"; do echo "$n $a: $(./run.sh n1.txt $n --under 5086.72 --secs 20 $a | cut -c1-200 | tr '\n' ' ')"; done; done
