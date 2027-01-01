#!/bin/bash
# control2.sh: the known right cores with the bounds of their own shape, and a limit just over their price: none may be cut. Then 5,087 from open holes.
cd "$(dirname "$0")"; X=${X:-core/target/release/core2}; t(){ local n=$1 f=$2 u=$3 s=$4; o=$(grep "^$n " $f | cut -d'|' -f3); echo "$n under $u: $($X "$s" $o --under $u --nosort | cut -c1-90 | tr '\n' ' ')"; }
G='(\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])'
t K-g01r-h01r n1.txt 5086.72 "[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) $G]"
t S-g10r-h10r n1.txt 5115.34 '[(\ go [(\ u unit) (case (case SIGNERS [go go]) [go go])]) (\ e y m [(\ h (case KEYS [h h])) (\ h x n (case (T x y) (case n [h h] (case m [e e])) m))])]'
t K-g01r-h10r n1.txt 5132.45 '[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) (\ x m z [(\ h (case SIGNERS [h h])) (\ h y n (case (T x y) (case n [h h] [(case m z) (\ q error)]) m))])]'
t LK-pql-h01-x nB1.txt 5230.11 '[(\ g [[[g [[g (\ q unit)] g]] g] KEYS]) (\ k g l (case l (\ x [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h [g k]) h] k))])))]'
t LK-lp-h10-x nB1.txt 5209.34 '[(\ p [(\ u unit) [[[p KEYS] p] p]]) (\ l p (case l (\ x [(\ h (case SIGNERS [h h])) (\ h y n (case (T x y) (case n [h h] (\ m [[p m] p])) p))])))]'
s=$(grep '^K-g01r-h01r ' n1.txt | cut -d'|' -f2); echo "5,087 from open holes: $($X "$(sed 's/^ //;s/ $//' <<<"$s")" $(grep '^K-g01r-h01r ' n1.txt | cut -d'|' -f3) --under 5086.72 --secs 55 | cut -c1-130 | tr '\n' ' ')"
