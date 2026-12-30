"""Shared lovelace reader on ramosn's base: every scope for every definition, argument orders and equal-size spellings, for padding."""
import sys, itertools; sys.path.insert(0,'lab')
import uplc, cost
op="(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))"
cr="[open (\\ c _ (case [#unConstrData c] (\\ t (case t #headList #listData))))]"
def build(o):
    lv="(\\ l [#lookupCoin $ $ [#unValueData [#headList l]]])"
    e=lambda a,b,f:f"[#equalsData {b} {a}]" if f else f"[#equalsData {a} {b}]"
    find=f"(\\ k v c raw [(\\ w (case [#unListData raw] [w w])) (\\ s [k (\\ key rest (case {e('key','v',o['e1'])} (case rest (case c (\\ o _ t [(\\ z (case {e('[cred o]','[cred z]',o['e2'])} z)) (case t [s s])]) [s s])) (\\ _ (case c [#headList rest] v))))])])"
    F=["(case [#unConstrData [cred range]] (\\ _ #headList))","[open (\\ a _ a) [cred range]]"][o['f']]
    W=f"[cred (case (case tag [#tailList txr] [#lessThanEqualsInteger [#unIData {F}] [#unIData [#headList dl]]]) (case fields [find (\\ j [open (\\ a more [j (case [funded [lv more]] cre a)])])] range))]"
    S="(case sg [find (\\ x x) cre true])"
    defs={"open":op,"cred":cr,"lv":lv,"find":find,"funded":"[#lessThanEqualsInteger [open (\\ _ lv) [find open ref false ins]]]"}
    def L(i,b):
        for n in reversed([n for n in o['order'] if o['pos'].get(n,0)==i]): b=f"[(\\ {n} {b}) {defs[n]}]"
        return b
    b=L(6,f"(case {e(W,S,o['e3'])} unit)")
    b=f"(case [#dropList 6 txr] (\\ range sg {b}))"
    b=f"(case [#unConstrData red] (\\ tag fields {L(5,b)}))"
    b=f"(case dopt [open [open (\\ cre dl _ _ _ {L(4,b)})]])"
    b=f"(case more [open (\\ ref dopt {L(3,b)})])"
    b=f"[open [open (\\ ins txr crest (case crest (\\ red more {L(2,b)})))]]" if o['pos'].get('x')!=1 else ""
    return L(0,b)
def main():
    R=[];n=0
    for order in (("open","cred","lv","find","funded"),("open","lv","cred","find","funded"),("lv","open","cred","find","funded"),("open","cred","find","lv","funded")):
        for pl,pf,pc in itertools.product((0,2,3,4,5,6),(0,2),(0,2)):
            for pfu in (4,5,6):
                if pc>pf or pl>pfu: continue
                for e1,e2,e3,f in itertools.product((0,1),repeat=4):
                    s=build(dict(order=order,pos=dict(lv=pl,find=pf,cred=pc,funded=pfu),e1=e1,e2=e2,e3=e3,f=f)); n+=1
                    try: t=uplc.parse(s); R.append((uplc.bits(t),s))
                    except Exception as x: R.append((99999,repr(x)))
    R.sort(key=lambda r:r[0]); print(n,'tried; best bits',[r[0] for r in R[:6]],'errors',sum(r[0]==99999 for r in R)); P=[]
    for bits,s in R[:400]:
        if bits>=99999: continue
        try: r=cost.score(uplc.parse(s)); P.append((r['bytes']*44+r['mem']*.0577+r['cpu']*.0000721,r['bits'],r['bytes'],round(r['steps'],1),s))
        except Exception as x: pass
    P.sort(key=lambda r:r[0]); print(*[p[:4] for p in P[:4]],sep='\n')
    if P: open('candidates/orch/ramo3-best.src','w').write(P[0][4]+'\n')
main()
