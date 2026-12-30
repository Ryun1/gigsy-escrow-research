while pgrep -x syn6 >/dev/null; do sleep 1; done
nice -n 5 ./syn7 A 134 400 > a134.txt 2>&1
nice -n 5 ./syn7 A 140 590 > a140.txt 2>&1
nice -n 5 ./syn5 TM 149 590 > tm149.txt 2>&1
