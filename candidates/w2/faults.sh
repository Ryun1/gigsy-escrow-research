# cheapest comparison for each set of faults: bound in hand (z5's form), then the whole range in hand (f1's form)
O=candidates/w2/faults.out; : > $O
for f in "" n x c m xc xm cm xcm nxcm; do echo "== bound, faults repaired: [$f]" >> $O; FAULTS=$f candidates/w2/pred4 84 132 bnd 2>/dev/null | sort -k2,2n -s | awk '/^JOIN/{n++; if(n<=3)print} !/^JOIN/' | cut -c1-230 >> $O; done
echo "== bound, [], tag 1 proved inside" >> $O; FAULTS= candidates/w2/pred4 84 132 bnd 2 2>/dev/null | awk '/^JOIN/{n++; if(n<=3)print} !/^JOIN/' | cut -c1-230 >> $O
