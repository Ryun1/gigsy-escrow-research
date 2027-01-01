import sys,re
t=open(sys.argv[1]).read().split("\n\n######## ")
skip=set(sys.argv[2].split(","))
for i,b in enumerate(t):
    u=b.split()[1] if len(b.split())>1 else ""
    if u in skip: continue
    b=re.sub(r"\n\s*\n+","\n",b)
    print("########",i,b)
