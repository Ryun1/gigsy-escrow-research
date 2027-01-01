"""real bits (without padding waste before constants) of every shop program on disk; smallest first"""
import sys, re, subprocess
from pathlib import Path
R=Path('/Users/xxxx/auto-research/gigsy-escrow-research'); sys.path.insert(0,str(R/'lab')); sys.setrecursionlimit(100000)
import uplc
def real(t):
    w=[]
    def go(t,at):
        k=t[0]
        if k=='con' and t[1] in('bytes','data'): w.append(7-(at+10)%8)
        if k in('lam','force','delay'): return go(t[1],at+4)
        if k=='app': return go(t[2],go(t[1],at+4))
        if k in('case','constr'):
            at=go(t[1],at+4) if k=='case' else at+4+uplc.varint(t[1])
            for b in t[2]: at=go(b,at+1)
            return at+1
        return uplc.bits(t,at)
    n=go(t,24); return n,w
if __name__=='__main__':
    seen={}
    for f in (R/'candidates/c3').rglob('*.src'):
        s=str(f)
        if 'shop' not in s: continue
        try: src=f.read_text()
        except Exception: continue
        if len(src)>6000: continue
        for line in ([src] if src.count('\n')<30 else [src]):
            try: t=uplc.parse(line); n,w=real(t)
            except Exception: continue
            if len(w)!=2: continue
            k=uplc.text(t)
            if k not in seen: seen[k]=(n-sum(w),n,w,s)
    for r,n,w,s in sorted(seen.values())[:40]: print(r,n,w,s.replace(str(R)+'/candidates/c3/',''))
    print(len(seen))
