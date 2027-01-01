"""census.py: every builtin (tags 0 to 100), with 0..n-1 of its arguments given first, as the branch of `case` or as a hit handler.
Works out by type which can take what waits, says what the whole computes and when it fails, and runs each on the judge's machine. Writes table.md."""
import sys, itertools, json
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / "x-f4d10f/atlas"))
from tool import *
# type letters: I number, O bool, U unit, B bytes, S string, D Data, L list of Data, M list of pairs (a map), P pair number+list, E pair Data+Data (a map's entry), V Value, A array, F a function, G/H/R curve points, * anything, l any list, p any pair
SIG = {0:"II>I",1:"II>I",2:"II>I",3:"II>I",4:"II>I",5:"II>I",6:"II>I",7:"II>O",8:"II>O",9:"II>O",10:"BB>B",11:"IB>B",12:"IIB>B",13:"B>I",14:"BI>I",15:"BB>O",16:"BB>O",17:"BB>O",18:"B>B",19:"B>B",20:"B>B",21:"BBB>O",22:"SS>S",23:"SS>O",24:"S>B",25:"B>S",
 26:"O**>*",27:"U*>*",28:"S*>*",29:"p>1",30:"p>2",31:"l**>*",32:"el>l",33:"l>h",34:"l>l",35:"l>O",36:"D*****>*",37:"IL>D",38:"M>D",39:"L>D",40:"I>D",41:"B>D",42:"D>P",43:"D>M",44:"D>L",45:"D>I",46:"D>B",47:"DD>O",48:"DD>E",49:"U>L",50:"U>M",51:"D>B",52:"BBB>O",53:"BBB>O",
 54:"GG>G",55:"G>G",56:"IG>G",57:"GG>O",58:"G>B",59:"B>G",60:"BB>G",61:"HH>H",62:"H>H",63:"IH>H",64:"HH>O",65:"H>B",66:"B>H",67:"BB>H",68:"GH>R",69:"RR>R",70:"RR>O",71:"B>B",72:"B>B",73:"OII>B",74:"OB>I",75:"OBB>B",76:"OBB>B",77:"OBB>B",78:"B>B",79:"BI>O",80:"BLO>B",81:"II>B",82:"BI>B",83:"BI>B",84:"B>I",85:"B>I",86:"B>B",87:"III>I",
 88:"Il>l",89:"A>I",90:"l>A",91:"AI>h",92:"LL>G",93:"LL>H",94:"BBIV>V",95:"BBV>I",96:"VV>V",97:"VV>O",98:"V>D",99:"D>V",100:"IV>V"}
NAME = {52:"verifyEcdsaSecp256k1Signature",53:"verifySchnorrSecp256k1Signature",55:"g1_neg",56:"g1_scalarMul",57:"g1_equal",58:"g1_compress",59:"g1_uncompress",60:"g1_hashToGroup",61:"g2_add",62:"g2_neg",63:"g2_scalarMul",64:"g2_equal",65:"g2_compress",66:"g2_uncompress",67:"g2_hashToGroup",68:"millerLoop",69:"mulMlResult",70:"finalVerify",93:"g2_multiScalarMul"}
F = {26:1,27:1,28:1,29:2,30:2,31:2,32:1,33:1,34:1,35:1,36:1,88:1,89:1,90:1,91:1}
nm = lambda n: NAME.get(n) or ALL[n]
for n, s in SIG.items(): uplc.ARITY[ALL[n]] = len(s.split(">")[0])
# what can wait: name, types in order (first is eaten first), the names, how it comes about
CELLS = [("list cell", "DL", ["h", "t"], "case on a list, or an opener's hand-over"), ("record", "IL", ["tag", "fields"], "case on [#unConstrData x]"), ("map cell", "EM", ["entry", "rest"], "case on a map"), ("entry", "DD", ["key", "value"], "case on a map's entry"),
 ("one Data", "D", ["d"], "a value left waiting"), ("one list", "L", ["l"], "a tail, or a leftover []"), ("one function", "F", ["k"], "a continuation left waiting")]
MORE_ = [("", []), ("L", ["l2"]), ("F", ["k"]), ("D", ["d2"]), ("LL", ["l2", "l3"])]
def fit(t, x): return t == "*" or t == x or t == "l" and x in "LM" or t == "p" and x in "PE" or t == "e" and x in "DE" or t == "h"
def res(sig, a):
    """type of the result; ok says whether the list builtin's element and list agree"""
    A, r = sig.split(">")
    if r == "l": x = a[A.index("l")]; return x, not (A == "el" and (a[0], x) not in (("D", "L"), ("E", "M")))
    if r == "h": x = a[0]; return ("E" if x == "M" else "D"), True
    if r == "1": return ("I" if a[0] == "P" else "D"), True
    if r == "2": return ("L" if a[0] == "P" else "D"), True
    if r == "*": return "/".join(sorted({x for x, t in list(zip(a, A))[(1 if A[0] != "*" else 0):] if t == "*"})), True
    return r, True
