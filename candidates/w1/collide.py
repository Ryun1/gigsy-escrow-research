"""collide.py FILE.src..: hostile copies of the poster, the payment and our own reference in every other field of the transaction.
Prints any case where a program and the reference disagree. Also says at which depth below a searched item each copy sits (Q74)."""
import sys; sys.path[:0]=["lab/r2","lab","candidates/x10"]
import engine, gen
from tx import *
cfg=gen.load_config("round2"); REF=gen.reference(cfg)
def mk(poster,payout,others_outs,refs,certs,props,votes,mint,datums,signers,own_first,red=None,lo=None):
    D0=C(0,poster,I(DEADLINE)); w=addr("builder"); own=ref(5)
    ins=[C(0,own,out("contract",100*ADA,datum=C(2,D0))),C(0,ref(1),out("poster",50*ADA,datum=C(2,C(0,own,payout))))]
    if not own_first: ins.reverse()
    red=red or C(0,w); p=C(1,own)
    rng=C(0,C(0,C(0) if lo is None else C(1,I(lo)),C(1)),C(0,C(2),C(1)))
    tx=C(0,L(*ins),L(*refs),L(*others_outs),I(200000),M(*mint),L(*certs),M(),rng,L(*signers),M((p,red)),M(*datums),B(b"\x33"*32),M(*votes),L(*props),C(1),C(1))
    return [C(0,tx,red,C(1,own,C(0,D0)))]
W=addr("builder"); A=100*ADA; PAY=out(W,A); own=ref(5); po=h28(1); dh=B(b"\x44"*32); ch=out("poster",49*ADA)
kc=lambda k:C(0,k)
def certs(k): c=kc(k); return [C(0,c,C(1)),C(1,c,C(1)),C(2,c,C(1,C(0,c))),C(3,c,C(0,k),I(2)),C(4,c,I(2)),C(5,c),C(6,c,I(2)),C(7,k,k),C(8,k,I(3)),C(9,c,c),C(10,c)]
def props(k): return [C(0,I(5),kc(k),C(6)),C(0,I(5),kc(k),C(2,M((kc(k),I(4))),C(1)))]
def votes(k): return [(C(1,kc(k)),M((C(0,B(b"\x05"*32),I(0)),C(1)))),(C(2,k),M())]
hid=out("other",7*ADA,datum=C(2,PAY)); hid2=out(W,7*ADA,datum=C(2,PAY)); hid3=out("other",7*ADA,datum=C(2,own))
decoy=[C(0,ref(61),PAY),C(0,ref(62),hid),C(0,ref(63),hid3)]
T={}
for of in (True,False):
  for pn,ph in (("key",po),("32-byte hash",dh)):
    for sn,sg in (("signed",[h28(2),ph]),("signed first",[ph,h28(2)]),("not signed",[h28(2)]),("no signer",[])):
      for on,os in (("paid",[ch,PAY]),("paid first",[PAY,ch]),("hidden in datum",[hid,hid2,hid3,ch]),("hidden then paid",[hid,hid2,PAY]),("only in reference inputs",[ch])):
        for rn,rs in (("no refs",[]),("decoy refs",decoy)):
          for xn,(ce,pr,vo,mi,da) in (("plain",([],[],[],[],[])),("copies everywhere",(certs(ph),props(ph),votes(ph),[(ph,M((B(b"x"),I(1))))],[(ph,PAY),(B(b"\x45"*32),own)]))):
            for an,rd,lo in (("award",None,None),("refund",C(1),DEADLINE+1)):
              T[f"{an}/{'lock first' if of else 'lock last'}/{pn}/{sn}/{on}/{rn}/{xn}"]=mk(ph,PAY,os,rs,ce,pr,vo,mi,da,sg,of,rd,lo)
def depths(x,d,n=0):
    if d==x: yield n; return
    kids=[] if d.k in "IB" else list(d.v[1]) if d.k=="C" else list(d.v) if d.k=="L" else [z for p in d.v for z in p]
    for k in kids: yield from depths(x,k,n+1)
if __name__=="__main__":
    ref_a={n:REF.answer(r) for n,r in T.items()}
    print(len(T),"transactions; the reference passes",sum(ref_a.values()))
    for f in sys.argv[1:]:
        p=engine.Program(f); bad=[n for n,r in T.items() if p.answer(r)!=ref_a[n]]; print(f.split("/")[-1],len(bad),"wrong",bad[:3])
    print("payment below an output item: real",list(depths(PAY,PAY)),"| inline datum",list(depths(PAY,hid)))
    print("own reference below an input item: real",list(depths(own,C(0,own,out('contract',A)))),"| inline datum",list(depths(own,C(0,ref(63),hid3))))
    # what a scan that also opens maps, or skips non-lists without a type test, would accept
    names="inputs refs outputs fee mint certs withdrawals range signers redeemers datums id votes proposals treasury donation".split()
    r=T["award/lock first/32-byte hash/not signed/only in reference inputs/decoy refs/copies everywhere"]; tx=r[0].v[1][0].v[1]
    for nm,f in zip(names,tx):
        items=list(f.v) if f.k=="L" else [z for p in f.v for z in p] if f.k=="M" else []
        hits=[what for what,t in (("poster",lambda i:i==dh),("payment",lambda i:i==PAY),("first field is own",lambda i:i.k=="C" and i.v[1][:1] and i.v[1][0]==own)) if any(t(i) for i in items)]
        if hits: print(f"  {nm} ({'list' if f.k=='L' else 'map'}) holds an item that is:",hits)
