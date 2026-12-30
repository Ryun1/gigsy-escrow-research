cd /Users/xxxx/auto-research/gigsy-escrow-research
R="sh candidates/w0/run.sh cpu sh candidates/w5/rf.sh"
$R g-e1.log e1.tok --lo 10 --hi 58 --secs 6 --total 170
$R g-11307.log base-11307.tok --lo 10 --hi 58 --secs 6 --total 170
$R g-11124.log base-11124.tok --lo 10 --hi 58 --secs 6 --total 170
$R g-m1.log base-11038.tok --multi 1 --up 2 --region 40 --spare 8 --secs 0.1 --total 170
$R g-m0.log base-11038.tok --multi 0 --up 2 --region 40 --spare 8 --secs 0.1 --total 170
