nice -n 5 ./syn6 F 146 500 > f146.txt 2>&1
nice -n 5 ./syn5 TM 145 560 > tm145.txt 2>&1
nice -n 5 ./syn6 F 152 560 > f152.txt 2>&1
nice -n 5 ./syn5 TM 149 580 > tm149.txt 2>&1
for h in id 6 2 7 5; do nice -n 5 ./syn6 F 148 200 $h > f148-$h.txt 2>&1; done
