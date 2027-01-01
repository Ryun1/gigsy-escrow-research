#!/bin/bash
cd "$(dirname "$0")"
./rep.sh two-of-three d/UNSAFE-t-nostr.src N-wide 5000.375 --kept 1 --piece "a v 3 v 4" --lo 4 --hi 34 --max 54 --slack 50 --secs 90 --total 900
./rep.sh two-of-three d/UNSAFE-t-nostr.src N-whole 5000.375 --lo 4 --hi 60 --max 60 --slack 50 --secs 30 --total 300
./rep.sh two-of-three d/UNSAFE-t-nostr.src N-ctl 5011 --kept 1 --piece "a v 3 v 4" --lo 14 --hi 34 --max 54 --slack 55 --secs 90 --total 100 --only 11
