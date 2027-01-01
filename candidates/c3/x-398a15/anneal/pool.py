"""pool.py [NAME..]: every distinct program on disk for a contract (its folders, and the shared ones) -> pool/NAME.tok, one a line; the annealer drops the wrong ones"""
import sys,os
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); os.chdir(R)
sys.path[:0]=['lab/c3','lab/r2','lab']; import cases,uplc
sys.setrecursionlimit(100000); import re; BN=set('headList tailList unConstrData unListData unIData unBData equalsData dropList lookupCoin unValueData lessThanEqualsInteger lessThanInteger equalsInteger listData iData bData constrData mkCons fstPair sndPair nullList equalsByteString chooseUnit ifThenElse chooseList unMapData addInteger subtractInteger lessThanEqualsByteString lessThanByteString mkNilData sha2_256 valueContains multiplyInteger divideInteger'.split())
mx=dict(shop=900,swap=960,counter=1100,escrow=1580); mx['two-of-three']=760; mx['time-lock']=770; mn=dict(shop=740,swap=800,counter=930,escrow=1400); mn['two-of-three']=650; mn['time-lock']=670; short={'sw':'swap','ct':'counter','sh':'shop','es':'escrow'}; other=['secret','owner']
os.makedirs(A+'/pool',exist_ok=True); N=sys.argv[1:] or list(mx); seen={n:{} for n in N}
for d,_,fs in os.walk('candidates/c3'):
    if '/anneal' in d or '/target' in d: continue
    for f in fs:
        if not f.endswith('.src'): continue
        p=f'{d}/{f}'; hit=[n for n in list(mx)+other if n in p]; ns=[n for n in N if n in (hit or N)]
        if not ns: continue
        try: s=open(p).read(); 
        except Exception: continue
        if len(s)>20000: continue
        try: t=uplc.parse(s); b=uplc.bits(t); k=cases.tok(t)
        except BaseException: continue
        if not set(re.findall(r'\bb (\w+)',k))<=BN: continue
        for n in ns:
            if mn[n]<=b<=mx[n]: seen[n].setdefault(k,p)
for n in N: open(f'{A}/pool/{n}.tok','w').write('\n'.join(seen[n])+'\n'); print(n,len(seen[n]))
