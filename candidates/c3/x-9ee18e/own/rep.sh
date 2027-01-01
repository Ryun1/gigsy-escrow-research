#!/bin/bash
# own/rep.sh: repairs of u1design's two drafts with the mended tool (holes/tool); output in holes/rep/o-*
cd "$(dirname "$0")/../holes" || exit 1; U=../u1design; L=5000.375
./rep.sh two-of-three d/UNSAFE-ctl-t2.src o-ctl-t2 5002.60 --late 16 --lo 4 --hi 56 --max 60 --slack 60 --secs 10 --total 60
./rep.sh two-of-three $U/UNSAFE-asc.src o-ctl-asc 5063.2 --late 16 --lo 4 --hi 40 --max 68 --slack 40 --secs 25 --total 150
for f in endless asc; do
./rep.sh two-of-three $U/UNSAFE-$f.src o-$f-k 5000.375 --late 16 --kept 1 --lo 4 --hi 48 --max 56 --slack 36 --secs 10 --total 280
./rep.sh two-of-three $U/UNSAFE-$f.src o-$f-w 5000.375 --late 16 --lo 4 --hi 48 --max 56 --slack 36 --secs 10 --total 200
./rep.sh two-of-three $U/UNSAFE-$f.src o-$f-kk 5000.375 --late 16 --kept 2 --lo 4 --hi 44 --max 52 --slack 36 --secs 8 --total 280
done
