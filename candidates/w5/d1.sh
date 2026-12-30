cd /Users/xxxx/auto-research/gigsy-escrow-research
R="sh candidates/w0/run.sh cpu sh candidates/w5/rf.sh"
$R g-11038.log base-11038.tok --lo 10 --hi 62 --secs 12 --total 170
$R g-11038s.log base-11038.tok --lo 10 --hi 54 --slack 4 --secs 12 --total 170
$R g-11038k.log base-11038.tok --kept 1 --lo 12 --hi 48 --secs 4 --total 170
$R g-11038k.log base-11038.tok --kept 1 --lo 12 --hi 48 --secs 4 --total 170 --skip 90
