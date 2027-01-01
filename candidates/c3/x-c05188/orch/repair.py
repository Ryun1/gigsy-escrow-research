"""Puts a cut-out check back anywhere in each layout, with coord-f46f26/repair. One run at a time. Usage: repair.py CUT [CUT..] (red addr amt)"""
import subprocess, sys, re
R='/Users/xxxx/auto-research/gigsy-escrow-research/'; D='candidates/c3/x-c05188/orch/cut/'
base={'swap-live':'swap/best-6230.src','swap-loop':'x-c05188/stack/swap-chain-in-loop.src','swap-info':'x-c05188/ledger/w-info-as-value.src','swap-value':'x-c05188/stack/swap-chain-as-value.src','shop-live':'shop/best-5935.src','shop-value':'x-c05188/stack/shop-chain-as-value.src'}
sys.path.insert(0,R+'lab/c3'); sys.path.insert(0,R+'lab'); import os; os.chdir(R)
import cases, uplc
def toks(f): return cases.tok(uplc.parse(''.join(l for l in open(R+'candidates/c3/'+f) if not l.startswith('#')))).split()
def term(t,i):
    """end of the term that starts at token i"""
    x=t[i]
    if x=='a': return term(t,term(t,i+1))
    if x in('l','f','d'): return term(t,i+1)
    if x in('v','b','ki','ky','kd'): return i+2
    if x=='c':
        n=int(t[i+1]); j=term(t,i+2)
        for _ in range(n): j=term(t,j)
        return j
    return i+1
MAP='a b unMapData a b headList a a b dropList ki 8 v 2'
for cut in sys.argv[1:]:
    for n,f in base.items():
        if os.environ.get('ONLY','') not in n: continue
        t=toks(f); s=' '.join(t)
        if cut=='red': p=MAP; assert MAP in s
        else:
            i=next(k for k in range(len(t)) if t[k:k+4]==['a','a','b','equalsData']); j=term(t,i)
            if cut=='addr': p=' '.join(t[i:j])
            else:  # the amount test is the last branch of the same case, with its pick
                k=term(t,j); p=' '.join(t[k:term(t,k)]); assert MAP in p  # keeps the one-redeemer pick, which sits inside the amount test
        src=D+f"{n}-no{cut}.src"; b=os.environ.get('BELOW') or ('6229.1' if n[:4]=='swap' else '5934.6')
        W={'nw':'--lo 4 --hi 34 --secs 10 --total 50','n1':'--kept 1 --lo 4 --hi 24 --secs 12 --total 55','n2a':'--kept 2 --lo 4 --hi 20 --secs 15 --total 56','n2b':'--kept 2 --lo 21 --hi 23 --secs 16 --total 56','n2c':'--kept 2 --lo 24 --hi 25 --secs 18 --total 56','n2d':'--kept 2 --lo 26 --hi 27 --secs 18 --total 56','b1':'--kept 1 --lo 4 --hi 24 --secs 6 --total 50','b2':'--kept 2 --lo 4 --hi 21 --secs 7 --total 55','b3':'--kept 2 --lo 22 --hi 27 --secs 12 --total 55','bw':'--lo 4 --hi 34 --secs 6 --total 45','w':'--lo 4 --hi 34 --secs 3 --total 18','k':'--kept 1 --lo 4 --hi 20 --secs 2 --total 30','w44':'--lo 35 --hi 44 --secs 9 --total 45','k2':'--kept 2 --lo 4 --hi 26 --secs 3 --total 45'}
        for tag in os.environ.get('RUNS','w k').split():
            args=W[tag]
            name=f'c051-{n}-{cut}-{tag}'
            o=subprocess.run([R+'candidates/c3/coord-f46f26/repair/run.sh',n[:4],src,name,b,'--piece',p,'--room','480','--slack','24',*(['--consts','ky x'] if n[:4]=='shop' else []),*args.split()],capture_output=True,text=True).stdout
            print(name,o.strip()[-430:].replace('\n',' | '),flush=True)
