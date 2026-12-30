"""One hand-made transaction for each check (the reference must refuse it, the program without the check lets it out), then traps for the variants."""
import sys; sys.path[:0]=["lab/r2","lab"]
import engine, gen
from tx import *
cfg=gen.load_config("round2"); REF=gen.reference(cfg); X="candidates/x10/"
D0=C(0,h28(1),I(DEADLINE)); A=100*ADA; b=addr("builder"); o=addr("other"); po=addr("poster"); H=B(b"\x07"*32)
wal=(ref(1),out("poster",50*ADA)); change=out("poster",49*ADA)
def aw(w=b, red=None, outs=None, others=(wal,), lock=None, **k):
    return Tx(cfg,[lock or Lock(5,ada=A,datum=D0,act=("raw",red or C(0,w)))],others=list(others),outs=outs or [out(w,A),change],**k)
def rf(red=C(1), datum=D0, lo=DEADLINE+1, **k): return Tx(cfg,[Lock(5,ada=A,datum=datum,act=("raw",red))],others=[wal],outs=[out("poster",149*ADA)],lo=lo,**k)
other_in=(ref(7),out("other",A,datum=C(2,D0)))
key1=(ref(1),out("poster",60*ADA))
W={
 "signer": aw(signers=(2,)), "winner-kind": aw(w=o), "winner-not-poster": aw(w=po,outs=[out("poster",A),change]),
 "one-redeemer": aw(others=[wal,other_in]), "own-ref": aw(others=[key1],outs=[out("builder",60*ADA),out("poster",99*ADA)]),
 "red-tag-award": aw(red=C(1,b)), "red-extra-fields": aw(red=C(0,b,b)), "refund-tag": rf(red=C(0)), "refund-time": rf(lo=DEADLINE),
}
T={"plain award":aw(),"plain refund":rf(),"datum hash, tag 1":aw(red=C(1,b,H),outs=[out(b,A,datum=C(1,H)),change]),"datum hash, tag 0":aw(red=C(0,b,H),outs=[out(b,A,datum=C(1,H)),change]),
 "inline datum, tag 2":aw(red=C(2,b,D0),outs=[out(b,A,datum=C(2,D0)),change]),"stored script":aw(outs=[out(b,A,script=C(0,h28(9))),change]),"tag 1 no datum":aw(red=C(1,b)),
 "script, tag 1":aw(w=o,red=C(1,o)),"script + hash":aw(w=o,red=C(0,o,H),outs=[out(o,A,datum=C(1,H)),change]),"refund tag 2":rf(red=C(2)),"refund with field":rf(red=C(1,b)),"refund tag 0":rf(red=C(0)),
 "refund no start":rf(lo=None),"treasury and gift":aw(treasury=C(0,I(5)),gift=C(0,I(6))),"award with bounds":aw(lo=DEADLINE-9,hi=DEADLINE+9),"award, end only":aw(hi=DEADLINE),
 "datum tag 1":aw(lock=Lock(5,ada=A,datum=C(1,h28(1),I(5)),act=("raw",C(0,b)))),"datum tag 3, extra":rf(datum=C(3,h28(1),I(5),b)),"datum deadline bytes, award":aw(lock=Lock(5,ada=A,datum=C(0,h28(1),h28(2)),act=("raw",C(0,b)))),
 "datum hash lock":aw(lock=Lock(5,ada=A,datum=D0,carry="hash",act=("raw",C(0,b)))),"lock stores script":aw(lock=Lock(5,ada=A,datum=D0,script=C(0,h28(9)),act=("raw",C(0,b)))),
 "no datum":aw(lock=Lock(5,ada=A,datum=None,act=("raw",C(0,b)))),"native look-alike first":None}
# a native script's coin with the lock's datum and another value, and no redeemers entry of its own
t=aw(); class_other=(ref(2),C(0,addr("other"),value(60*ADA),C(2,D0),NONE))
def native(outs):
    t=aw(outs=outs,others=[wal]); r=t.runs
    def runs():
        c=r()[0]; tx=list(c.v[1][0].v[1]); ins=list(tx[0].v); ins.insert(1,C(0,*class_other)); tx[0]=L(*ins); return [C(0,C(0,*tx),*c.v[1][1:])]
    t.runs=runs; return t
T["native look-alike first"]=native([out(b,A),change]); T["pays the look-alike's value"]=native([out(b,60*ADA),change])
# our contract as every other purpose: poster signs, and the pieces are as helpful as they can be
K=scr(OWN); kk=C(0,h28(1))
for n,p,i in [("mint",C(0,h28(OWN)),None),("withdraw",C(2,K),None),("certify reg",C(3,I(0),C(0,K,C(0,I(2)))),1),("certify, key creds",C(3,I(0),C(8,kk,kk)),1),("vote",C(4,C(1,K)),1),("propose",C(5,I(0),C(0,I(5),kk,C(6))),1)]:
    for a,r in (("award",C(0,b)),("refund",C(1))):
        t=aw(lo=DEADLINE+5); ctx=t.runs()[0]; tx=list(ctx.v[1][0].v[1]); tx[9]=M((p,r)); q=[C(0,C(0,*tx),r,p)]; t.runs=(lambda q=q:q); T[f"{n} {a}"]=t
if __name__=="__main__":
    base=engine.Program(X+"c-base.src")
    for n,t in W.items():
        m=engine.Program(X+f"UNSAFE-drop-{n}.src"); print(f"{n:20} reference {REF.answer(t.runs())}  base {base.answer(t.runs())}  without it {m.answer(t.runs())}")
    fs=sys.argv[1:]; ps=[engine.Program(f) for f in fs]
    for n,t in T.items():
        r=REF.answer(t.runs()); a=[p.answer(t.runs()) for p in ps]; print(f"{n:30} reference {r}  "+("all agree" if all(x==r for x in a) else str([(f.split('/')[-1],x) for f,x in zip(fs,a) if x!=r])))
