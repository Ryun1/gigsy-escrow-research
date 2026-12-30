"""Applies the lov rewrite (and strip) to every .src any session has written, with every placement of the definition, and prices the result.
Then keeps those that pass the same-key test (exact contract)."""
import re, sys, glob, contextlib, io
from resweep import *
sys.path.insert(0, str(R/"lab"))
norm = lambda s: re.sub(r"\s+([)\]])", r"\1", re.sub(r"([(\[])\s+", r"\1", re.sub(r"\s+", " ", re.sub(r";[^\n]*", "", s)))).strip()
def span(s, i):
    d = 0; j = i
    while True:
        d += s[j] in "(["; d -= s[j] in ")]"; j += 1
        if d == 0: return j
def rewrite(s, body="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])"):
    """returns the program with ada's definition dropped, its uses as [LOV x], and the places LOV can be defined"""
    m = re.search(r"\(let \(([^()]*?)(ada) \[#lookupCoin \$ \$\]", s) or re.search(r"()(ada) \[#lookupCoin \$ \$\]", s)
    if not m: return None
    a = s.index("ada [#lookupCoin $ $]"); s = s[:a]+"@@"+s[a+len("ada [#lookupCoin $ $]"):]
    n = 0
    while True:
        i = s.find("[ada [#unValueData [f1 ")
        if i < 0: break
        j = i+len("[ada [#unValueData [f1 "); k = span(s, j) if s[j] in "([" else re.compile(r"[^\s()\[\]]+").match(s, j).end()
        if s[k:k+3] != "]]]": return None
        s = s[:i]+"[lov "+s[j:k]+"]"+s[k+3:]; n += 1
    if n != 2 or re.search(r"\bada\b", s): return None
    return s, "lov "+body
def main():
    seen = set(); out = []; n = 0
    for p in glob.glob(str(R/"candidates/**/*.src"), recursive=True):
        if "r2-value" in p: continue
        try: s = norm(open(p).read())
        except Exception: continue
        if s in seen: continue
        seen.add(s)
        try: x = rewrite(s)
        except Exception: continue
        if not x: continue
        s2, d = x; best = None; vs = [s2.replace("@@", d)]
        bare = re.sub(r"\(let \(\s*\)\s*", "(let () ", re.sub(r" ?@@ ?", " ", s2)); first = bare.find("[lov ")
        for m in re.finditer(r"\(let \(", bare[:first]):                      # into any other let block that encloses both uses
            q = m.end(); vs.append(bare[:q]+d+" "+bare[q:])
            e = span(bare, q-1)-1; vs.append(bare[:e]+" "+d+bare[e:])
        for m in re.finditer(r"\(\\ [^()\[\]]*? (?=[(\[])", bare[:first]): q = m.end(); e = span(bare, q); vs.append(bare[:q]+"(let ("+d+") "+bare[q:e]+")"+bare[e:])
        for v in vs:
            try: t = uplc.parse(v); b = uplc.bits(t)
            except Exception: continue
            if best is None or b < best[0]: best = (b, t, v)
        if not best: continue
        n += 1
        try: c = cost.score(best[1]); base = cost.score(uplc.parse(s))
        except Exception: continue
        out.append((c["award"], c["bits"], round(c["steps"], 1), base["award"], base["bits"], p.split("candidates/")[1], best[2]))
    out.sort(key=lambda x: x[0]); print(len(seen), "programs seen,", len(out), "rewritten and priced")
    sys.path.insert(0, str(R/"candidates/lead-b")); return out
if __name__ == "__main__":
    out = main(); import subprocess, tempfile
    print("cheapest overall"); [print("  ", *o[:-1]) for o in out[:6]]
    gain = [o for o in out if o[0] < o[3]]; print(len(gain), "programs get cheaper with lov"); [print("  ", *o[:-1]) for o in gain[:10]]
    k = 0
    for o in out:
        if o[0] > 13260 or k >= 8: break
        (H/"tmp.src").write_text(o[-1]); r_ = subprocess.run([sys.executable, str(R/"candidates/lead-b/samekey.py"), str(H/"tmp.src")], capture_output=True, text=True).stdout.strip()
        if " 0 differences" in r_: k += 1; print("EXACT", *o[:-1])
