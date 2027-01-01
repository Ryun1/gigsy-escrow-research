# full.sh: the project's own full check (lab/c3/any.sh) on my copies, after the fuzz
unset ROUND3_DRAFTS; cd /Users/xxxx/auto-research/gigsy-escrow-research; O=candidates/c3/w-0d26ba-red/sign/spares2
while ! grep -q "on scalus" $O/skelA-fuzz.out; do sleep 2; done
for x in escrow:skelA swap:g-maker counter:X1 shop:best-6118 counter:best-7905; do echo "=== $x"; lab/c3/any.sh ${x%:*} $O/${x#*:}.src 2>&1 | cut -c1-330; echo "exit ${pipestatus[1]:-${PIPESTATUS[0]}}"; done
