nice -n 5 ./syn6 F 144 400 > f144.txt 2>&1
for h in 6 2 7 5 id; do nice -n 5 ./syn6 F 144 100 $h > f144-$h.txt 2>&1; done
nice -n 5 ./syn6 F 147 400 > f147.txt 2>&1
nice -n 5 ./syn5 TM 142 300 > tm142.txt 2>&1
nice -n 5 ./syn7 A 129 300 > a129.txt 2>&1
