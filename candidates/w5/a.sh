cd /Users/xxxx/auto-research/gigsy-escrow-research
R="sh candidates/w0/run.sh cpu sh candidates/w5/p.sh"
$R r-div.txt tr 169 175 dqb; $R r-div.txt rt 169 175 dqb; for i in 0 1 2 3; do $R r-div.txt tr 156 175 db $i 4; done; for i in 0 1; do $R r-div.txt rt 148 175 db $i 2; done
