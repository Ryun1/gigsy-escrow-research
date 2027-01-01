cd "$(dirname "$0")/core"; R(){ nice -n 10 ./target/release/core2 "$@"; }
C='[(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]]) (\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) ? ?))])]'
D='[(\ g ?) (\ x m z [(\ h [(case SIGNERS h) h]) (\ y n h (case (T x y) [(case n h (case m z)) h] m))])]'
R "$C" --secs 9 --hist; R "$D" --secs 9 --hist
R "$C" --secs 6 --split 9 --part 3/60 --peek 90021 | sed 's/.*error\]*y7\]\]//; s/.*#unBData y7\]\]//' |cut -c 1-200| head -20
R "$D" --secs 6 --split 9 --part 3/60 --peek 90021 | cut -c 1-160 | head -20
