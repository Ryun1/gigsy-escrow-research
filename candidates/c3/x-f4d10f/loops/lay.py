# lay.py FILE.lay..: FILE.lay has pieces "name = term" (a piece may go on over indented lines); @name inside a term is replaced. Writes FILE.src from the piece "main". Each piece's brackets are checked.
import sys,re
def bal(n,s):
    st=[]
    for i,c in enumerate(s):
        if c in "([": st.append(c)
        elif c in ")]":
            if not st or st.pop()!={")":"(","]":"["}[c]: sys.exit(f"{n}: wrong closer after ..{s[max(0,i-60):i+1]}")
    if st: sys.exit(f"{n}: {len(st)} open: {''.join(st)}")
for f in sys.argv[1:]:
    P={}; cur=None
    for l in open(f):
        l=re.sub(r";.*","",l).rstrip()
        m=re.match(r"(\w+) = (.*)",l)
        if m: cur=m[1]; P[cur]=m[2]
        elif l.strip(): P[cur]+=" "+l.strip()
    for n,s in P.items(): bal(f"{f.split('/')[-1]} {n}",s)
    s=P["main"]
    while "@" in s: s=re.sub(r"@(\w+)",lambda m:P[m[1]],s)
    open(f.replace(".lay",".src"),"w").write(s+"\n")
