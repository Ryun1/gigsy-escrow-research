cd /Users/xxxx/auto-research/gigsy-escrow-research
while pgrep -f candidates/w5/a.sh >/dev/null; do sleep 2; done
R="sh candidates/w0/run.sh cpu sh candidates/w5/p.sh"
for i in 0 1 2; do $R r-div.txt tr 169 175 dqb $i 3; done; for i in 0 1 2; do $R r-div.txt rt 169 175 dqb $i 3; done
