"""layout.py: the base with its checks moved around the Data constant, to find the cheapest alignment"""
import itertools,sys
from mk import C,H
sys.path.insert(0,str(H.parent.parent/"lab")); import uplc
def expand(e):
    s="{TOP}"
    while "{" in s:
        for k,v in e.items(): s=s.replace("{"+k+"}",v)
    return s
kf={"kt":"(case [#unConstrData @] (\\ kt (case kt #headList)))","dr":"[#headList (case [#unConstrData @] #dropList)]"}
first={"F":("F [O (\\ a _ a)] ","[F w]"),"noF-in":("","[[O (\\ a _ a)] w]"),"noF-out":("","c")}
swap={"kp":"[#equalsData KEY poster]","pk":"[#equalsData poster KEY]"}
pos=["early","ins","outs","none"]
out=[]
for (kn,k),(fn,(fd,cx)),(sn,sw),ps,lt in itertools.product(kf.items(),first.items(),swap.items(),["early","T","T1","K","v","w","ins","outs"],["lam","chain"]):
    if fn!="F" and lt=="lam": continue
    if fn=="F" and lt=="chain" : continue
    def chk(x):
        q="(case "+sw.replace("KEY",k.replace("@",cx))+" "+x+")"
        return "[[O (\\ c _ "+q+")] w]" if fn=="noF-out" else q
    e=dict(C); e["DEFS"]=e["DEFS"].replace("F [O (\\ a _ a)] ",fd)
    st="[#unIData st]"
    ref="(case {LE} tag)" if lt=="lam" else "[[O [O [O (\\ st _ _ _ (case [#lessThanEqualsInteger [#unIData st] {DL}] tag))]]] range]"
    g=lambda p,x: chk(x) if p==ps else x
    e.update(BODY="(case [#unConstrData red] (\\ tag fs (case fs (\\ w "+g("early","[S {T} "+g("ins","ins")+"]")+") "+ref+")))",
      ONE="(case [#unMapData rd] (\\ _ "+g("T1","[S {T2} "+g("outs","{OUTS}")+"]")+"))",
      T2="[#equalsData [#constrData tag [#mkCons "+g("w","w")+" [#mkCons "+g("v","{VAL}")+" "+g("K","{K}")+"]]]]")
    s=expand(e)
    if ps=="T": s=s.replace("(case res [O","(case "+chk("res")+" [O")
    t=uplc.parse(s); b=uplc.bits(t); n="-".join((kn,fn,sn,ps,lt)); out.append((uplc.size(t),-(8-b%8),n)); (H/"lay"/f"UNSAFE-{n}.src").write_text(s+"\n")
out.sort(); print(*out[:14],sep="\n")
