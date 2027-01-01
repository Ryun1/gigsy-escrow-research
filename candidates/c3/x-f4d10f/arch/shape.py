"""Structure of every current entry: names removed, so equal designs show up as equal. Then a few features and how much of the tree two entries share."""
import re,sys,glob; from pathlib import Path; from collections import Counter
A=Path(__file__).parent
def toks(s): return re.findall(r"\(\\|[()\[\]]|[^\s()\[\]]+",s)
def norm(s):
    s=re.sub(r"\bv\d+\b","v",s); return s
def subs(s):
    """multiset of bracketed subterms without names"""
    st=[]; out=Counter(); s=norm(s)
    for i,c in enumerate(s):
        if c in "([": st.append(i)
        elif c in ")]": j=st.pop(); out[re.sub(r"\s+"," ",s[j:i+1])]+=1
    return out
fs=sorted(glob.glob(str(A/"all/*.src"))); D={}
for f in fs:
    n=Path(f).stem; l=re.match(r"(.*?)-\d+-",n)[1]; D.setdefault(l,[]).append((n,Path(f).read_text().strip()))
for l,xs in D.items():
    print(f"\n## {l}"); shapes={}
    for n,s in xs: shapes.setdefault(norm(s),[]).append(n)
    print(len(xs),"entries,",len(shapes),"different shapes")
    S={n:subs(s) for n,s in xs}; best=min(xs,key=lambda x:int(re.search(r"-(\d+)-",x[0])[1]))[0]
    for n,s in xs:
        a,b=S[n],S[best]; share=sum(len(k)*min(a[k],b[k]) for k in a)/max(1,sum(len(k)*c for k,c in b.items()))
        print(f"{n:36} loops {len(re.findall(r'\[(v\d+) \1|\] (v\d+)\) \2\]',s)):2} unConstr {s.count('unConstrData'):2} dropList {s.count('dropList')} headList {s.count('headList')} equalsData {s.count('equalsData')} equalsBS {s.count('equalsByteString')} chooseList {s.count('chooseList')} shared with best {share:.0%}")
