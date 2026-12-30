cd /Users/xxxx/auto-research/gigsy-escrow-research
f=candidates/r2-scratch/$1.src
python3 candidates/lead-b/samekey.py $f; python3 lab/marker.py $f; python3 lab/ledger.py $f 4000; python3 lab/fuzz.py $f 20000 4242; python3 lab/redeem.py $f; python3 lab/grid.py $f
