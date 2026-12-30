cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/w5
for a in "tr 136 60 qb" "tr 124 60 fdqb" "tr 132 60 fdqb" "tr 140 100 fdqb"; do ./fsyn $a | sort -u | head -6; done
