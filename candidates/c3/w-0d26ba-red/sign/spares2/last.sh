# last.sh: the corrected fuzz.py on all five, each context also on the judge's machine
cd /Users/xxxx/auto-research/gigsy-escrow-research; O=candidates/c3/w-0d26ba-red/sign/spares2
for n in skelA g-maker X1 best-7905 best-6118; do .venv/bin/python $O/fuzz.py $n 24000 > $O/$n-fuzz.out 2>&1
node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs candidates/c3/w-0d26ba-red/sign/sc.mjs $O/$n-fuzz.txt > $O/$n-fuzz.sc 2>$O/$n-fuzz.err; .venv/bin/python $O/mismatch.py $n >> $O/$n-fuzz.out 2>&1; done
