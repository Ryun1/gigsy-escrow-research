#!/bin/bash
# a.sh: stage A of two places at once, from UNSAFE-t-nostr-once. The outer step (S's definition) is rebuilt with KEYS and the round kept, in a form that may name the step.
# Relaxed cases (nostr.cases: without the good transactions the draft refuses). Control: UNSAFE-t-nostr (613 bits, 4,694.51) must come out.
cd "$(dirname "$0")"; T=../../../coord-f46f26/repair/target/release/refill
$T nostr.cases x.tok --sharp a51.sharp --repair --below 4934 --kept 2 --lo 4 --hi 60 --only 51 --max 76 --slack 26 --cap 400000 --secs 200 --total 230 --many 2000 --dump f51.tsv > a51.out 2>&1
$T nostr.cases x.tok --sharp a56.sharp --repair --below 4934 --kept 2 --lo 4 --hi 60 --only 56 --max 74 --slack 20 --cap 400000 --secs 120 --total 140 --many 2000 --dump f56.tsv > a56.out 2>&1
for i in 51 56; do grep -h '^#' a$i.out | cut -c1-140; echo "$i: $(wc -l < f$i.tsv) frames; control nostr: $(grep -c '^4694.5' f$i.tsv)"; done
