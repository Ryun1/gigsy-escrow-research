from pathlib import Path
b = Path("r0-base.src").read_text()
S = "(\\ p raw (case [#unListData raw] [(\\ q [q q]) (\\ s h t (case [p h] (case t [s s]) (\\ z z)))]))"
assert S in b
OUT = "[search [#equalsData [#constrData tag [#mkCons w [#mkCons [#headList money] [#unListData (data 82d87980d87a80)]]]]] (case txr (\\ _ #headList))]"
assert OUT in b
INS = b[b.index("[search [open (\\ r res"):b.index(" ins]))")+5]
def use(s, f):
    # rewrites the three uses with f(test, list or None)
    out = OUT[8:OUT.index(" (case txr")], "(case txr (\\ _ #headList))"
    s = s.replace("[search [#equalsData poster]]", f("[#equalsData poster]", None)).replace(OUT, f(*out))
    i = s.index("[search [open (\\ r res"); j = s.index(" ins]", i)
    return s[:i] + f(s[i + 8:j], "ins") + s[j + 5:]
def w(n, s): Path(n).write_text(s)
# A: never left: the loop takes the test and itself, every use enters the running loop
A = b.replace(S, "(\\ s p h t (case [p h] (case t [s s p]) (\\ z z)))")
w("a-reenter.src", use(A, lambda t, l: f"[search search {t}]" if 0 else (f"(\\ l _ (case [#unListData l] [search search {t}]))" if l is None else f"(case [#unListData {l}] [search search {t}])")).replace("(\\ l _ (case", "(\\ l (case"))
# E: raw-tail recursion, loop applied to itself at the use
w("e-rawtail.src", use(b.replace(S, "(\\ s p d (case [#unListData d] (\\ h t (case [p h] [s s p [#listData t]] (\\ z z)))))"), lambda t, l: f"[search search {t}{' ' + l if l else ''}]"))
# F: list handed over already open: no raw binder
w("f-openlist.src", use(b.replace(S, "(\\ p [(\\ q [q q]) (\\ s h t (case [p h] (case t [s s]) (\\ z z)))])"), lambda t, l: f"(\\ l (case [#unListData l] [search {t}]))" if l is None else f"(case [#unListData {l}] [search {t}])"))
# D: each use says what a hit returns
D = b.replace(S, "(\\ k p raw (case [#unListData raw] [(\\ q [q q]) (\\ s h t (case [p h] (case t [s s]) k))]))")
D = D.replace("[search [#equalsData poster]]", "[search #headList [#equalsData poster]]").replace("[search [open (\\ r res", "[search (\\ z z) [open (\\ r res").replace("[search [#equalsData [#constrData", "[search (\\ z z) [#equalsData [#constrData")
D = D.replace("(case (case g [search #headList [#equalsData poster]]) (\\ rd _ (case", "[(\\ rd (case").replace("tag)))))))) error unit))]]))]))))]])", "tag))))) (case g [search #headList [#equalsData poster]])])) error unit))]]))]))))]])")
w("d-hitarg.src", D)
