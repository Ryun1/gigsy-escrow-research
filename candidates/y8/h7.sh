for h in 6 2 7 5 id; do nice -n 5 ./syn6 G 113 60 $h > g113-$h.txt 2>&1; done
for h in 6 2 7 5 id; do nice -n 5 ./syn6 F 140 90 $h > f140-$h.txt 2>&1; done
nice -n 5 ./syn6 G 120 120 > g120.txt 2>&1
