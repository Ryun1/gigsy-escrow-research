"""src.py STATE [N]: the N best places of an archive as .src, with price and structure"""
import sys; sys.path[:0]=['/Users/xxxx/auto-research/gigsy-escrow-research/candidates/c3/x-398a15/anneal']
def go(it,sc):
    k=next(it)
    if k=='v': return sc[int(next(it))]
    if k=='l':
        n='v%d'%len(sc); b=go(it,sc+[n]); return f'(\\ {n} {b[3:]}' if b.startswith('(\\ ') else f'(\\ {n} {b})'
    if k=='a':
        f=go(it,sc); x=go(it,sc); return f'{f[:-1]} {x}]' if f.startswith('[') else f'[{f} {x}]'
    if k=='c': n=int(next(it)); return '(case '+' '.join(go(it,sc) for _ in range(n+1))+')'
    if k=='s': i=next(it); n=int(next(it)); return f'(constr {i} '+' '.join(go(it,sc) for _ in range(n))+')'
    if k=='b': return '#'+next(it)
    if k=='ki': return next(it)
    if k=='ky': h=next(it)[1:]; return f'(bytes {h})' if h else '$'
    if k=='kd': return f'(data {next(it)})'
    return dict(e='error',ku='unit',kt='true',kf='false',kn='nil')[k]
if __name__=='__main__':
    for l in open(sys.argv[1]).read().split('\n')[:int(sys.argv[2]) if len(sys.argv)>2 else 3]:
        if l: p=l.split('\t'); print(p[0],p[1],p[2],p[3]); print(go(iter(p[4].split()),[]))
