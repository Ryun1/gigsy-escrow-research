"""attack.py FILE.src..: every set of signers out of 3 keys and 2 strangers, in every order (not only sorted), against the keys (sets of up to 3 against all six orders of the keys); then datums that repeat a key or have more or fewer than three, for information.
The ledger sorts signers; since the datum's order is free, every relative order can happen with sorted signers too: so any three of seven people are the keys, in any order, with strangers below, between and above (every sixth case). Uses the exact evaluator (lab/r2/engine.py), ends endless runs as a refusal."""
import sys,json,itertools,subprocess,tempfile; from pathlib import Path
R=Path(__file__).resolve().parents[5]; sys.path[:0]=[str(R/'lab/r2'),str(R/'lab')]
import engine; from engine import D,uncbor
d=json.loads((R/'lab/c3/work/two-of-three.json').read_text()); c=uncbor(bytes.fromhex(next(r for r in d['rows'] if r['scored'])['runs'][0])); tx,red,info=c.v[1]
def ctx(sig,keys):
    g=list(tx.v[1]); g[8]=D("L",[D("B",s) for s in sig]); return D("C",(0,[D("C",(0,g)),red,D("C",(1,[info.v[1][0],D("C",(0,[D("L",[D("B",k) for k in keys])]))]))]))
def go(p,sig,keys):
    try: r=engine.run(p.f,ctx(sig,keys))
    except engine.Over: return False
    return r is not None
engine.LIMIT[0]=6000*100*engine.MEM # an accepted run here takes under 700 steps; past 6,000 it's endless, which the ledger's budget refuses
ref=Path(tempfile.mkdtemp())/'r.hex'; ref.write_text(d['ours']); ref=engine.Program(ref)
P=[bytes([i])*28 for i in (10,20,30,40,50,60,70)]
for f in sys.argv[1:]:
    subprocess.run([sys.executable,str(R/'lab/r2/tohex.py'),f],check=True,capture_output=True); p=engine.Program(Path(f).with_suffix('.hex')); n=bad=opens=0; first=None
    def one(sig,keys):
        global n,bad,opens,first
        want=len(set(sig)&set(keys))>=2; r=go(p,sig,keys); n+=1; opens+=want
        if r!=want: bad+=1; first=first or (keys,sig,want)
    for keys in itertools.permutations(P[:3]):
        for k in range(6):
            if keys==tuple(P[:3]) or k<4:
                for sig in itertools.permutations(P[:5],k): one(sig,keys)
    for t,keys in enumerate(itertools.permutations(P,3)): # sorted signers, any three keys among seven people in any order: strangers below, between and above
        for k in range(8):
            for j,sig in enumerate(itertools.combinations(P,k)):
                if (t+j)%6==0: one(sig,keys)
    print(f'{Path(f).name}: {n} tried, {opens} should open, {bad} WRONG' + (f', first keys {[k[0] for k in first[0]]} signed by {[s[0] for s in first[1]]}, should open: {first[2]}' if bad else ''))
    odd={'same':0,'opens, theirs not':0,'refuses, theirs opens':0}
    for m in range(5):
        for keys in itertools.product(P[:3],repeat=m):
            if m==3 and len(set(keys))==3: continue
            for k in range(4):
                for sig in itertools.combinations(P[:4],k): a,b=go(p,sig,keys),go(ref,sig,keys); odd['same' if a==b else 'opens, theirs not' if a else 'refuses, theirs opens']+=1
    print('   datums outside the described shape (repeats, not three keys), against the organiser\'s own:',odd)
