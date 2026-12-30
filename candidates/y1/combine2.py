"""combine.py [N]: joins ends-award and ends-refund into designs and counts the glue bits. Constant kept ('c') or built without it ('s')."""
import pickle, sys
from pathlib import Path
H=Path(__file__).resolve().parent; A=pickle.load(open(H/"out/ends2-award.pkl","rb")); R=pickle.load(open(H/"out/ends2-refund.pkl","rb"))
END=dict(E1=21,E0=16,EU=0); out=[]
def key(s): return tuple(s)
for ((sa,E,ma),(ba,ta)),world in [(x,w) for x in A.items() for w in (("s",) if x[0][0][0]=="-" else ("c","n"))]:
    S=sa[1:]
    for nn in range(4):
        if nn and S[-nn:]!=("nil",)*nn: break
        # the last nn [] come free from the shell, each saving a binder; the others are explicit
        W=[x for x in S[:len(S)-nn] if x not in("rest","M","h")]; m="h" if "h" in S else "rest" if "rest" in S else "M" if "M" in S else "var"
        for sel in("fields","tag"):
            # credential tag dropped (redeemer tag = constructor), or credential tag = constructor
            for kt in((19,"drop"),(4,"ctor")):
                known="k" if sel=="tag" or kt[1]=="drop" else "t"
                if world=="n":      # NoDatum = Constr tag [] proves the tag, so the credential tag can be the payment's
                    if kt[1]=="drop" or sel=="tag" or nn>2: continue
                    known="k"
                if ma.rstrip("x")!=known: continue
                mr="f" if sel=="fields" else "t"
                base=END[E]+4*(3-nn)+sum(dict(unit=14,fn=12,false=15).get(x,16) for x in W)+kt[0]+(18 if sel=="tag" else 0)+dict(h=6,rest=10,M=4,var=14)[m]+(4 if world=="s" else 0)
                left=("nil","one","cons") if world=="c" else ("nil",)
                # refund: the range waits (what comes before it is dropped by lambdas), or it is named
                rs=[]
                k=(left+S,E,mr)
                if k in R: rs.append((16+R[k][0],"named: "+R[k][1]))
                for i,x in enumerate(S[:len(S)-nn]):
                    if x=="range":
                        k=(left+S[i+1:],E,mr)
                        if k in R: rs.append((4*i+R[k][0],f"waits, {i} dropped: "+R[k][1]))
                for br,tr in rs: out.append((base+ba+br,world,E,sel,kt[1],nn,S,ta,tr))
out.sort(key=lambda x:x[0]); N=int(sys.argv[1]) if len(sys.argv)>1 else 25
for w in "csn":
    print({"c":"constant kept","s":"no constant, extra in the datum","n":"no constant, NoDatum = Constr tag [], extra waits"}[w]); 
    for o in [o for o in out if o[1]==w][:N]: print(*o)
