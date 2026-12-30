cd /Users/xxxx/auto-research/gigsy-escrow-research
for k in 604 740 880; do sh candidates/w0/run.sh cpu sh candidates/w5/rf3.sh g-m0fd4-$k.log base-11038.tok --multi 0 --up 2 --region 40 --spare 20 --secs 0.2 --total 170 --skip $k; done
