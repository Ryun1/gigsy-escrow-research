#!/bin/bash
# go.sh LEVEL FILE.spec|FILE.src..: from a description of the checks to a checked contract, in about two and a half minutes: run it in the background.
# build.py writes and prices thousands of layouts; moves.sh restructures the best three and whatever is best already; climb.py refills the parts of what comes out and runs any.sh on the result.
# Seconds: BUILD=20 MOVES=40 CLIMB=40; processors: JOBS=4. Run it again to go on from candidates/c3/LEVEL/best-*.src; a .src given here is one more start.
cd "$(dirname "$0")/../.." || exit 1; [ $# -lt 2 ] && { sed -n 2,4p "$0"; exit 1; }; L=$1; shift; P=.venv/bin/python; O=candidates/c3/$L; J=${JOBS:-4}; T=$(mktemp -d /tmp/c3go.XXXXXX); S=(); C=()
for f in "$@"; do case $f in *.spec) C+=("$f");; *) S+=("$f");; esac; done
[ -s candidates/c3/$L/theirs.src ] && S+=("candidates/c3/$L/theirs.src")
echo "(\\ c error)" > "$T/x.src"; lab/c3/refill.sh "$L" "$T/x.src" --rank > /dev/null || exit 1  # makes the test files, once, before several searches want them
if [ ${#C[@]} -gt 0 ]; then
  $P lab/c3/build.py "$L" "${C[@]}" --secs "${BUILD:-20}" --jobs "$J" --keep 3 > "$T/build" 2>&1 || { cut -c1-900 "$T/build"; exit 1; }
  grep -v '^(' "$T/build" | cut -c1-300; while read -r f; do S+=("$f"); done < <(grep -o "candidates/c3/.*\.src" "$T/build")
fi
b=$(ls "$O"/best-*.src 2>/dev/null | sed 's/.*best-\([0-9]*\)\.src/\1 &/' | sort -n | head -1 | cut -d' ' -f2); [ -n "$b" ] && S+=("$b")
export L T M=${MOVES:-40}; i=0; for f in "${S[@]}"; do echo "$i $f"; i=$((i + 1)); done | xargs -P "$J" -L 1 bash -c 'lab/c3/moves.sh "$L" "$1" "$M" > "$T/moves.$0" 2>&1'
grep -h "^  FOUND" "$T"/moves.* | sort -k2 -n | awk '!s[$0]++' | head -6 > "$T/best"; echo "restructured: $(cut -c1-30 "$T/best" | head -1)"
i=0; N=(); while read -r _ p _ _ src; do echo "$src" > "$T/m$i.src"; N+=("$T/m$i.src"); i=$((i + 1)); done < "$T/best"; [ -n "$b" ] && N+=("$b"); [ ${#N[@]} -gt 0 ] || { N=("${S[@]}"); tail -n 2 "$T"/moves.*; }
$P lab/c3/climb.py "$L" "${N[@]}" --jobs "$J" --secs "${CLIMB:-40}"
