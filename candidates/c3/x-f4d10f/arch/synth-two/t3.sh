cd "$(dirname "$0")/core"; R(){ nice -n 10 ./target/release/core2 "$@"; }
C='[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) (\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) ? ?))])]'
D='[(\ g ?) (\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])]'
R '[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) (\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])]' --under 5100 
R "$D" --secs 9 --under 5087 --hist --wrongs 0; R "$C" --secs 9 --under 5087 --hist --wrongs 0
