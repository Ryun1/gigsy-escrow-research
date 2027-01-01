#!/bin/bash
# batch.sh: takes jobs off jobs/*.job (each a line: NAME CONTRACT REC DON TARGET SECS OPTIONS..), in order of file name, for up to ~8.5 minutes of one slot. Logs in log/NAME.log, right programs in out/NAME.tsv.
cd /Users/xxxx/auto-research/gigsy-escrow-research || exit 1; B=candidates/c3/x-398a15/breed; S=$(date +%s); mkdir -p $B/jobs/done
[ -f $B/STOP ] && exit
while :; do j=$(ls $B/jobs/*.job 2>/dev/null | head -1); [ -n "$j" ] || break; read -r n c r d t s o < "$j"; u=$(($(date +%s) - S)); [ $((u + s)) -gt 525 ] && [ $u -gt 0 ] && break
 mv "$j" $B/jobs/done/; if [ "$n" = SH ]; then bash $B/$c > $B/log/${c%.sh}.log 2>&1; continue; fi
 $B/crate/bin/breed-ekt breed lab/c3/work/$c.cases $B/lib/$r $B/lib/$d $t $B/out/$n.tsv --secs $s $o > $B/log/$n.log 2>&1; done
