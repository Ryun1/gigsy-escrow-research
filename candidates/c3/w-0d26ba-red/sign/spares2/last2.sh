# last2.sh: skelA's fuzz, after last.sh has finished with the others
cd /Users/xxxx/auto-research/gigsy-escrow-research; O=candidates/c3/w-0d26ba-red/sign/spares2; n=skelA
while [ ! -s $O/best-6118-fuzz.out ] || ! grep -q "on scalus" $O/best-6118-fuzz.out; do sleep 2; done
.venv/bin/python $O/fuzz.py $n 40000 > $O/$n-fuzz.out 2>&1; node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs candidates/c3/w-0d26ba-red/sign/sc.mjs $O/$n-fuzz.txt > $O/$n-fuzz.sc 2>$O/$n-fuzz.err; .venv/bin/python $O/mismatch.py $n >> $O/$n-fuzz.out 2>&1
