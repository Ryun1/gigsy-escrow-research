"""balance trailing brackets: strips the closers at the very end and re-adds what's needed. usage: fix.py FILE.src"""
import sys,re
def fix(s):
    s=s.rstrip().rstrip(")] \n"); st=[]
    s2=re.sub(r";[^\n]*",lambda m:" "*len(m[0]),s)
    s=list(s)
    for i,c in enumerate(s2):
        if c in "([":
            if c=="(" and re.match(r"[A-Z#]",s2[i+1:i+2]) and not re.search(r"\(let $",s2[:i]): c=s[i]="["
            st.append(c)
        elif c in ")]":
            o=st.pop() if st else None
            if c==")" and o=="[": s[i]="]"
            elif o!={")":"(","]":"["}[c]: raise SystemExit(f"mismatch at line {s2[:i].count(chr(10))+1}: {c} closes {o}")
    return "".join(s)+"".join({"(":")","[":"]"}[c] for c in reversed(st))+"\n"
if __name__=="__main__":
    for f in sys.argv[1:]: t=fix(open(f).read()); open(f,"w").write(t)
