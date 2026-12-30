until grep -q "j.h2 done" BATTERY; do sleep 3; done
PROG=plantk.tok python3 run.py j.p1 p1.log 8
python3 run.py j.n1 n1.log 8
python3 run.py j.x1 x1.log 8
python3 run.py j.w1 w1.log 5
cp live.sharp so.sharp
python3 run2.py so-w.log S-open.tok --sharp so.sharp --areas S-open.mark --area 1 --lo 12 --hi 62 --keep 0.5 --slack 0 --secs 20 --total 540 --tag so
python3 run2.py os-w.log O-search.tok --sharp so.sharp --areas O-search.mark --area 1 --lo 12 --hi 62 --keep 0.5 --slack 0 --secs 20 --total 540 --tag os
python3 run2.py so-k.log S-open.tok --sharp so.sharp --areas S-open.mark --area 1 --kept 1 --lo 12 --hi 44 --keep 0.5 --slack 0 --secs 15 --total 540 --tag sok
python3 run.py j.x3-aa x3a.log 8
python3 run.py j.x3-ab x3b.log 8
python3 run.py j.n2 n2.log 8
