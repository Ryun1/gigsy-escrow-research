# loop.sh JOBS TAG FROM STEP PARTS PROG LIMIT : parts FROM, FROM+STEP, .. each in its own slot turn, under 3 minutes of CPU
i=$3; while [ $i -lt $5 ]; do LIMIT=$7 TOTAL=150 EVERY=5 sh candidates/w2/go.sh $6 -f candidates/w2/$1 $i $5 > candidates/w2/out-$2-$i.txt 2>&1; i=$((i+$4)); done
