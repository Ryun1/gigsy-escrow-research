"""shapesM.py: more families, all bodies and main open. C: nested, the inner list named outside everything (cl-K-b). D: nested, the inner list dug out where the inner loop begins (k5, 5,116). E: flat (tom's kind), the inner list named outside everything (b87-b, e716).
Extra values of the outer function: g (itself) and z, up to two; the outer cell's rest may stay on the stack."""
import itertools
for o in 'SK':
    x,y=('x','y') if o=='S' else ('y','x'); a,b=(3,2) if o=='S' else (2,3); L,ts=('KEYS',12) if o=='S' else ('SIGNERS',13)
    for fam in 'CD':
        far='--vk 3 --vs 3' if fam=='C' else ('--vk 6 --vs 3' if o=='S' else '--vk 3 --vs 8'); src='ks' if fam=='C' else L
        for ex in ('','g','z','gz'):
            for p in itertools.permutations(ex+'j'):
                for cut in (0,1):
                    if cut and p[-1]!='j': continue
                    n=[]
                    for q in p: n+=[y,'m'] if q=='j' else [q]
                    if cut: n=n[:-1]
                    m='m' in n
                    for h,st,hp in (('10',f'(case {src} [h h])',f'h {x} n'),('01',f'[(case {src} h) h]',f'{x} n h')):
                        kinds=','.join(f'{q}:{v}' for q,v in (('n',b),('m',a),('h',1)) if q in n or q in 'nh')
                        core=f"[(\\ f ?) (\\ {' '.join(n)} [(\\ h {st}) (\\ {hp} (case (T x y) ?{59 if m else 55}:n{',m' if m else ''} ?12:{'m' if m else ''}))])]"
                        if fam=='C': core=f"[(\\ ks {core}) {L}]"
                        print(f"{fam}{o}-{''.join(n)}-h{h} | {core} | --glue 8 --hglue 4 --kinds {kinds} --self h --outer {a} {'--mine g ' if 'g' in n else ''}--first {(8 if fam=='C' else 6)+len(n)} --lam 0 --ts {ts} {far} --inline --big --lits 0")
    for blocks in ('sij','sijz'):
        for p in sorted(set(itertools.permutations(blocks))):
            for cut in (0,1):
                if cut and p[-1] not in 'ij': continue
                n=[]
                for q in p: n+={'s':['s'],'z':['z'],'i':[x,'n'],'j':[y,'m']}[q]
                if cut: n=n[:-1]
                if 'n' not in n: continue   # the inner rest left on the stack: the miss would first have to name it
                others=len(n)-2; kinds=','.join(f'{q}:{v}' for q,v in (('s',1),('n',b),('m',a)) if q in n)
                print(f"E{o}-{''.join(n)} | [(\\ ks [(\\ f ?) (\\ {' '.join(n)} (case (T x y) ?{39+16*others}:n ?12:))]) {L}] | --glue {4+2*others+len(n)-1} --hglue 4 --kinds {kinds} --self s --outer {a} --first {6+len(n)} --lam 0 --ts {ts} --vk 3 --vs 3 --inline --big --lits 0")
