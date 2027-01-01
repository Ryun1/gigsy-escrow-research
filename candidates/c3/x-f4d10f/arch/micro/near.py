"""near.py: the best right program of every bit count from the spreads (log/*.wide, *.wide2, *.smooth*) that's within reach -> near/NAME-BITS.src and .tok"""
import re,sys,glob,os
os.chdir('/Users/xxxx/auto-research/gigsy-escrow-research'); sys.path[:0]=['lab/c3','lab/r2','lab']; import cases,uplc
M='candidates/c3/x-f4d10f/arch/micro/'; T=dict(swap=6229,counter=7774,secret=2233,owner=3306,escrow=10288); T.update({'time-lock':4995,'shop':5934,'two-of-three':5086})
for n,t in T.items():
    best={}
    for f in glob.glob(f'{M}log/{n}.wide*')+glob.glob(f'{M}log/{n}.smooth*')+[f'{M}log/{n}.x']:
        if not os.path.exists(f): continue
        for l in open(f):
            m=re.match(r'  (\d+): run ([\d.]+), price ([\d.]+) \([^)]*\)  (.*)',l)
            if m: b,r=int(m[1]),float(m[2]); 
            if m and (b not in best or r<best[b][0]): best[b]=(r,m[4])
    # what's wanted: few bits over a byte, and the run already under
    out=[]
    for b,(r,s) in best.items():
        for over in range(0,14):
            c=b-over; by=(c//8+1)+2+(c//8+1>255)
            p=44*by+r-t
            if p<=7*(over>0) : out.append((over,p,b,s)); break
    out.sort(); print(n,[(o,round(p,2),b) for o,p,b,_ in out][:12])
    for o,p,b,s in out[:12]: open(f'{M}near/{n}-{b}.src','w').write(s+'\n'); open(f'{M}near/{n}-{b}.tok','w').write(cases.tok(uplc.parse(s))+'\n')
