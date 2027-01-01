#!/bin/bash
# ml.sh UNDER MAXBITS SECS: every main of main.tsv up to MAXBITS bits (w at least twice, SIGNERS once), start open, u3's names, E and end as in u3 (u1 is the main [w unit]-free form with unit in the start).
# One line a main that isn't finished or gives a right program; totals at the end.
cd "$(dirname "$0")"; U=$1 X=$2 T=$3; f=0 c=0 r=0
while IFS=$'\t' read -r z m; do [ $z -gt $X ] && continue
 o=$(MAIN="$m" STEP='(\ h j m (case m [(case KEYS h) h]))' START='?28:b,p' END=p ./u.sh 3H $U $T --show 1 2>&1)
 case $o in *CUT*) c=$((c+1)); echo "CUT $z $m";; *finished*) f=$((f+1));; *) echo "ODD $z $m: $(echo "$o"|tail -1|cut -c1-120)";; esac
 case $o in *FOUND*) r=$((r+1)); echo "$o"|grep FOUND|cut -c1-420;; esac
done < main.tsv; echo "under $U, mains to $X bits: $f finished, $c cut off, $r with a right program"
