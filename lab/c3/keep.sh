#!/bin/bash
# keep.sh LEVEL FILE.src WHO "why nothing but a spend opens it, and what's new": hands a find to everybody. Runs the full check (any.sh, one at a time across all sessions), and if it passes
# and is cheaper than what we have, saves it as candidates/c3/LEVEL/best-PRICE.src and adds a line to candidates/c3/finds.tsv. Never overwrites. keep.sh list: the table.
cd "$(dirname "$0")/../.." || exit 1; F=candidates/c3/finds.tsv; N="secret owner time-lock two-of-three shop swap counter escrow"; unset ROUND3_DRAFTS
low() { ls candidates/c3/$1/best-*.src 2>/dev/null | sed 's/.*best-\([0-9]*\)\.src/\1/' | sort -n | head -1; }
if [ "$1" = list ]; then t=0; for l in $N; do b=$(low $l); p=$(grep -h "^$l	" candidates/c3/posted.tsv 2>/dev/null | tail -1 | cut -f2); t=$((t + b)); printf '%-14s best %6s   posted %6s\n' $l $b ${p:--}; done; echo "all eight $t"; tail -8 $F 2>/dev/null; exit; fi
[ $# -lt 4 ] && { sed -n 2,3p "$0"; exit 1; }; L=$1; S=$2; case " $N " in *" $L "*) ;; *) echo "no contract $L"; exit 1;; esac; [ -f "$S" ] || { echo "no file $S"; exit 1; }
# a second's look first: no full check for a program that's wrong, or no cheaper than what we have
q=$(lab/c3/moves.sh "$L" "$S" --check 2>/dev/null | tail -1); w=$(echo "$q" | grep -o '| [0-9]* of' | grep -o '[0-9]*'); q=$(echo "$q" | grep -o 'approx [0-9.]*' | awk '{print ($2 > int($2)) ? int($2) + 1 : int($2)}'); b=$(low $L)
[ -n "$w" ] && [ "$w" -gt 0 ] && { echo "NOT KEPT: wrong on $w of the test transactions"; exit 1; }
[ -n "$q" ] && [ -n "$b" ] && [ "$q" -ge "$b" ] && { echo "about $q and right on the quick tests, but we have $b: not kept"; exit 0; }
# the queue: three full checks at a time, the cheapest for each contract first; one that's been overtaken while it waited drops out
K=/tmp/c3keep.lock; Q=/tmp/c3keep.q; mkdir -p $Q; echo "$L ${q:-0}" > $Q/$$; trap 'rm -f $Q/$$; [ "$(cat $K/pid 2>/dev/null)" = $$ ] && { rm -f $K/pid; rmdir $K 2>/dev/null; }' EXIT
first() { for t in $Q/*; do i=${t##*/}; [ "$i" = $$ ] && continue; kill -0 "$i" 2>/dev/null || { rm -f "$t"; continue; }; read -r l c < "$t"; [ "$l" = "$L" ] && { [ "${c:-0}" -lt "${q:-0}" ] || { [ "${c:-0}" -eq "${q:-0}" ] && [ "$t" -ot $Q/$$ ]; }; } && return 1; done; return 0; }
while :; do
  b=$(low $L); [ -n "$q" ] && [ -n "$b" ] && [ "$q" -ge "$b" ] && { echo "about $q, and $b was kept while this waited: not kept"; exit 0; }
  for K in /tmp/c3keep.lock /tmp/c3keep.lock2 /tmp/c3keep.lock3; do     # three at once: each check is mostly one core
    if first && mkdir $K 2>/dev/null; then echo $$ > $K/pid; break 2; fi
    p=$(cat $K/pid 2>/dev/null); if [ -n "$p" ] && ! kill -0 "$p" 2>/dev/null; then rm -f $K/pid; rmdir $K 2>/dev/null; fi
  done; sleep 2
done
T=$(mktemp -d /tmp/c3keep.XXXXXX); cp "$S" "$T/x.src"; if ! lab/c3/any.sh "$L" "$T/x.src" > "$T/out" 2>&1; then echo "NOT KEPT, the full check failed:"; grep -v ^reference "$T/out" | tail -5 | cut -c1-600; exit 1; fi
c=$(grep -o '"cost":[0-9]*' "$T/out" | head -1 | cut -d: -f2); b=$(low $L); [ -n "$c" ] || { echo "no price found"; exit 1; }
# the bot replays every accepted /bug on each new entry, so we do too
e=$(lab/c3/bugs.sh "$L" "$T/x.hex" 2>&1) || { echo "NOT KEPT, an accepted bug from the thread: $(echo "$e" | tail -1 | cut -c1-300)"; exit 1; }
# every set of signers out of five people against every key set (0d26ba's test): it catches what the bot's random checks miss
case $L in owner|time-lock|two-of-three) e=$(node candidates/c3/w-0d26ba-orch/people.mjs "$L" "$T/x.hex" 2>&1) || { echo "NOT KEPT, the five-people test failed: $(echo "$e" | tail -1 | cut -c1-400)"; exit 1; };; esac
# a contract that reads the signers must fit every batch of locks that fits the organiser's (0d26ba's check): a version that doesn't is kept apart
case $L in owner|time-lock|two-of-three) m=$(nice .venv/bin/python candidates/c3/w-0d26ba-orch/batch.py "$L" "$T/x.hex" | grep batches:); [ "$L" = two-of-three ] && for r in 0 1 2; do o=$(nice .venv/bin/python candidates/c3/two-of-three/w2-0d26ba/batch_row.py $r "$L" "$T/x.hex" | grep batches:); case "$o" in *"batches: none"*) ;; *) m="scored transaction $r: ${o:-no answer}";; esac; done; case "$m" in *"batches: none"*) ;; *) mkdir -p "candidates/c3/$L/batch-gap"; cp -n "$T/x.src" "candidates/c3/$L/batch-gap/$c.src"; echo "NOT KEPT as exact: right, but some big batches fit the organiser's budget and not this. Filed as candidates/c3/$L/batch-gap/$c.src. $m"; exit 2;; esac;; esac
if [ -n "$b" ] && [ "$c" -ge "$b" ]; then echo "passes at $c, but we have $b: not kept"; exit 0; fi
cp -n "$T/x.src" "candidates/c3/$L/best-$c.src"; printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$(date -u +%Y-%m-%dT%H:%M)" "$L" "$c" "$3" "$S" "$4" >> $F; echo "KEPT: candidates/c3/$L/best-$c.src, $((b - c)) under the last best"
