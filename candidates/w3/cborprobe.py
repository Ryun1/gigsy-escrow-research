"""The bytes serialiseData writes, on the judge's machine, compared with the kit engine's cbor(); then two programs on the 12 priced awards, judge against engine."""
import sys,subprocess; sys.path[:0]=["candidates/w3","lab/r2","lab"]
import ext3,engine,gen,price,uplc,tohex
D=engine.D; I=lambda n:D("I",n); B=lambda b:D("B",b); C=lambda t,*f:D("C",(t,list(f))); L=lambda *x:D("L",list(x)); M=lambda *x:D("M",list(x))
k=b"\x11"*28; K=lambda t,h:C(t,B(h)); A=lambda c:C(0,c,C(1)); pre=bytes.fromhex("d8799fd8799fd8799f581c")
cases={"redeemer, key":C(0,A(K(0,k))),"redeemer, script":C(0,A(K(1,k))),"Constr 0 []":C(0),"Constr 1 []":C(1),"[]":L(),"[[]]":L(L()),"{}":M(),"{1:2}":M((I(1),I(2))),
 **{f"Constr {t} [0]":C(t,I(0)) for t in (6,7,127,128,300,2**32,2**64-1)},"Constr 7 []":C(7),"Constr 128 []":C(128),
 **{f"integer {n}":I(v) for n,v in {"23":23,"24":24,"255":255,"65536":65536,"2^32":2**32,"2^64-1":2**64-1,"2^64":2**64,"-1":-1,"-25":-25,"-2^64":-2**64,"-2^64-1":-2**64-1,"2^520":2**520}.items()},
 **{f"{n} bytes":B(b"\x07"*n) for n in (0,23,24,28,64,65,128,129,200)},
 "29-byte key":C(0,A(K(0,k+b"\x22"))),"27-byte key":C(0,A(K(0,k[:27]))),"bytes holding the prefix":B(pre+k),"redeemer Constr 0 [bytes holding a fake tail]":C(0,B(pre[3:]+k)),"redeemer Constr 7 [address]":C(7,A(K(0,k)))}
def hexof(s): return tohex.tohex(s)
def run(rows):
    o=subprocess.run(["node","lab/r2/vm.mjs"],input="\n".join(" ".join(r) for r in rows)+"\n",capture_output=True,text=True,check=True).stdout.split("\n"); import json; return [json.loads(x) for x in o if x]
arg=hexof("(\\ p (case (case [#unConstrData p] (\\ _ f f)) (\\ x r (case [#equalsByteString [#serialiseData x] [#unBData [#headList r]]] error unit))))")
bad=hexof("(\\ p (case (case [#unConstrData p] (\\ _ f f)) (\\ x r (case [#equalsByteString [#serialiseData x] [#unBData [#headList r]]] unit error))))")
rows=[]
for i,(n,x) in enumerate(cases.items()):
    a=engine.cbor(C(0,x,B(engine.cbor(x)))).hex(); rows+= [(f"{i}=",arg,a),(f"{i}!",bad,a)]
r=run(rows); wrong=0
for i,(n,x) in enumerate(cases.items()):
    ok=r[2*i][1] is True and r[2*i+1][1] is False; wrong+=not ok; h=engine.cbor(x).hex(); print("same" if ok else "DIFFERENT "+str(r[2*i]),f"{n:48}",h if len(h)<84 else h[:60]+f"..{h[-6:]} ({len(h)//2} bytes)")
print(wrong,"differences in",len(cases))
cfg=gen.load_config("round2"); aw,_=price.contexts(cfg)
for f in sys.argv[1:]:
    p=engine.Program(f); hx=tohex.tohex(open(f).read()); d=0; tot=0; js=run([(str(i),hx,engine.cbor(c).hex()) for i,t in enumerate(aw) for c in t])
    for j,c in zip(js,[c for t in aw for c in t]):
        m,cpu=engine.units(engine.run(p.f,c)); d+= (j[1],j[2],j[3])!=(True,m,cpu); tot+=j[2]*.0577+j[3]*.0000721
    print(f, "judge and engine differ on",d,"of",len(js),"priced awards; judge's own award",round(p.size*44+tot/len(js)))
