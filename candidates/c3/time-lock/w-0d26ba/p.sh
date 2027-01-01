cd /Users/xxxx/auto-research/gigsy-escrow-research; W=candidates/c3/time-lock/w-0d26ba
for n in "$@"; do .venv/bin/python lab/r2/tohex.py $W/$n.src; nice .venv/bin/python lab/c3/c3.py price lab/c3/work/time-lock.json $W/$n.hex | tail -1; nice lab/c3/moves.sh time-lock $W/$n.src --check; done
