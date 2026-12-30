O=candidates/w2/faults2.out; : > $O
for f in "" m n nxcm; do echo "== range, faults repaired: [$f]" >> $O; FAULTS=$f candidates/w2/pred4 90 156 range 2>/dev/null | sort -k2,2n -s | awk '/^JOIN/{n++; if(n<=3)print} !/^JOIN/' | cut -c1-230 >> $O; done
