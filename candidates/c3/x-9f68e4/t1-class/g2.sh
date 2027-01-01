#!/bin/bash
export X=core/p13; while read -r a; do echo "[$a]"; ./gauge.sh nN.txt NS-kgym-h10 $a; ./gauge.sh nN.txt NS-kgy-h10 $a; ./gauge.sh nF.txt FS-sxnym $a;  done <<'L'
--lets 1 --lits 1
--lets 2
--lets 2 --lits 1
--lets 1 --lits 2
L
