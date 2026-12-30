for x in "A 6 12 0" "AF 6 3 0" "A2 6 3 0" "AS 6 3 0" "AO 6 3 0" "AM 6 3 0" "AL 6 3 0" "AB 6 3 0" "A 4 12 1"; do nice -n 15 ./plan $x; done > sets.txt 2>&1
