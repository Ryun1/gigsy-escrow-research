from build import *
import itertools
W0="[(\\ w (case [#unListData raw] [w w])) (\\ s h t %s)]"
CHK="(\\ z (case c (\\ _ _ z) (case [#equalsData [cred h] [cred z]] z)))"
KV="(\\ k v raw c "+W0%("(case [#equalsData [k h] v] ["+CHK+" (case t [s s])] h)")+")"
PR="(\\ p raw c "+W0%("(case [p h] ["+CHK+" (case t [s s])] h)")+")"
def pads(t):
    # true content bits: replace each bytestring alignment pad by 1
    tot=[0]
    def f(t,at):
        k=t[0]
        if k=="con" and t[1]=="bytes":
            a=at+10; tot[0]+=(a//8+1)*8-a-1
        if k in("lam","force","delay"): f(t[1],at+4)
        elif k=="app": f(t[1],at+4); f(t[2],uplc.bits(t[1],at+4))
        elif k in("case","constr"):
            a=at+4
            if k=="case": f(t[1],a); a=uplc.bits(t[1],a)
            else: a+=8
            for b in t[2]: f(b,a+1); a=uplc.bits(b,a+1)
    f(t,24); return tot[0]
def make(order,pred,lov,win,sel,adaend=None):
    L=(lambda e:f"[ada {e}]") if lov else (lambda e:f"[ada [#unValueData [f1 {e}]]]")
    A="(\\ o [#lookupCoin $ $ [#unValueData [f1 o]]])" if lov else "[#lookupCoin $ $]"
    defs=dict(f0=F0,f1=F1,cred=CRED,ada=A,find=PR if pred else KV)
    own=("[find (\\ i [#equalsData [f0 purpose] [f0 i]]) inputs nil]" if pred else "[find f0 [f0 purpose] inputs nil]")
    sign=("(case signers [find [#equalsData [cred purpose]]])" if pred else "(case signers [find "+ID+" [cred purpose]])")
    out=(f"[find (\\ o (case [funded {L('o')}] false [#equalsData addr [f0 o]]))]" if pred else f"[find (\\ o (case [funded {L('o')}] purpose [f0 o])) addr]")
    paid="[f0 [cred ctx]]" if win else "[f0 [f0 addr]]"
    b=" ".join(f"{n} {defs[n]}" for n in order)
    return f"""(\\ ctx (let ({b})
 (case (case [#unConstrData ctx] #dropList) (\\ tx rem (case rem (\\ red more (case more (\\ purpose nil
 (case [#unConstrData red] (\\ tag fields (case (case [#unConstrData tx] #dropList) (\\ inputs rest (case [#dropList 6 rest] (\\ range signers
 (let (funded [#lessThanEqualsInteger {L("[f1 "+own+"]")}])
  (case [(case tag (case fields (\\ addr end (case end error [#equalsData [(\\ _ {paid}) (case [#tailList rest] {out})]])))
     (\\ _ (case fields error [#lessThanEqualsInteger [#unIData [f0 [f0 [f0 range]]]] [#unIData [f1 [f0 [f1 purpose]]]]])))
   {sign}] unit))))))))))))))))"""
if __name__=="__main__":
    out=[]
    for pred in(0,1):
      for lov in(0,1):
        for win in(0,1):
          bestv=None
          for order in itertools.permutations(['f0','f1','cred','ada','find']):
            s=make(order,pred,lov,win,0)
            try:t=uplc.parse(s)
            except NameError: continue
            r=cost.score(t); v=(r['award'],r['bytes'],r['bits'],r['bits']-pads(t),round(r['steps'],1),f"pred{pred} lov{lov} win{win}"," ".join(order))
            if bestv is None or v<bestv[0]: bestv=(v,s)
          out.append(bestv)
    for v,s in sorted(out): print(v)
    open(D+'/v4-best.src','w').write(min(out)[1])
    t=cost.load(D+'/base.src'); print('base true bits',uplc.bits(t)-pads(t))
