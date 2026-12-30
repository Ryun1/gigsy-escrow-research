cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/w5
for a in "tr 136 60 -" "tr 136 60 b" "tr 124 60 fd" "tr 124 60 fdb" "tr 136 60 q" "tr 136 60 fdq" "tr 144 60 q" "tr 144 60 fdq"; do ./fsyn $a | sort -u | head -6; done
