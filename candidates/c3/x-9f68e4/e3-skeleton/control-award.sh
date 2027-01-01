#!/bin/sh
# control-award.sh: the award's end of best-10289 from its own state; run through slot.sh. Expected 3177 and 3402
cd "$(dirname "$0")/skel" || exit 1; ulimit -t 140
B="ins,tx~1,own,cre,w,cred"
echo "== key, with payment and its tag, allowed 3179"; ./target/release/skel --state A key "$B" "" --facts 160 --max 4000000 --from 3179 --to 3179
echo "== whole award end, allowed 3404"; ./target/release/skel --state A FALSE "$B" "" --facts 224 --max 4000000 --from 3404 --to 3404