MEAN = {26:"{1} if {0}, else {2}",27:"{1}",28:"{1}",31:"{1} if {0} is [], else {2}",32:"{0} put before {1}",33:"head of {0}",34:"tail of {0}",35:"is {0} []",36:"by the kind of {0}: record {1}, map {2}, list {3}, number {4}, bytes {5}",37:"record with tag {0}, fields {1}",47:"{0} = {1}",48:"pair ({0}, {1})",88:"{1} without its first {0}",90:"{0} as an array",91:"element {1} of {0}",89:"length of {0}"}
FAIL = {33:"{0} = []",34:"{0} = []",91:"{1} out of range",42:"{0} not a record",43:"{0} not a map",44:"{0} not a list",45:"{0} not a number",46:"{0} not bytes",99:"{0} not a Value in ledger form",3:"{1} = 0",4:"{1} = 0",5:"{1} = 0",6:"{1} = 0",11:"{0} outside 0..255",14:"{1} out of range",79:"{1} out of range",81:"{0} < 0 or > 8192, {1} outside 0..255",73:"a number < 0",87:"modulus < 1",94:"a key over 32 bytes"}
VALS = {"I":"2","O":"true","U":"unit","B":"(bytes 0102)","D":"(data d8799f0102ff)","L":"[#unListData (data 9f0102ff)]","M":"[#unMapData (data a141aa01)]","V":"[#unValueData (data a0)]","F":"(\\ z z)","P":"[#unConstrData (data d8799f0102ff)]","E":"[#mkPairData (data 01) (data 02)]","A":"[#listToArray [#unListData (data 9f0102ff)]]"}
def bits_(n, giv): return 11 + 4 * F.get(n, 0) + 16 * giv
rows = []; tot = 0; refuse = 0
for n in range(101):
    A = SIG[n].split(">")[0]
    for k in range(len(A)):
        need = A[k:]
        for (cn, ct, cv, how), (mt, mv) in itertools.product(CELLS, MORE_):
            st, sv = ct + mt, cv + mv; tot += 1
            if len(st) > 4 or cn.startswith("one") and len(mt) > 1: continue
            # given arguments: types as asked; polymorphic ones can be anything
            use = min(len(need), len(st))
            if use < len(ct): 
                pass
            if not all(fit(t, x) for t, x in zip(need, st)): refuse += 1; continue
            given = [dict(l="L", p="P", e="D", h="D").get(t, t) for t in A[:k]]
            left = st[use:]
            if len(need) > len(st): out = "waits for " + ",".join(need[len(st):]); ok = True
            else:
                out, ok = res(SIG[n], given + list(st[:use]))
                if not ok: refuse += 1; continue
                if left and not ("*" in out or "F" in out): refuse += 1; continue      # a constant meets the next argument
            if len(st) > len(need) + (mt != "") * 0 and mt and use <= len(ct) and "*" not in A: continue
            rows.append((n, k, cn, st, sv, how, out, left, given))
seen = {}; keep = []
for r in rows:
    n, k, cn, st, sv, how, out, left, given = r
    if r[3][:len(SIG[n].split(">")[0]) - k + len(left)] != r[3]: continue
    keep.append(r)
# run each once
jobs = []; src = []
for n, k, cn, st, sv, how, out, left, given in keep:
    A = SIG[n].split(">")[0]; g = "".join(" " + VALS.get("F" if t == "*" else t, "unit") for t in given); f = f"[#{ALL[n]}{g}]" if g else f"#{ALL[n]}"
    head = dict(DL="[#unListData (data 9f0102ff)]", IL="[#unConstrData (data d8799f0102ff)]", EM="[#unMapData (data a141aa01)]", DD="[#mkPairData (data 01) (data 02)]").get(st[:2]) if cn in ("list cell", "record", "map cell", "entry") else None
    e = f"(case {head} {f})" if head else f
    for t in st[2:] if head else st: e = f"[{e} {VALS[t]}]"
    src.append(e)
    try: jobs.append(dict(hex=hexof(f"(\\ c [(\\ x unit) {e}])"), args=["00"]))
    except Exception as x: jobs.append(dict(hex="00", args=["00"]))
out_ = vm(jobs); base = price(vm([dict(hex=hexof("(\\ c [(\\ x unit) unit])"), args=["00"])])[0])
L = []; good = 0
for (n, k, cn, st, sv, how, o, left, given), r, e in zip(keep, out_, src):
    A = SIG[n].split(">")[0]; names = [f"g{i+1}" for i in range(k)] + sv + ["?"] * 6
    m = MEAN.get(n, nm(n) + "(" + ", ".join("{%d}" % i for i in range(len(A))) + ")").format(*names[:len(A)] + ["?"] * 6); f = FAIL.get(n, "").format(*names[:len(A)] + ["?"] * 6)
    if left: m = f"({m}) applied to {', '.join(sv[len(st)-len(left):])}"
    good += r["ok"]; L.append(dict(tag=n, name=nm(n), given=k, cell=cn, waits=st, result=o, means=m, fails=f, bits=bits_(n, k), ran=r["ok"], why=(r.get("why") or "")[:70]))
json.dump(L, open(H / "table.json", "w"), indent=0)
print(tot, "combinations;", refuse, "refused by type;", len(L), "fit;", good, "ran"); 
for x in L:
    if not x["ran"]: print("typed right but failed:", x["name"], x["given"], x["waits"], x["why"])
