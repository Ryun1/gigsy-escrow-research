"""Uniform-depth search: where each access stops x which path helpers exist x hash or credential level self-award.
Lab cost only; safety is checked on the written file with check.py."""
import sys, itertools, time
from pathlib import Path
R=Path(__file__).resolve().parents[2]; sys.path[:0]=[str(R/"lab")]
import uplc, cost
B="\\"
OPT=dict(ex=(0,1),ri=("f1h","h"),ro=("v","h"),acc=("plain","g","fff","G","E","g+E","leaf","S"),lov=(0,1),hl=(0,1))
f0=lambda e:f"[f0 {e}]"
def build(o,order=None):
    a=o["acc"]; H=o["ro"]=="h"; mark="red" if (o["ex"] or H) else "datum"
    f1=(lambda e:f"[#headList [S {e}]]") if a=="S" else (lambda e:f"[f1 {e}]")
    two=(lambda e:f"[g {e}]") if a in("g","g+E") else (lambda e:f0(f0(e)))
    three=(lambda e:f"[t {e}]") if a=="fff" else (lambda e:two(f0(e)))
    G=(lambda e:f"[G {e}]") if a=="G" else (lambda e:two(f1(e)))
    if a=="leaf": two=three=lambda e:f"[L {e}]"; G=lambda e:f"[L {f1(e)}]"
    hh="hl" if o["hl"] else "#headList"
    val=(lambda e:f"[ada {e}]") if o["lov"] else (lambda e:f"[ada [#unValueData {f1(e)}]]")
    zc=G("z") if o["ri"]=="h" else two("z")
    hc=G("h")
    EQ=f"[E {f1('h')} {zc}]" if "E" in a else f"[#equalsData {hc} {zc}]"
    RI=f1("h") if o["ri"]=="f1h" else "h"; ret="h" if RI==o["ro"] else f"(case c {RI} {o['ro']})"
    d={"hl":"#headList","f0":f"({B} x (case [#unConstrData x] ({B} _ {hh})))","f1":f"({B} x [{hh} (case [#unConstrData x] ({B} _ #tailList))])",
     "S":f"({B} x (case [#unConstrData x] ({B} _ #tailList)))","g":f"({B} x {f0(f0('x'))})","t":f"({B} x {f0(f0(f0('x')))})","G":f"({B} x {f0(f0(f1('x')))})",
     "E":f"({B} x [#equalsData {two('x')}])",
     # leftmost leaf: Constr goes on, anything else stops
     "L":f"({B} x [({B} s [s s x]) ({B} s y ![#chooseData y ~[s s [f0 y]] ~y ~y ~y ~y])])",
     "ada":f"({B} o [#lookupCoin $ $ [#unValueData {f1('o')}]])" if o["lov"] else "[#lookupCoin $ $]",
     "find":f"({B} k v c raw _ [({B} w (case [#unListData raw] [w w])) ({B} s h t (case [#equalsData [k h] v] [({B} z (case c (case {EQ} z) z)) (case t [s s])] {ret}))])"}
    names=(["hl"] if o["hl"] else [])+["f0","S" if a=="S" else "f1"]+{"plain":[],"g":["g"],"fff":["t"],"G":["G"],"E":["E"],"g+E":["g","E"],"leaf":["L"],"S":[]}[a]+["ada","find"]
    order=order or names
    own="(case ins [find f0 [f0 purpose] false])"; own=f1(own) if o["ri"]=="h" else own
    K=f"({B} o (case [funded {val('o')}] {mark} [f0 o]))"
    late=f"[#lessThanEqualsInteger [#unIData {three('range')}] [#unIData {f1('datum')}]]"
    dep=1+H+(not o["ex"])                    # accessor steps from the search result to the compared thing
    rf="range" if dep==3 else "purpose"
    P=f"(case (case tag (case ins ({B} _ #tailList)) {late}) (case fields [find {K}] {rf}))"
    S=f"(case signers [find ({B} x x) [f0 datum] true])"
    if o["ex"]: S=f"[#constrData tag [#mkCons {S} nil]]"
    if a=="leaf" and not o["ex"]: C=f"[#equalsData [L {P}] {S}]"
    elif "E" in a and dep>=2: C=f"[E {f0(P) if dep==3 else P} {S}]"
    else: C=f"[#equalsData {(f0,two,three)[dep-1](P)} {S}]"
    b=f"(let (datum [f0 [f1 purpose]] funded [#lessThanEqualsInteger {val(own)}]) (case {C} unit))".replace("[f1 purpose]",f1("purpose"))
    b=f"(case [#unConstrData red] ({B} tag fields (case [#unConstrData tx] ({B} _ ins (case [#dropList 7 ins] ({B} range signers {b}))))))"
    b=f"(case (case [#unConstrData ctx] #dropList) ({B} tx rem (case rem ({B} red more (case more ({B} purpose nil {b}))))))"
    return names,f"({B} ctx (let ({' '.join(n+' '+d[n] for n in order)}) {b}))"
def main():
    t0=time.time(); out=[]
    for vs in itertools.product(*OPT.values()):
        o=dict(zip(OPT,vs))
        if o["acc"]=="leaf" and o["ex"]: continue      # a leaf forgets the credential's tag
        names,_=build(o); best=None
        for i in range(len(names)-1):
            core=[n for n in names if n!="ada"]; order=core[:i]+["ada"]+core[i:]
            for cc in (order,):
                try: s=build(o,cc)[1]; r=cost.score(uplc.parse(s))
                except NameError: continue
                except (uplc.Fail,AssertionError) as e: r=None; break
                if best is None or r["award"]<best[0]["award"]: best=(r,s)
        if best: out.append((best[0]["award"],best[0]["bits"],best[0]["steps"],o,best[1]))
        else: print("fails award",o)
    out.sort(key=lambda x:x[0]); D=Path(__file__).parent
    for ex in (0,1):
        print("EXACT" if ex else "HASH-ONLY"); seen={}
        for x in out:
            if x[3]["ex"]!=ex: continue
            a=x[3]["acc"]; n=seen[a]=seen.get(a,0)+1
            if n<=2: print("  ",x[0],x[1],round(x[2]),{k:v for k,v in x[3].items() if k!="ex"})
            if n==1: (D/f"{'exact' if ex else 'hash'}-{a}.src").write_text(x[4]+"\n")
    print(len(out),"designs",round(time.time()-t0),"s")
if __name__=="__main__": main()
