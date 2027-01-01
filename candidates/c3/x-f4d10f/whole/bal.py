#!/usr/bin/env python3
"""bal.py FILE.src..: rewrites a file whose closing brackets are missing or left over at the very end"""
import sys, re
for f in sys.argv[1:]:
    s = open(f).read().rstrip(); st = []; out = []
    for ch in s:
        if ch in "([": st.append(ch)
        elif ch in ")]":
            if not st: break
            assert (st[-1] + ch) in ("()", "[]"), (f, "".join(out)[-60:]); st.pop()
        out.append(ch)
    open(f, "w").write("".join(out) + "".join(")" if c == "(" else "]" for c in reversed(st)) + "\n")
