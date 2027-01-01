cd /Users/xxxx/auto-research/gigsy-escrow-research; O=candidates/c3/w-0d26ba-red/sign/spares2
while pgrep -f spares2/pay_all.sh >/dev/null; do sleep 2; done
for w in attack budget mutants; do .venv/bin/python $O/escrow_run.py $w > $O/escrow-$w.out 2>&1; done
candidates/y11/verify.sh $O/skelA.src > $O/escrow-verify.out 2>&1; echo "exit $?" >> $O/escrow-verify.out
