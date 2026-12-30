"""Credential-handling variants of ramosn's design: how cred is read, how the self-award check is made exact."""
import sys, itertools; sys.path.insert(0,'lab')
import uplc, cost
op = "(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
T="(case t #headList #listData)"
def build(o):
    CR={"poly":f"[open (\\ c _ (case [#unConstrData c] (\\ t {T})))]","hash(INEXACT)":"[open (\\ c _ (case [#unConstrData c] (\\ _ #headList)))]","fst":"[open (\\ c _ c)]","cc":"[open [open (\\ c _ _ c)]]"}
    mode=o['mode']; defs=[("open",op)]
    fst=lambda e:f"[cred {e}]"
    if mode in("poly","hash(INEXACT)"): defs.append(("cred",CR[mode])); e2=fst; W=fst; R=lambda x:f"[cre {x}]"; time="(case [#unConstrData [cred range]] (\\ _ #headList))" if o['f']==0 else "[open (\\ a _ a) [cred range]]"
    if mode=="fst": defs.append(("cred",CR["fst"])); e2=lambda e:f"[cred [cred {e}]]"; W=fst; time="[cred [cred [cred range]]]"
    if mode=="fst+cc": defs+= [("cred",CR["fst"]),("cc",CR["cc"] if o['f']==0 else "(\\ x [cred [cred x]])")]; e2=lambda e:f"[cc {e}]"; W=fst; time="[cred [cc range]]"
    if mode=="cc-inlinefst": defs.append(("cc",CR["cc"])); e2=lambda e:f"[cc {e}]"; W=lambda e:f"[open (\\ c _ c) {e}]"; time="[open (\\ c _ c) [cc range]]"
    find=f"(\\ k v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [k (\\ key rest (case [#equalsData key v] (case rest (case c (\\ o _ t [(\\ z (case [#equalsData {e2('o')} {e2('z')}] z)) (case t [s s])]) [s s])) (\\ _ (case c [#headList rest] v))))])])"
    defs+= [("find",find),("ada","[#lookupCoin $ $]")]
    S="(case sg [find (\\ x x) cre true])"
    if mode in("poly","hash(INEXACT)"): rhs=S
    else: rhs=f"[#constrData tag [#mkCons {S} nil]]"
    b=f"""(case [#equalsData {W(f"(case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData {time}] [#unIData [#headList dl]]]) (case fields [find (\\ j [open (\\ a more [j (case [funded [ada [#unValueData [#headList more]]]] {o['mark']} a)])])] range))")} {rhs}] unit)"""
    fd="[#lessThanEqualsInteger [ada [#unValueData [open (\\ _ #headList) [find open ref false ins]]]]]"
    b=f"[(\\ funded {b}) {fd}]"
    b=f"(case [#unConstrData red] (\\ tag fields (case [#dropList 6 txr] (\\ range sg {b}))))"
    b=f"(case dopt [open [open (\\ cre dl nil _ _ {b})]])"
    b=f"(case more [open (\\ ref dopt {b})])"
    b=f"[open [open (\\ ins txr crest (case crest (\\ red more {b})))]]"
    dd=dict(defs); names=[n for n,_ in defs]
    dep={"cred":["open"],"cc":["open","cred"] if o['f'] else ["open"],"find":["open"]+[n for n in("cred","cc") if n in names and f"[{n} " in find],"ada":[],"open":[]}
    out=[]
    for p in itertools.permutations(names):
        if any(x in p and p.index(x)>p.index(n) for n in p for x in dep[n]): continue
        s=b
        for n in reversed(p): s=f"[(\\ {n} {s}) {dd[n]}]"
        out.append((p,s))
    return out
def price(s):
    r=cost.score(uplc.parse(s)); return (r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721,r['bits'],round(r['steps'],1),r['bytes'])
if __name__=="__main__":
    for mode in ("poly","hash(INEXACT)","fst","fst+cc","cc-inlinefst"):
        R=[]
        for f in (0,1):
            for mark in ("cre","red"):
                for p,s in build(dict(mode=mode,f=f,mark=mark)):
                    try: R.append((*price(s),f,mark,p,s))
                    except Exception as e: R.append((1e9,repr(e)[:80],0,0,f,mark,p,s))
        R.sort(key=lambda r:r[0]); print(mode,*R[0][:7]); open('candidates/orch/ramo2-'+mode.replace('(INEXACT)','-INEXACT')+'.src','w').write(R[0][7]+'\n')
