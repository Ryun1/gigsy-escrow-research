# the proof searches: MAXSIZE JOINSUM MODE PROOF
O=candidates/w2/runs.out; : > $O
for a in "78 109 s 1" "78 109 s 2" "78 83 sd 1" "78 83 sd 2" "80 149 bnd 1" "80 149 bnd 2"; do echo "== $a" >> $O; candidates/w2/pred3 $a 2>/dev/null | cut -c1-250 >> $O; done
