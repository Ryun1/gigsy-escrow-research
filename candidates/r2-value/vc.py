"""valueContains designs. The lock's value is first cut down to its first entry, which the ledger always makes ADA,
so tokens in the lock cannot change the answer."""
from v import *
sys.path.insert(0, str(H/"lab")); import cost, uplc
def strip(v): return "[#mapData [#mkCons [#headList [#unMapData "+v+"]] [#mkNilPairData unit]]]"
V = {}
def base(lockdata): return r(B, (" "+ADA, ""), (FUN, "locked [#unValueData "+lockdata+"]"), (PK, "[#valueContains [#unValueData [f1 o]] locked]"))
V["vc-strip"] = base(strip("[f1 "+OWN+"]"))
V["vc-strip-ff"] = r(V["vc-strip"], ("find (\\ k", "ff (\\ x [f0 [f0 x]]) find (\\ k"), (CHK, "[#equalsData [ff [f1 h]] [ff z]]"), ("[f0 [f0 [f0 range]]]", "[ff [f0 range]]"), (T, "[ff (case (case tag"), ("purpose))]]", "purpose))]"))
V["vc-NOT-EQUIVALENT-tokens"] = base("[f1 "+OWN+"]")
if __name__ == "__main__":
    for n, s in V.items():
        p = H/(n+".src"); p.write_text(s)
        o = subprocess.run([sys.executable, str(H/"lab/cost.py"), str(p), *sys.argv[1:]], capture_output=True, text=True); print(n.ljust(26), o.stdout.strip() or o.stderr[-300:])
