#!/bin/bash
# climb.sh LEVEL FILE.src [REFILL OPTIONS]: refill.sh again and again, each time from the cheapest find, until nothing gets cheaper. Then the full check (any.sh). The result is candidates/c3/LEVEL/best-PRICE.src. Its working files stay in a new folder under /tmp.
cd "$(dirname "$0")/../.." || exit 1; L=$1; F=$2; shift 2; O=candidates/c3/$L; mkdir -p "$O/found"; T=$(mktemp -d /tmp/c3climb.XXXXXX) || exit 1; cp "$F" "$T/0.src"; cur=$T/0.src
for i in $(seq 1 40); do
  S=$(lab/c3/refill.sh "$L" "$cur" --sharp "$T/$i.sharp" "$@" 2>&1); echo "$S" > "$T/$i.log"; base=$(grep -o 'base price [0-9.]*' <<<"$S" | cut -d' ' -f3); [ -n "$base" ] || { tail -3 "$T/$i.log"; exit 1; }
  best=$(grep -E '^(CHEAPER MUTANT|  FOUND)' <<<"$S" | sed -E 's/^CHEAPER MUTANT ([0-9.]+) [0-9]+ /\1 /; s/^  FOUND ([0-9.]+) [0-9]+ bits: /\1 /' | sort -n | head -1); p=${best%% *}
  echo "round $i: $base -> ${p:-nothing cheaper} ($(grep -c COMPLETE <<<"$S") of $(grep -c '^#' <<<"$S") parts finished)"
  [ -n "$p" ] && [ "$(echo "$p < $base - 0.3" | bc)" = 1 ] || break; echo "${best#* }" > "$T/$i.src"; cur=$T/$i.src
done
cat "$cur"; lab/c3/any.sh "$L" "$cur"; r=$?; [ $r = 0 ] && cp "$cur" "$O/best-${base%.*}.src" && echo "kept as $O/best-${base%.*}.src"; exit $r
