#!/bin/bash
# control.sh: known answers undone by hand; swaps.py has to find each again.
cd "$(dirname "$0")/../../../.." || exit 1; M=candidates/c3/x-9f68e4/m1-rules
# a: `<` with its sides kept, where the shop's best has `<=` and `false`: here `true`, `<` the other way round and the branches swapped, one node away from the best only through two steps, so it must NOT be found
# b: the secret's comparison with a needless one-branch case round unit; c: time-lock's miss branch with an extra `error` in front and a not
sed 's/ error unit))$/ error (case unit unit)))/' candidates/c3/secret/best-2234.src > $M/ctl-b.src
sed 's/\[#dropList 7\]/[#dropList 8]/; s/(case \[#lessThanInteger/(case [#lessThanInteger/' candidates/c3/time-lock/best-4996.src > $M/ctl-c.src
sed 's/(case val (case \[#unMapData/(case (case [#tailList [#dropList 0 val]] error val) (case [#unMapData/' candidates/c3/shop/best-5935.src > /dev/null
for x in "secret ctl-b"; do set -- $x; echo "== $2: must find (case unit unit) => unit, 10 bits and a step less twice"; .venv/bin/python $M/swaps.py $1 $M/$2.src 0 | tail -6; done
