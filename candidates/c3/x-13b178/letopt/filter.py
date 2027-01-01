"""filter.py IN OUT: keeps the token lines the Rust reader can read"""
import re, sys; sys.setrecursionlimit(9999); from pathlib import Path
KN = set(re.findall(r'"(\w+)"', (Path(__file__).parent / 'tool/src/term.rs').read_text().split('pub const BN')[1].split(';')[1]))
def ok(w):
    i = 0
    def nx():
        nonlocal i; i += 1; return w[i - 1]
    def go():
        t = nx()
        if t == 'v': int(nx())
        elif t == 'l': go()
        elif t == 'a': go(); go()
        elif t == 'c': [go() for _ in range(int(nx()) + 1)]
        elif t == 's': int(nx()); [go() for _ in range(int(nx()))]
        elif t == 'b':
            if nx() not in KN: raise ValueError
        elif t == 'ki':
            if abs(int(nx())) > 2**62: raise ValueError
        elif t == 'ky': nx()
        elif t == 'kd': int(nx(), 16)
        elif t not in ('e', 'ku', 'kt', 'kf', 'kn'): raise ValueError
    go()
    if i != len(w): raise ValueError
g = []
for l in open(sys.argv[1]):
    try: ok(l.split()); g.append(l)
    except (ValueError, IndexError): pass
open(sys.argv[2], 'w').writelines(g); print(len(g), "readable")
