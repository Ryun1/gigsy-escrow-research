import sys,re
bad=set(sys.argv[1].split(',')) if len(sys.argv)>1 else set(); need=sys.argv[2].split(',') if len(sys.argv)>2 else []
keep=False
for l in sys.stdin:
    if l.startswith('=='):
        w=l[3:].replace('|',' ').replace('<',' ').replace('>',' ').split(); keep=not(set(w)&bad) and all(n in w for n in need); h=l.rstrip()
    elif l.startswith('  ') and keep:
        m=re.match(r'  (\d+) bits, steps \[(\d+).*?\]  (.*)',l); print(f"{h[3:]:28} {m[1]:>4}b {m[2]:>3}s  {m[3]}"[:230])
    elif not l.startswith('  '): print(l.rstrip()[:150])
