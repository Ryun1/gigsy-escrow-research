#!/bin/bash
# auto.sh [LEVEL..]: a first checked price for every open contract with nothing written by hand: the organiser's own contract, stripped of Aiken's wrapping (strip.py), then restructured (moves.sh).
# Kept as candidates/c3/LEVEL/best-PRICE.src if any.sh passes it. SECS=45 each, JOBS=3 at once: all eight in about four minutes, so run it in the background. go.sh with specs of our own goes further.
cd "$(dirname "$0")/../.." || exit 1; export SECS=${SECS:-45}; P=.venv/bin/python; T=$(mktemp -d /tmp/c3auto.XXXXXX); export T
L=("$@"); [ $# -gt 0 ] || while read -r l; do L+=("$l"); done < <(node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs lab/c3/judge.mjs levels 2>/dev/null | $P -c "import json,sys; [print(l['id']) for l in json.load(sys.stdin)[1:]]")
one() {
  l=$1; O=candidates/c3/$l; W=lab/c3/work; P=.venv/bin/python; mkdir -p "$O"
  [ -s "$W/$l.json" ] || node --no-warnings --import ./third_party/Gigsy-round3/scripts/ts-hooks.mjs lab/c3/judge.mjs "$l" dump 3000 "$W/$l.json" > "$T/$l.log" 2>&1 || { echo "$l: the test transactions couldn't be made: $(tail -1 "$T/$l.log")"; return; }
  $P lab/c3/strip.py "$l" "$O/theirs.src" >> "$T/$l.log" 2>&1 || { echo "$l: couldn't be stripped: $(tail -1 "$T/$l.log")"; return; }
  lab/c3/moves.sh "$l" "$O/theirs.src" "$SECS" > "$T/$l.moves" 2>> "$T/$l.log" || { echo "$l: the search can't read it: $(grep -v '^note' "$T/$l.log" | tail -1)"; return; }
  grep "^  FOUND" "$T/$l.moves" | sort -k2 -n | head -4 > "$T/$l.best"; i=0
  while read -r _ p _ _ src; do
    f=$T/$l-$i.src; i=$((i + 1)); echo "$src" > "$f"
    if lab/c3/any.sh "$l" "$f" > "$T/$l.any" 2>&1; then c=$(grep -o '"cost":[0-9]*' "$T/$l.any" | head -1 | cut -d: -f2); par=$(grep -o '"par":[0-9]*' "$T/$l.any" | head -1 | cut -d: -f2); cp "$f" "$O/best-$c.src"; echo "$l: $c (theirs $par), passes everything"; return; fi
    echo "$l: $p fails the full check: $(grep -o '"why":"[^"]*"\|OPENS FOR.*' "$T/$l.any" | tail -1)"
  done < "$T/$l.best"; echo "$l: nothing that passes"
}
export -f one; printf '%s\n' "${L[@]}" | xargs -P "${JOBS:-3}" -I{} bash -c 'one {}'
