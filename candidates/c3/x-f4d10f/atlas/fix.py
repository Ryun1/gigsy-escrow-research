"""fix.py FILE..: closes brackets at the end of a .src when only closers are missing or spare; says where they mismatch otherwise."""
import re, sys
for f in sys.argv[1:]:
    s = open(f).read(); st = []; out = []
    for c in s.rstrip():
        if c in "([": st.append(c)
        if c in ")]":
            if not st: break
            want = ")" if st[-1] == "(" else "]"
            if c != want: print(f"{f}: at ...{''.join(out)[-50:]} wanted {want} got {c}"); c = want
            st.pop()
        out.append(c)
    for c in reversed(st): out.append(")" if c == "(" else "]")
    open(f, "w").write("".join(out) + "\n")
