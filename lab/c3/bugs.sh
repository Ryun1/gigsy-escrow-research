#!/bin/bash
# bugs.sh NAME FILE.hex..: fetches the thread's accepted /bug transactions and replays those for NAME (bugs.mjs). Exit 0 right or none to replay, 1 wrong, 3 if the list can't be had.
cd "$(dirname "$0")/../.." || exit 3; W=lab/c3/work/bugs.json; T=$(mktemp /tmp/c3bugs.XXXXXX)
gh issue view 78 --repo Ennyw/Gigsy --json body --jq .body 2>/dev/null | grep -oE '<!-- gigsy-round-3 \{.*\} -->' | sed 's/<!-- gigsy-round-3 //; s/ -->$//' | jq -e '.bugs | arrays' > "$T" 2>/dev/null && cp "$T" $W || echo "bugs.sh: couldn't read the thread, using the last list" >&2
[ -s $W ] || { echo "no list of bugs"; exit 3; }
node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs lab/c3/bugs.mjs $W "$@"; r=$?; [ $r = 2 ] && exit 0; exit $r
