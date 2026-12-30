cd /Users/xxxx/auto-research/gigsy-escrow-research
R="sh candidates/w0/run.sh cpu sh candidates/w5/rf3.sh"
$R g-m1fd.log base-11038.tok --multi 1 --up 2 --region 40 --spare 20 --secs 0.2 --total 170
$R g-m0fd.log base-11038.tok --multi 0 --up 2 --region 40 --spare 20 --secs 0.2 --total 170
