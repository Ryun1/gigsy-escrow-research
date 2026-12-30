"""marks.py: two- and three-place cuts on a4 (one hole) and the same cuts on e1 (exact, the control). [100j R] is region j, [2000 K] a kept part."""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[1]; sys.path[:0]=[str(R/"candidates/x8"),str(R/"lab")]
import tok, uplc
def rep(s,*ps):
    for a,b in ps: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    return s
A=(R/"candidates/w16/UNSAFE-a4-ktslot.src").read_text(); E=(R/"candidates/r3-orch/snap6-built.src").read_text()
KEY="(case [#unConstrData w] (\\ _ #headList))"
def cuts(s,slot,end,ret):
    st=lambda j:(slot,f"[{1000+j} {slot}]")
    def endc(j):                                   # the award's last case, its comparison kept
        i=s.index("(case [#equalsData"); 
        k=s.index(end,i); body=s[i+6:k-1]; return (s[i:k+len(end)+1],f"[{1000+j} (case [2000 {body}] {end})]")
    kt=(KEY,f"[1001 {KEY}]"); rt=(ret,f"[1001 {ret}]")
    def two(e,x):                                  # the slot sits inside the ending's kept part
        return rep(rep(s,e),x)
    return {"end-slot":two(endc(1),st(2)),"key-slot":rep(s,kt,st(2)),"ret-slot":rep(s,rt,st(2)),"slot2":rep(s,("[#mkCons "+slot+" closed]",f"[1001 [#mkCons [1002 {slot}] closed]]"))}
S={}
for n,(s,slot,end) in {"a4":(A,"[#constrData kt extra]","#tailList"),"e1":(E,"[#constrData tag nil]","#chooseList")}.items():
    r="(case [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]] tag)"; r2="(case [2000 [#lessThanEqualsInteger [#unIData s] [#unIData [#headList dl]]]] tag)"
    c=cuts(s,slot,end,r); c["ret-slot"]=c["ret-slot"].replace(r,r2)
    for k,t in c.items(): S[f"{n}-{k}"]=t
(H/"marks").mkdir(exist_ok=True)
for k,s in S.items():
    t=uplc.parse(s); (H/"marks"/f"{k}.tok").write_text(" ".join(tok.tok(t))+"\n"); print(k,"ok")
