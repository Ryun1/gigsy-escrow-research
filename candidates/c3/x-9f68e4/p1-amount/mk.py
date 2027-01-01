"""mk.py [NAME..]: writes the variants of the shop and the swap into v/, prices each (lab/r2/engine, before rounding), and runs moves.sh --check on it.
Every file is `[(\\ o [o [o (\\ _ t i ..)]]) o]`, as the best ones. V[contract, name] = (text, item, note)."""
import sys, json, subprocess; from pathlib import Path; sys.setrecursionlimit(100000)
H=Path(__file__).resolve().parent; R=H.parents[3]; sys.path[:0]=[str(R/"lab/c3"),str(R/"lab/r2"),str(R/"lab")]
import engine; from engine import uncbor
O=r"(\ k x (case (case [#unConstrData x] #dropList) k))"
OUTS="[#unListData (case t (\\ _ #headList))]"
PICK="(case [#unMapData [#headList [#dropList 8 t]]] (\\ _ #chooseList))"
G=f"(case v {PICK})"; EQ="[#equalsData a m]"; MISS={"shop":"[(case r s) s]","swap":"(case r [s s])"}
def loop(k,test,hit="unit",F=None,bind="a v r"):
    """the loop of that contract's best program round one test"""
    if k=="shop": return f"[(\\ s [(case {OUTS} s) s]) [o (\\ {bind} s {F or f'(case {test} {MISS[k]} {hit})'})]]"
    return f"[(\\ s (case {OUTS} [s s])) (\\ s [o (\\ {bind} {F or f'(case {test} {MISS[k]} {hit})'})])]"
def std(body,h=(),junk="_ _ _",dat="m f"):
    p=f"[(\\ o [o [o (\\ _ t i (case [#tailList i] [o [o [o (\\ {dat} {junk} {body})]]]))]]) {O}]"
    for n,d in h: p=f"[(\\ {n} {p}) {d}]"
    return p
def amt(k,val=G,op="#lessThanEqualsInteger"):
    if k=="shop": return f"[{op} [#unIData [#headList f]] [#lookupCoin $ $ [#unValueData {val}]]]"
    return f"(case f (\\ p g [{op} [#unIData (case g (\\ _ #headList))] [#lookupCoin [#unBData p] [#unBData [#headList g]] [#unValueData {val}]]]))"
AND=lambda A: f"(case {EQ} false {A})"
V={}
def add(k,n,text,item,note): V[k,n]=(text,item,note)
exec((H/"variants.py").read_text())
sys.path.insert(0,str(R/"candidates/c3/x-f4d10f/atlas")); import tool, uplc
ROWS={}
def rows(k):
    if k not in ROWS:
        r=[x for x in json.load(open(R/f"lab/c3/work/{k}.json"))["rows"] if x["runs"]]; s=[x for x in r if x["scored"]]; o=[x for x in r if not x["scored"]]
        ROWS[k]=s+o[::7]   # the scored ones and every seventh of the others: for programs moves.sh can't read
    return ROWS[k]
def price(k,f,full=False):
    """bits, steps and price before rounding on the judge's own machine (scalus); full: also wrong answers on a seventh of the cases"""
    t=uplc.parse(f.read_text()); h=tool.hexof(t); R_=rows(k) if full else [x for x in rows(k) if x["scored"]]; res=iter(tool.vm([dict(hex=h,args=[c]) for x in R_ for c in x["runs"]])); m=c=0; n=0; bad=[0,0]
    for x in R_:
        y=[next(res) for _ in x["runs"]]; ok=all(z["ok"] for z in y)
        if x["scored"]:
            if not ok: return dict(err="refuses a scored transaction: "+str([z.get("why") for z in y])[:150])
            n+=1; m+=sum(z["mem"] for z in y); c+=sum(z["cpu"] for z in y)
        if ok!=bool(x["want"]): bad[ok]+=1
    b=uplc.bits(t); z=uplc.size(t); return dict(price=round(44*z+m/n*.0577+c/n*.0000721,2),bits=b,run=round(m/n*.0577+c/n*.0000721,1),**(dict(cases=len(R_),opens=bad[1],refuses=bad[0]) if full else {}))
if __name__=="__main__":
    (H/"v").mkdir(exist_ok=True)
    for (k,n),(t,item,note) in V.items():
        if len(sys.argv)>1 and not any(a in f"{k}-{n}" for a in sys.argv[1:]): continue
        f=H/"v"/(("UNSAFE-" if n.startswith("UNSAFE-") else "")+f"{k}-{n.replace('UNSAFE-','')}.src"); f.write_text(t+"\n")
        try: r=price(k,f)
        except AssertionError as e: print(item,f.name,'DOES NOT PARSE',e); continue
        c=subprocess.run(["bash",str(R/"lab/c3/moves.sh"),k,str(f),"--check"],capture_output=True,text=True); c=(c.stdout+c.stderr).strip().splitlines(); w=c[-1].split("|")[-1].strip() if c and " wrong" in c[-1] else ""
        if not w: r=price(k,f,True); w=f"{r.get('cases')} cases on the judge's machine: lets out {r.get('opens')}, refuses {r.get('refuses')}"
        print(f"{item} | {f.name} | {r.get('price',r.get('err'))} | {r.get('bits')} | {r.get('run')} | {w} | {note}",flush=True)
