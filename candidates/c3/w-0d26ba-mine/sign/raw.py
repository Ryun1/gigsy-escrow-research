"""raw.py NAME FILES: price before rounding, sorted; parses c3.py price"""
import subprocess,sys,re
o=subprocess.run(['.venv/bin/python','lab/c3/c3.py','price',f'lab/c3/work/{sys.argv[1]}.json',*sys.argv[2:]],capture_output=True,text=True); print(o.stderr[-600:],end='')
R=[]
for l in o.stdout.splitlines():
    m=re.search(r'(\S+): +(\d+) +(\d+) bytes \((\d+) bits, (\d+) spare\) +(\d+) mem +(\d+) cpu +(\S+)',l)
    if not m: print(l[:200]); continue
    n,p,b,bi,sp,me,cp,st=m.groups(); R.append((44*int(b)+int(me)*.0577+int(cp)*.0000721,n,p,b,bi,me,cp,st))
for r in sorted(R): print(f'{r[0]:9.2f} {r[2]:>6} {r[3]} bytes {r[4]} bits {r[5]} mem {r[6]} cpu {r[7]} steps  {r[1]}')
