#!/bin/bash
# line.sh: my jobs one after another, each its own turn in slot.sh, so I never hold both slots. Jobs are lines of jobs.txt; done ones move to out/jobs.done
cd "$(dirname "$0")"; mkdir -p out; end=$(( $(date +%s) + ${1:-3000} ))
while [ "$(date +%s)" -lt "$end" ]; do
  j=$(grep -vxFf <(cat out/jobs.done 2>/dev/null; echo '#none') jobs.txt | grep . | head -1); [ -z "$j" ] && { echo "all done"; exit; }
  echo "$(date -u +%T) start $j"; bash -c "../slot.sh $j"; echo "$(date -u +%T) exit $? $j"; echo "$j" >> out/jobs.done
done
