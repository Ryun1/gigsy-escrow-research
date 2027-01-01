#!/bin/bash
echo "lets 1, control at 5110.88:"; ./m1.sh 9 5110.88 --lets 1 | cut -c1-420
echo "lets 1, under ours:"; ./m1.sh 9 5086.72 --lets 1
echo "base, lets 2:"; ./m1.sh 9 5086.72 --split 16 --part 1000/1000 | head -1; echo "base, lets 1:"; ./m1.sh 9 5086.72 --lets 1 --split 16 --part 1000/1000 | head -1
