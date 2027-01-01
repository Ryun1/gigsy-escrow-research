#!/bin/bash
# job8.sh: from the 5,000.38 two-of-three without the batch rule (allowed by Ryan, 31 Dec 11:59 UTC, for this contract and this gap); 5,000 or less is first place
A="$(cd "$(dirname "$0")" && pwd)"; cd $A; [ "$IN" ] || IN=1 exec ../slot.sh "$A/job8.sh"
export IN; NOBATCH=1 TAG=gap ./blind.sh 480 two-of-three 5000.38 starts/two-5001c.src; echo done
