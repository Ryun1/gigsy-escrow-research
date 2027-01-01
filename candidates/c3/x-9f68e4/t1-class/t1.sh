cd "$(dirname "$0")/core"; R(){ nice -n 10 ./target/release/core2 "$@"; }
R '[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) (\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])]' --under 5200 --secs 5
for u in 5086; do R '[(\ g ?) (\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])]' --under $u --secs 8 --hist; done
R '[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) (\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) ? ?))])]' --under 5086 --secs 8 --hist
