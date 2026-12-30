"""build.py NAME.t.. : expands NAME.t (lines 'KEY = text', later {KEY} in text; last key MAIN) to NAME.src. Every piece must balance by itself."""
import re,sys
for f in sys.argv[1:]:
    d={};k=None;head=[]
    for line in open(f):
        if line.startswith(';'): head.append(line); continue
        m=re.match(r'([A-Z][A-Z0-9_]*) = (.*)',line)
        if m: k=m[1]; d[k]=m[2]
        elif line.strip(): d[k]+=' '+line.strip()
    for k,v in d.items():
        st=[]
        for ch in v:
            if ch in '([': st.append(ch)
            elif ch in ')]': assert st and st.pop()+ch in('()','[]'),(f,k)
        assert not st,(f,k,st)
    def ex(k): return re.sub(r'\{(\w+)\}',lambda m:ex(m[1]),d[k])
    open(f[:-2]+'.src','w').write(''.join(head)+ex('MAIN')+'\n')
