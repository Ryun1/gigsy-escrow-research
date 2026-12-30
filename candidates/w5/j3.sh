cd /Users/xxxx/auto-research/gigsy-escrow-research
for k in 0 60 90 115 130 140; do sh candidates/w0/run.sh cpu sh candidates/w5/rf3.sh g-k3-$k.log base-11038.tok --kept 1 --lo 12 --hi 48 --secs 40 --total 170 --skip $k; done
