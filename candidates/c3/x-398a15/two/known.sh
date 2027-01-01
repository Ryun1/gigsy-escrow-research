#!/bin/bash
# known.sh: the known programs' cores, priced and tested by core2 itself. The wrong ones must come out wrong (0 right); prices are with the best openings, in whole bytes.
cd "$(dirname "$0")"; t(){ local n=$1; shift; echo "-- $n: $(core/target/release/core2 "$@" --under 5800 | cut -c1-${CUT:-150} | tr '\n' ' ')"; }
G='(\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])'
t "WRONG Ennyw 5074" "[(\ g [(\ a b c unit) [(case [(case KEYS g) unit] g) g]]) $G]" --junk 2 --nosort
t "Ennyw's with g for unit" "[(\ g [(\ a b c unit) [(case [(case KEYS g) g] g) g]]) $G]" --junk 2 --nosort
t "5087/k5" "[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) $G]"
t "5116" '[(\ go [(\ u unit) (case (case SIGNERS [go go]) [go go])]) (\ e y m [(\ h (case KEYS [h h])) (\ h x n (case (T x y) (case n [h h] (case m [e e])) m))])]'
t "k4" '[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) (\ x m z [(\ h (case SIGNERS [h h])) (\ h y n (case (T x y) (case n [h h] [(case m z) (\ q error)]) m))])]' --nosort
t "u6" '[(\ g [[[g [[g (\ q unit)] g]] g] KEYS]) (\ k g l (case l (\ x [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h [g k]) h] k))])))]' --nosort
t "WRONG UNSAFE-v6" '[(\ p [(\ u unit) [[p p] [[p p] KEYS]]]) (\ p l (case l (\ x [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h p) h] (\ m m)))])))]' --nosort
t "d6" '[(\ g [[[g g] (\ q unit)] KEYS]) (\ g t l (case l (\ x [[g g] [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h t) h] t))]]) unit))]' --nosort
t "t6" '[(\ p [(\ u unit) [[[p KEYS] p] p]]) (\ l p (case l (\ x [(\ h (case SIGNERS [h h])) (\ h y n (case (T x y) (case n [h h] (\ m [[p m] p])) p))])))]' --nosort
