"""shapesN.py: k710's kind. Nested: the inner function closes over the outer cell, and the inner list k is a value the outer function is given (it may have been given it once, before anything else).
Outer function: blocks k, g and z (one value each, g or z may be missing) and j (outer cell, rest; the rest may stay on the stack if it's last). Main, the miss and the hit are open."""
import itertools
for o,opt in (('S','--ts 12'),('K','--ts 13')):
    x,y=('x','y') if o=='S' else ('y','x'); a,b=(3,2) if o=='S' else (2,3)
    for ex in ('k','kg','kgz'):
        for p in itertools.permutations(ex+'j'):
            for cut in (0,1):
                if cut and p[-1]!='j': continue
                n=[]
                for q in p: n+=[y,'m'] if q=='j' else [q]
                if y=='y' and False: pass
                if cut: n=n[:-1]
                m='m' in n
                for h,(st,hp) in (('10',('(case k [h h])',f'h {x} n')),('01',('[(case k h) h]',f'{x} n h'))):
                    kinds=','.join(f'{q}:{v}' for q,v in (('n',b),('m',a),('k',b),('h',1)) if q in n or q in 'nh')
                    print(f"N{o}-{''.join(n)}-h{h} | [(\\ f ?) (\\ {' '.join(n)} [(\\ h {st}) (\\ {hp} (case (T x y) ?{59 if m else 55}:n{',m' if m else ''} ?12:{'m' if m else ''}))])] | --glue 8 --hglue 4 --kinds {kinds} --self h --outer {3 if o=='S' else 2} --full k {'--mine g ' if 'g' in n else ''}--extra 0 --first {8+len(n)} --lam 0 {opt} --vk 3 --vs 3 --inline --big --lits 0")
