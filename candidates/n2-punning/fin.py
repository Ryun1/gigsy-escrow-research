"""Based on candidates/orch/final-e.src."""
from ramo import D, R
B = (R / "candidates/orch/final-e.src").read_text()
S0 = "(\\ g raw _ [(\\ w (case [#unListData raw] [w w])) (\\ s h t (case [g h] (case t [s s]) unit))])"
def rep(s, *ps):
    for a, b in ps: assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    return s
def out(n, s): (D / f"{n}.src").write_text(s.strip() + "\n")
# one loop starter for both walks
EACH = "(\\ l raw (case [#unListData raw] [l l]))"
def inp(s):  # inputs loop: [(\ w ..) (\ s ...)] -> [each (\ s ...) ins]
    i = s.index("[(\\ w (case [#unListData ins] [w w])) "); j = i; d = 0
    while True:
        d += {"[": 1, "(": 1, "]": -1, ")": -1}.get(s[j], 0); j += 1
        if d == 0: break
    body = s[i + len("[(\\ w (case [#unListData ins] [w w])) "):j - 1]
    return s[:i] + "[each " + body + " ins]" + s[j:]
def share(s, order):
    s = inp(s); new = "(\\ g [each (\\ s h t (case [g h] (case t [s s]) (\\ _ unit)))])"
    s = rep(s, (S0, new))
    a = "[(\\ open "; assert s.startswith(a)
    if order == 0: return "(let (each " + EACH + ") " + s + ")"
    # each just inside open / first / value
    k = {1: "[(\\ first ", 2: "[(\\ value ", 3: "[(\\ search "}[order]
    i = s.index(k); d = 0; j = i
    while True:
        d += {"[": 1, "(": 1, "]": -1, ")": -1}.get(s[j], 0); j += 1
        if d == 0: break
    return s[:i] + "(let (each " + EACH + ") " + s[i:j] + ")" + s[j:]
if __name__ == "__main__":
    out("s0-final-e", B)
    for o in range(4): out(f"s1-each-{o}", share(B, o))
