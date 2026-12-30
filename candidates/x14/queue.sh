until tail -1 BATTERY | grep -q "j.outs done"; do sleep 2; done
python3 run.py j.c10b c10b.log 12
for b in open-unit p-empty-unit side-double side-sec; do
python3 run2.py rs-$b.w.log rs-$b.tok --sharp rs-$b.sharp --lo 12 --hi 48 --keep 0.5 --slack 0 --secs 8 --total 270 --tag rsw-$b
python3 run2.py rs-$b.k.log rs-$b.tok --sharp rs-$b.sharp --kept 1 --lo 12 --hi 36 --keep 0.5 --slack 0 --secs 5 --total 270 --tag rsk-$b
done
