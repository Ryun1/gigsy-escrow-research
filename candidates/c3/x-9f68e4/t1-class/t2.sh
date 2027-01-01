#!/bin/bash
./run.sh n59.txt K-g01r-h01r --under 5086 --secs 9 --hist --peek 230007 | sed 's/(\\ y2 (\\ y3 (\\ y4 \[(\\ y5 \[(case SIGNERS y5) y5\])/G/; s/\[#unBData y2\] \[#unBData y6\]/../;s/#equalsByteString//' | cut -c1-280
