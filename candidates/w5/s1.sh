cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/w5
for a in "thu 133 60 -" "thu 141 80 fd" "tr 132 100 fd" "tr 148 170 d"; do ./fsyn $a | sort -u | head -6; done
