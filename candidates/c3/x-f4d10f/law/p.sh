#!/bin/bash
# p.sh NAME FILE.src: adds missing closing brackets at the very end (only to files in this folder), then price and wrong answers (moves.sh --check)
f=$2; python3 - "$f" <<'P'
import re,sys
s=open(sys.argv[1]).read().rstrip(); st=[]; mine="/law/" in __import__("os").path.realpath(sys.argv[1])
for c in re.sub(r";[^\n]*","",s):
    if c in "([": st.append(")" if c=="(" else "]")
    elif c in ")]":
        if not st or st.pop()!=c: sys.exit("brackets cross")
if st and not mine: sys.exit("not my file, left alone")
if st: open(sys.argv[1],"w").write(s+"".join(reversed(st))+"\n")
P
[ $? = 0 ] && "$(dirname "$0")/../../../../lab/c3/moves.sh" $1 "$f" --check | sed "s|^program 0|$(basename $f)|"
