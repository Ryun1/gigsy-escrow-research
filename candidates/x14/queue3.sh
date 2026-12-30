until ! pgrep -f "sh queue2.sh" >/dev/null; do sleep 3; done
python3 run.py j.pairs pairs.log 3
for b in open-unit p-empty-unit side-double side-sec e; do
python3 run2.py rt-$b.w.log rs-$b.tok --sharp rs-$b.sharp --lo 48 --hi 70 --keep 0.5 --slack 0 --secs 12 --total 150 --tag rtw-$b
python3 run2.py rt-$b.k.log rs-$b.tok --sharp rs-$b.sharp --kept 1 --lo 12 --hi 50 --keep 0.5 --slack 0 --secs 6 --total 180 --tag rtk-$b
python3 run2.py rt-$b.2.log rs-$b.tok --sharp rs-$b.sharp --kept 2 --lo 12 --hi 40 --keep 0.5 --slack 0 --secs 4 --total 150 --tag rt2-$b
done
