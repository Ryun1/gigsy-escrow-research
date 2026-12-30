#!/bin/bash
# open.sh: updates the organiser's code, unlocks whatever has opened, and puts each reference in candidates/c3/NAME/ (ours.ak, ours.hex, ours.src), then prints the list with prices.
cd "$(dirname "$0")/../.." || exit 1; G=third_party/Gigsy-round3; a=$(git -C $G rev-parse HEAD); git -C $G pull -q --ff-only || exit 1; b=$(git -C $G rev-parse HEAD)
[ "$a" = "$b" ] || { echo "organiser's code moved $a -> $b:"; git -C $G diff --stat "$a" "$b" -- scripts/round2 scripts/round3 bounty/round-3 ANY-LANGUAGE.md; git -C $G diff --quiet "$a" "$b" -- package-lock.json || (cd $G && npm ci --ignore-scripts --no-audit --no-fund --loglevel=error); git -C $G diff --quiet "$a" "$b" -- scripts || { echo "the judge may have changed: old dumps moved aside"; mkdir -p lab/c3/work/old; mv lab/c3/work/*.json lab/c3/work/old/ 2>/dev/null; }; }
lab/c3/any.sh list
for f in $G/.round3/*.json; do [ -e "$f" ] || { echo "nothing has opened yet"; break; }
  n=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["id"])' "$f"); d=candidates/c3/$n; mkdir -p "$d"
  python3 -c 'import json,sys;j=json.load(open(sys.argv[1]));open(sys.argv[2]+"/ours.ak","w").write(j["source"]);open(sys.argv[2]+"/ours.hex","w").write(j["ours"]+"\n");open(sys.argv[2]+"/rules.js","w").write(j["code"])' "$f" "$d"
  .venv/bin/python lab/c3/c3.py src "$d/ours.hex" > "$d/ours.src" || echo "$n: could not be written as .src"; done
