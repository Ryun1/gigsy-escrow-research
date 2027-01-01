"""shapesQ.py [open]: the walk behind the matched key has a name q, so the hit can go on there. Outer list S or K; order of the loop's values; the starter p named outside, eager or waiting for the cell (lazy).
Open: the hit, the end, what waits behind the first search; with 'open' main as well."""
import sys
op=len(sys.argv)>1
for o in 'SK':
    x,y=('x','y') if o=='S' else ('y','x'); a,b=(3,2) if o=='S' else (2,3); O,L=('SIGNERS','KEYS') if o=='S' else ('KEYS','SIGNERS')
    for h in ('hxn','xnh'):
        for z in ('','z'):
            for m in ('','m'):
                if h=='hxn': names=['h']+list(z)+[x,'n',y]+list(m); walk=f'(case n [h h] ?12)' if not z else '(case n [[h h] z] ?12)'
                else: names=[x,'n','h']+list(z)+[y]+list(m); walk='[(case n h ?12) h]' if not z else '[[(case n h ?12) h] z]'
                miss=f'[q {y}]' if not m else f'[[q {y}] m]'
                F=f"(\\ {' '.join(names)} [(\\ q (case (T x y) {miss} ?12)) {walk}])"
                g=f'(case {L} [h h])' if h=='hxn' else f'[(case {L} h) h]'
                for lz in ('eager','lazy'):
                    P=f'(\\ h {g})' if lz=='eager' else f'(\\ h c [{g} c])'
                    if z and not op: continue   # what z is depends on main
                    M=f'[(\\ f ?30) {F}]' if op else f'[(\\ u unit) [(case {O} [p {F}]) ?10]]'
                    kinds=','.join(f'{q}:{v}' for q,v in (('n',b),('m',a)) if q in names or q=='n')
                    far='--vk 3 --vs 3'
                    print(f"Q{o}-{h}{z}{y}{m}-{lz} | [(\\ p {M}) {P}] | --glue 5 --hglue 1 --kinds {kinds} --first 4 --lam 0 --ts 8 {far} --inline --big --lits 1")
