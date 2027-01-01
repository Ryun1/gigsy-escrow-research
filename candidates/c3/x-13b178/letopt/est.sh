#!/bin/bash
# est.sh NAME FILE K: how far the estimate is from the real price, form by form
F=/private/tmp/claude-501/s/297052254628/scratchpad/est.$1.txt
EST=1 perl -e 'alarm shift; exec @ARGV' 9 nice $(dirname $0)/run.sh $1 candidates/c3/$2.src --only-full --k $3 --forms 1 --slack 9000 --show 0 --top 200 2>&1 | grep '^est' > $F; echo "$1: $(wc -l < $F)"
awk '{print $2}' $F | sort -n | uniq -c | sort -rn | head -12 | tr '\n' ';'; echo; grep -v 'est .0.0 ' $F | sort -k2 -n | cut -c1-300 | awk 'NR%4==1' | head -${4:-7}
