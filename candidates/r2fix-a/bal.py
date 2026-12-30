"""bal.py FILE..: rewrite the tail of closing parens so a hand-written .src balances, then price it."""
import re, sys; from pathlib import Path; import os; sys.argv.insert(1, os.environ.get("V", "a"))
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "lab")); sys.path.insert(0, str(Path(__file__).parent)); import check; cost, uplc = check.cost, check.uplc
for p in sys.argv[2:]:
    s = Path(p).read_text().rstrip(); body = re.sub(r"[)\s]+$", "", s); st = []
    for i, c in enumerate(re.sub(r";[^\n]*", lambda m: " " * len(m[0]), body)):
        if c in "([": st.append((c, i))
        elif c in ")]":
            o, j = st.pop(); assert (o == "(") == (c == ")"), body[j:i + 1][:200]
    Path(p).write_text(body + "\n" + "".join(")" if o == "(" else "]" for o, _ in reversed(st)) + "\n")
    try: s = cost.score(cost.load(p)); print(Path(p).name, s["award"], s["bytes"], "bytes", s["bits"], "bits", s["mem"], s["cpu"], round(s["steps"], 1), "steps")
    except uplc.Fail: print(Path(p).name, "FAILS a priced award", uplc.size(cost.load(p)))
