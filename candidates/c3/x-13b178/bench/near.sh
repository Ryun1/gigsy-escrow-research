#!/bin/bash
# near.sh SECS LIST.tsv  : ties from each near miss (contract, name, live price, tokens), looking only under the live price
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/x-13b178/bench; mkdir -p $B/near; [ -f $B/near/done ] || : > $B/near/done
while IFS=$'\t' read -r n f p t; do grep -qx "$n.$f" $B/near/done && continue; o=$B/near/$n.$f; echo "$t" > $o.tok; $B/flip/target/release/ties lab/c3/work/$n.cases $o.tok --under $p --secs $1 --show 2 > $o.out 2>&1; echo "$n.$f" >> $B/near/done; echo "$n $f: $(tail -1 $o.out | cut -c1-170)"; grep FOUND $o.out | tail -1 | cut -c1-200; done < $2
