#!/bin/bash
# r2.sh NAME SECONDS  (options from the environment): one run through the shared slot, 1.5 GB at most; sol-NAME.txt, log-NAME.txt, one line in runs.txt
cd "$(dirname "$0")"; ../../x-398a15/slot.sh ./pj sol-$1.txt $2 > out-$1.txt 2> log-$1.txt
echo "$1 | $(env | grep -E '^(NAMED|NODX|BMAX|SL|PICK|CLASS|HL|TEST|ON|OFF|SLOTS|RAWST|TWO|ETA|BIG|WRAP|KD|JM|JO|CO|HOLES|LIM|LIMW|TIES|MAXP|EQC|TAGCMP|DA|DR)=' | sort | tr '\n' ' ')| $(tail -1 log-$1.txt) | $(grep -c '{}' sol-$1.txt) right, $(grep -vc '{}' sol-$1.txt) wrong | $(sort -n sol-$1.txt | grep '{}' | head -1 | cut -c1-20)" | tee -a runs.txt
