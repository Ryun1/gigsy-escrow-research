#!/bin/bash
# q14.sh: the lead "only the keys behind the matched one", jobs A, B, C, bytes and Data; then q13.sh. Each through slot.sh, waits for mains power. Resumable: QA.log
cd "$(dirname "$0")"; export X=core/p17; touch QA.log
g(){ local t=$1 j=$2 s=$3; shift 3; grep -q "^## $t $j $* | .*finished" QA.log && return; grep -q "^## $t $j $* | .* ${s}\..s, CUT" QA.log && return
 while :; do until pmset -g batt | grep -q "AC Power"; do sleep 20; done; r=$(T=$t ../slot.sh ./qa.sh $j $s 5000.39 "$@" --wrongs 2 | cut -c1-900); [ $? = 0 ] && grep -q choices <<<"$r" && break; sleep 20; done; echo "## $t $j $* | $r" >> QA.log; }
g D A 240 --rich; g D B 240; g D A 240 --rich --nosort; g D C 280; g T A 240 --rich --nosort; g T B 240; g D B 280 --rich; g T C 280; g D A 240 --rich --nosort --ucase; g D C 280 --rich
exec ./q13.sh
