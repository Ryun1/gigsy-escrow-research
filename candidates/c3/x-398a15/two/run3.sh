#!/bin/bash
# run3.sh: the starts of run2.sh again with more time, through slot.sh
cd "$(dirname "$0")"; sed -n '/^G=/,/^T=/p' run2.sh > /tmp/two-head.$$; . /tmp/two-head.$$; r(){ grep -q finished log/$1.txt 2>/dev/null && return; ./s.sh "$@"; }
while read -r n; do l=$(grep "^r $n " run2.sh); T=240; eval "$l"; done <<< "$(printf '%s\n' j-end2 j-endb uc-hitmiss2 j-xm2 j-all2 one-w2 uc-all du-all one-q2 j-xm3 uc-inner2 one-d2 one-s2)"
