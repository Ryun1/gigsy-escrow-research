cd /Users/xxxx/auto-research/gigsy-escrow-research
R="sh candidates/w0/run.sh cpu sh candidates/w5/rf3.sh"
$R g-big.log base-11038.tok --lo 52 --hi 58 --secs 110 --total 175
$R g-big.log base-11038.tok --lo 60 --hi 62 --secs 170 --total 175
$R g-11038k2.log base-11038.tok --kept 1 --lo 12 --hi 48 --secs 25 --total 175 --skip 120
$R g-11038k2.log base-11038.tok --kept 1 --lo 12 --hi 48 --secs 25 --total 175 --skip 127
$R g-m0fd2.log base-11038.tok --multi 0 --up 2 --region 40 --spare 8 --secs 0.05 --total 175
