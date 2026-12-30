cd /Users/xxxx/auto-research/gigsy-escrow-research
R="sh candidates/w0/run.sh cpu sh candidates/w5/p.sh"
for i in 0 1 2; do $R r-170.txt tr 170 175 dqb $i 3; done
