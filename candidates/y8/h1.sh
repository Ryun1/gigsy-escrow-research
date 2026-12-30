while pgrep -x syn6 >/dev/null; do sleep 1; done
nice -n 5 ./syn7 A 130 300 > a130.txt 2>&1
nice -n 5 ./syn7 A 140 560 > a140.txt 2>&1
nice -n 5 ./syn5 TM 145 560 > tm145.txt 2>&1
nice -n 5 ./syn5 TM 149 590 > tm149.txt 2>&1
for h in id 6 2 7 5; do nice -n 5 ./syn6 F 151 150 $h > f151-$h.txt 2>&1; done
