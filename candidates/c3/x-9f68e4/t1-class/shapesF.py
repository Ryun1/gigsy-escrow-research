"""shapesF.py: one function that's given everything (tom-5001's kind), nothing nested. o: which list is outside. Blocks: s itself, i the inner cell and rest, j the outer cell and rest, z one more value.
The rest of the last block may stay unnamed on the stack. Everything else is open: main, the miss, the hit. Bounds are loose on purpose (few steps claimed)."""
import itertools
for o,opt in (('S','--ts 12'),('K','--ts 13')):
    x,y=('y','x') if o=='S' else ('x','y')   # x is the key's cell in (T x y); the outer cell is y for S
    outer,inner=('y' if o=='S' else 'x'),('x' if o=='S' else 'y')
    for blocks in ('sij','sijz'):
        for p in sorted(set(itertools.permutations(blocks))):
            for cut in (0,1):
                if cut and p[-1] not in 'ij': continue
                n=[]
                for b in p: n+= {'s':['s'],'z':['z'],'i':[inner,'n'],'j':[outer,'m']}[b]
                if cut: n=n[:-1]
                need=[q for q in ('n',) if q in n]; others=len(n)-1-len(need); miss=(31 if need else 23)+16*others+8; glue=(4 if need else 2)+2*others+len(n)-1; kinds=','.join(f'{q}:{v}' for q,v in (('s',1),('n',2 if o=='S' else 3),('m',3 if o=='S' else 2)) if q in n)
                last=max(n.index('x'),n.index('y')); lam=len(n)-1-last
                print(f"F{o}-{''.join(n)} | [(\\ f ?) (\\ {' '.join(n)} (case (T x y) ?{miss}{':n' if need else ''} ?12))] | --glue {glue} --hglue 4 --kinds {kinds} --self s --outer {3 if o=='S' else 2} --extra 0 --first {5+len(n)} --lam {lam} {opt} --vk 3 --vs 3 --inline --big --lits 0")
