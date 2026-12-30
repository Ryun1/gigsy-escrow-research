cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/w5
echo "== control: y8's own runs"; ./syn3 tr 136 60; ./fsyn tr 136 60 -; ./fsyn tr 170 60 q | sort -u | head -8
echo "== flags at 136"; ./fsyn tr 136 100 d; ./fsyn tr 124 60 f; ./fsyn tr 136 100 fd
