"""shapes.py [LITS]: the loop shapes, one line `NAME | START | OPTIONS` each. Outer function g: b values before the cell, a after its rest; inner function h the same.
r: the list's rest gets a name; without it, whatever comes out takes the rest. Open: main, how the inner loop begins, the miss, the hit. Bounds: see memo.md, "Bounds"."""
import sys
lits=sys.argv[1] if len(sys.argv)>1 else '0'
def names(p,cell,rest,b,a): return [f'{p}b{i}' for i in range(b)]+[cell]+([rest] if rest else [])+[f'{p}a{i}' for i in range(a)]
G=[(b,a,1) for b in range(3) for a in range(3-b)]+[(b,0,0) for b in range(3)]
for outer in ('K','S'):
    for gb,ga,gr in G:
        for hb,ha,hr in G:
            if hb+ha==0 and hr: continue            # the inner function needs a place for itself
            if outer=='K': x,y,inner,opt='x','y','SIGNERS','--ts 13 --vs 8'
            else: x,y,inner,opt='y','x','KEYS','--ts 12 --vk 6'
            g=names('g',x,'m' if gr else '',gb,ga); h=names('h',y,'n' if hr else '',hb,ha); p,q=len(g),len(h)
            need=','.join((['n'] if hr else [])+(['m'] if gr else [])); miss=22+(12 if hr else 0)+(12 if gr else 0)
            # steps, by hand (memo.md, "The bounds"): args(k): handing over k more values, two at a time at best, from a case; S: how the inner loop begins, written out below
            args=lambda k: 2*((k+1)//2); lh,lg=ha+hr,ga+gr; S=2+2*(hb+ha); body=lg+3+S+hb
            glue=max(2.5*(q+1)-1.5 if hr==0 else 0, 8 if (hb,ha,hr)==(1,0,1) else 0, 1+3+args(ha)+lh); out=1+3+args(ga)+body+lh; first=3+2+args(ga)+args(gb)+(p-1)+3+S+(q-1)
            start=f'(case {inner} h)' if hb==0 else f"(case {inner} [{'['*(hb-1)}h {'] '.join(['h'] if hb+ha==1 else ['?']*hb)}])"
            for i in range(ha): start=f"[{start} {'h' if hb+ha==1 else '?'}]"
            print(f"{outer}-g{gb}{ga}{'r' if gr else '_'}-h{hb}{ha}{'r' if hr else '_'} | [(\\ g ?) (\\ {' '.join(g)} [(\\ h {start}) (\\ {' '.join(h)} (case (T x y) ?{miss}:{need} ?{12 if gr else 8}{':m' if gr else ''}))])] | --glue {glue} --extra {out-glue} --first {first} --lam {lh} --body {body} {opt} --lits {lits}")
