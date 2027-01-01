#!/bin/bash
# pp.sh NAME..: prices many at once; CHECK=1 adds the quick check
cd /Users/xxxx/auto-research/gigsy-escrow-research; W=candidates/c3/shop/w-0d26ba; S=(); H=(); for n in "$@"; do S+=($W/$n.src); H+=($W/$n.hex); done
nice -n 10 .venv/bin/python lab/r2/tohex.py "${S[@]}" >/dev/null; nice -n 10 .venv/bin/python lab/c3/c3.py price lab/c3/work/shop.json "${H[@]}" | grep -v ^ref; (cd $W; for n in "$@"; do python3 pad.py $n.src; done)
[ -n "$CHECK" ] && for n in "$@"; do echo "$n $(nice -n 10 lab/c3/moves.sh shop $W/$n.src --check 2>&1 | tail -1)"; done
