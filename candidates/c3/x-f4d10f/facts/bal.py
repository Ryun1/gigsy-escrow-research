"""bal.py FILE.txt..: FILE.src beside each, adding the closing brackets missing at the end. Refuses a mismatch."""
import re, sys
from pathlib import Path
for f in sys.argv[1:]:
    s = Path(f).read_text(); st = []
    for i, t in enumerate(re.findall(r"[()\[\]]", re.sub(r";[^\n]*", "", s))):
        if t in "([": st.append(t)
        elif not st or st.pop() + t not in ("()", "[]"): sys.exit(f"{f}: bracket {i} doesn't match, after {i} brackets")
    Path(f).with_suffix(".src").write_text(s.rstrip() + "".join(")" if c == "(" else "]" for c in reversed(st)) + "\n")
