#!/bin/bash
# run.sh NAME SECONDS  (options from the environment): one run of pj, inside a slot already held; sol-NAME.txt, log-NAME.txt and a line in runs.txt
cd "$(dirname "$0")"; /usr/bin/time -l ./pj sol-$1.txt $2 2> log-$1.txt
echo "$1 | $(env | grep -E '^(NAMED|NODX|BMAX|SL|PICK|CLASS|HL|TEST|ON|OFF|SLOTS|RAWST|TWO|ETA|BIG|WRAP|KD|JM|JO|CO|HOLES|LIM|LIMW|TIES|MAXP|EQC|TAGCMP|DA|DR)=' | sort | tr '\n' ' ')| $(grep -E "^(complete|STOPPED)" log-$1.txt), $(awk "/maximum resident/{print int(\$1/1048576)}" log-$1.txt) MB | $(grep -c '{}' sol-$1.txt) right, $(grep -vc '{}' sol-$1.txt) wrong | $(sort -n sol-$1.txt | grep '{}' | head -1 | cut -c1-20)" | tee -a runs.txt
