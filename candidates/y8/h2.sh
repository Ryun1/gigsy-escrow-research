nice -n 5 ./syn6 F 148 300 > f148.txt 2>&1
for h in id 6 2 7 5; do nice -n 5 ./syn6 F 148 150 $h > f148-$h.txt 2>&1; done
nice -n 5 ./syn7 A 132 300 > a132.txt 2>&1
nice -n 5 ./syn7 A 140 560 > a140.txt 2>&1
nice -n 5 ./syn5 TM 145 560 > tm145.txt 2>&1
nice -n 5 ./syn5 TM 149 590 > tm149.txt 2>&1
nice -n 5 ./syn6 F 152 590 > f152.txt 2>&1
