#!/bin/bash
# sound.sh SECS: do the bounds throw anything away? Small starts, dearer programs allowed: the tight options and none at all must find the same right programs.
cd "$(dirname "$0")"; T=$(mktemp -d /tmp/sound.XXXXXX); S=${1:-9}
t(){ local n=$1 s=$2 u=$3; shift 3; core/target/release/core2 "$s" --under $u --secs $S --show 9999 --wrongs 0 "$@" > $T/a; core/core2-run "$(sed -E 's/\?[0-9]+(:[a-z,]+)?/?/g' <<<"$s")" --under $u --secs $S --show 9999 --wrongs 0 --lits 1 --lam -1 --nodyn --glue 2 > $T/b; echo "$n under $u | tight: $(head -1 $T/a) | loose: $(head -1 $T/b) | only loose: $(comm -13 <(grep FOUND $T/a | sort) <(grep FOUND $T/b | sort) | wc -l) only tight: $(comm -23 <(grep FOUND $T/a | sort) <(grep FOUND $T/b | sort) | wc -l)"; comm -13 <(grep FOUND $T/a | sort) <(grep FOUND $T/b | sort) | head -2 | cut -c1-300; }
K="--glue 8 --extra 9 --first 18 --lam 2 --body 9 --ts 13 --vs 8 --lits 1"; M='(\ g [(\ u unit) [(case [(case KEYS g) g] g) g]])'; O='(\ h [(case SIGNERS h) h])'
t "next key" "[$M (\ x m z [$O (\ y n h (case (T x y) [(case n h ?) h] ?12:m))])]" 5140 $K
t "what follows a miss" "[$M (\ x m z [$O (\ y n h (case (T x y) (case n h ?) m))])]" 5160 $K
t "end of main" "[(\ g [(\ u unit) [(case [(case KEYS g) ?] g) ?]]) (\ x m z [$O (\ y n h (case (T x y) [(case n h ?) h] m))])]" 5140 $K
t "end of main, dearer" "[(\ g [(\ u unit) [(case [(case KEYS g) ?] g) ?]]) (\ x m z [$O (\ y n h (case (T x y) [(case n h ?) h] m))])]" 5230 $K
t "main, dearer" "[(\ g [(\ u unit) ?]) (\ x m z [$O (\ y n h (case (T x y) [(case n h (case m z)) h] m))])]" 5230 $K
t "main" "[(\ g [(\ u unit) ?]) (\ x m z [$O (\ y n h (case (T x y) [(case n h (case m z)) h] m))])]" 5110 $K
