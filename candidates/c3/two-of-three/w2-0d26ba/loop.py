"""What k5 does when two keys are missing: for every set of signers made of the three keys and some others, does it open, and how many steps before it stops (none: it never ends, so the budget refuses it).
Also malformed datums with repeated keys, for information."""
import sys,json,itertools; from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path[:0]=[str(R/'lab/r2'),str(R/'lab')]
import engine; from engine import D,uncbor,MEM
d=json.loads((R/'lab/c3/work/two-of-three.json').read_text()); c=uncbor(bytes.fromhex(next(r for r in d['rows'] if r['scored'])['runs'][0]))
p=engine.Program(Path(sys.argv[1])); tx,red,info=c.v[1]
def ctx(sig,keys):
    g=list(tx.v[1]); g[8]=D("L",[D("B",s) for s in sorted(sig)]); some=D("C",(0,[D("L",[D("B",k) for k in keys])])); return D("C",(0,[D("C",(0,g)),red,D("C",(1,[info.v[1][0],some]))]))
def go(sig,keys):
    try: r=p.f(ctx(sig,keys)) if False else engine.run(p.f,ctx(sig,keys))
    except engine.Over: return "endless"
    return "refused" if r is None else "opens"
B=[bytes([i])*28 for i in range(1,6)]; bad=0; seen={}
for keys in itertools.permutations(B,3):
    for n in range(0,6):
        for sig in itertools.combinations(B,n):
            want=len(set(sig)&set(keys))>=2; r=go(sig,keys); k=(len(set(sig)&set(keys)),r); seen[k]=seen.get(k,0)+1; bad+=(r=="opens")!=want
print("three different keys, every order, every set of up to 5 signers: (keys that signed, what happens): count", seen, "wrong:", bad)
o={}
for keys in [(0,0,1),(0,1,0),(1,0,0),(0,0,0)]:
    for sig in [(),(0,),(1,),(2,),(0,1)]:
        o[keys,sig]=go([B[i] for i in sig],[B[i] for i in keys])
print("repeated keys (not the described datum):",o)
