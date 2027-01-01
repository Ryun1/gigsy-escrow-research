"""show.py FILE.src: the program as a tree, one branch or argument a line."""
import sys; sys.path[:0]=['lab/r2','lab']; import uplc
def f(t,n=()):
    k=t[0]
    if k=='var': return n[-1-t[1]]
    if k=='lam': v=f'v{len(n)}'; return f'\\{v} '+f(t[1],n+(v,))
    if k in('force','delay'): return f(t[1],n) if k=='force' else 'delay '+f(t[1],n)
    if k=='builtin': return '#'+t[1]
    if k=='con': return str(t[2])
    if k=='app':
        a,b=f(t[1],n),f(t[2],n); s=f'[{a} {b}]'; return s if len(s)<90 and '\n' not in s else f'[{ind(a)}\n  @ {ind(b)}]'
    if k not in('case','constr'): return k
    b=[f(x,n) for x in t[2]]; h='case '+f(t[1],n) if k=='case' else f'constr {t[1]}'; s=f'({h} | '+' | '.join(b)+')'
    return s if len(s)<90 and '\n' not in s else f'({ind(h)}'+''.join('\n  | '+ind(x) for x in b)+')'
ind=lambda s:s.replace('\n','\n  ')
print(f(uplc.parse(open(sys.argv[1]).read())))
