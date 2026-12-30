cd /Users/xxxx/auto-research/gigsy-escrow-research
R="sh candidates/w0/run.sh cpu sh candidates/w5/p.sh"
for i in 6 14 7 15; do $R r-fd.txt tr 156 175 fdqb $i 16; done
