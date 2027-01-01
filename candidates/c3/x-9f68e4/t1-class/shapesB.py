"""shapesB.py [LITS]: loop shapes of other kinds. L: the outer function takes a list, not a cell. J: one knot shared by both loops, as a helper (arch/walker). O: the inner function made once, outside the outer one, with the key handed to it. F: one function for both loops."""
import sys
L=sys.argv[1] if len(sys.argv)>1 else '0'; out=[]
def p(n,s,o): out.append(f'{n} | {s} | {o} --lits {L}')
def gl(ps,x,y): # a round of a function that's given everything: after the later cell, its rest comes with it and everything else is handed over anew
    q=ps.split(); i=max(q.index(x),q.index(y)); k=len(q)-1-i; return 4+2*(k//2),k
for o,inner,opt in (('K','SIGNERS','--ts 13 --vs 8'),('S','KEYS','--ts 12 --vk 6')):
    x,y=('x','y') if o=='K' else ('y','x')
    for ps in ('l','p l','l p','p q l','p l q','l p q'):
        n=len(ps.split()); a=2*(n//2); la=n-1-ps.split().index('l')
        # a: handing over what isn't the list; b: from the outer function to the inner one (memo.md, "The bounds")
        for hn,st,hp in (('01',f'[(case {inner} h) h]',f'{y} n h'),('10',f'(case {inner} [h h])',f'h {y} n')):
            b=la+4+3+4+(hn=='10')
            for m in (' m',''): # without m, what comes out takes the rest of the outer list
                e=0 if m else 1
                for nil in ('',' ?'): p(f"L{o}-{ps.replace(' ','')}-h{hn}{'' if m else '-x'}{'-nil' if nil else ''}",f"[(\\ g ?) (\\ {ps} (case l (\\ {x}{m} [(\\ h {st}) (\\ {hp} (case (T x y) {'?46:n,m ?12:m' if m else '?34:n ?8'}))]){nil}))]",f"--glue 8 --extra {1+3-2*e+a+b-e+(2 if hn=='01' else 1)-8} --first {3+2+a+(n-1)+4-e+3+4+2} --lam {2 if hn=='01' else 1} --body {b-e} {opt}")
    for i,(f,g) in enumerate(((f'{x}',f'{y}'),(f'{x} m',f'{y}'),(f'{x}',f'{y} n'),(f'{x} m',f'{y} n'),(f'{x} m z',f'{y}'),(f'{x} m z',f'{y} n'),(f'z {x} m',f'{y}'),(f'z {x} m',f'{y} n'))):
        F,G=f.split(),g.split(); lf=len(F)-1-F.index(x); lh=len(G)-1; za=2*((len(F)-1-('m' in F)+1)//2); b=lf+10
        for nil in ('',' ?'): p(f"J{o}-{f.replace(' ','')}-{g.replace(' ','')}{'-nil' if nil else ''}",f"[(\\ j [(\\ f ?) (\\ {f} [[j {inner}] (\\ {g} (case (T x y) ? ?))])]) (\\ l k [(case l k{nil}) k])]",f'--glue 6 --extra {4+za+b+lh-6} --first {8+za+len(F)-1+10+lh} --lam {lh} --body {b} {opt}')
    for hp in (f'{y} n s {x}',f'{x} {y} n s',f'{x} s {y} n',f's {x} {y} n',f'{y} n s {x} c',f'{x} c {y} n s',f's {x} c {y} n',f'c {x} {y} n s'):
        c=' c' in hp or hp[0]=='c'
        for gp in (f'{x} m',f'{x} m z',f'z {x} m'): p(f"O{o}-{gp.replace(' ','')}-{hp.replace(' ','')}",f"[(\\ h [(\\ g ?) (\\ {gp} ?)]) (\\ {hp} (case (T x y) ?34:n ?8))]",f'--glue {gl(hp,x,y)[0]} --first {6+2+2*((len(gp.split())-1)//2)+len(gp.split())-1+2+2*((len(hp.split())-1)//2)+len(hp.split())-1} --lam {gl(hp,x,y)[1]} {opt}')
    for fp in (f'{x} m {y} n s',f'{y} n {x} m s',f's {x} m {y} n',f's {y} n {x} m',f'{x} m s {y} n',f'{y} n s {x} m',f'{y} n s m {x}',f'{x} m s n {y}'):
        for e in ('',' z'): p(f"F{o}-{(fp+e).replace(' ','')}",f"[(\\ f ?) (\\ {fp}{e} (case (T x y) ?46:n,m ?12:m))]",f'--glue {gl(fp+e,x,y)[0]} --first {3+2+2*((len((fp+e).split())-1)//2)+len((fp+e).split())-1} --lam {gl(fp+e,x,y)[1]} {opt}')
print('\n'.join(out))
