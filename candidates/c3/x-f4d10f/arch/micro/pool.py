"""pool.py: every distinct .src of the eight contracts under candidates/c3, its smooth place -> pool/NAME.tok (one a line) and pool/NAME.txt (its file)"""
import sys,os,glob,re
sys.path[:0]=['lab/c3','lab/r2','lab']; import cases,uplc
sys.setrecursionlimit(100000)
M='candidates/c3/x-f4d10f/arch/micro/'; os.makedirs(M+'pool',exist_ok=True); N='secret owner time-lock two-of-three shop swap counter escrow'.split(); mx=dict(secret=360,owner=530,shop=850,swap=910,counter=1050,escrow=1530); mx.update({'time-lock':760,'two-of-three':750})
seen={n:{} for n in N}; bad=0; short={'tl':'time-lock','sw':'swap','ct':'counter','tt':'two-of-three','tot':'two-of-three','sh':'shop','ow':'owner','es':'escrow'}
for d,_,fs in os.walk('candidates/c3'):
    if '/arch/micro' in d: continue
    for f in fs:
        if not f.endswith('.src'): continue
        p=f'{d}/{f}'; ns=[n for n in N if n in p]
        if not ns: ns=N          # tried on all
        try: t=uplc.parse(open(p).read()); b=uplc.bits(t); k=cases.tok(t)
        except BaseException: bad+=1; continue
        for n in ns:
            if b<=mx[n] and b>=mx[n]*.75: seen[n].setdefault(k,p)
for n in N:
    open(f'{M}pool/{n}.tok','w').write('\n'.join(seen[n])+'\n'); open(f'{M}pool/{n}.txt','w').write('\n'.join(seen[n].values())+'\n'); print(n,len(seen[n]))
print(bad,'unreadable')
