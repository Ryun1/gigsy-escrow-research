"""Applies the 'contract is the lock test's answer' change to other finished designs by text replacement."""
from pathlib import Path
R=Path(__file__).resolve().parents[2]; W=R/'candidates/w20'
def end(s,i):
    d=0;k=i
    while True:
        d+=(s[k] in '[(')-(s[k] in '])'); k+=1
        if d==0: return k
VAL='[search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]'
def nest(s,swap=False):
    s=" ".join(s.split()); assert s.count(VAL)==1; s=s.replace(VAL,'[#headList res]')
    a='(\\ poster dl '; i=s.index('(case [#dropList 6 txr]'); k=end(s,i); b=s[i:k]
    j=b.rindex(' error unit)'); 
    c=j
    # the matching '(case X error unit)'
    st=[];q=0
    for q,ch in enumerate(b[:j]):
        if ch in '[(': st.append(q)
        elif ch in '])': st.pop()
    o=st[-1]; assert b[o:o+6]=='(case '; b=b[:o]+b[o+6:j]+b[j+len(' error unit)'):]
    return s[:i]+'[(\\ _ unit) [search [open (\\ r res (case [#equalsData r own] false %s))] ins]]'%b+s[k:]
for n,f in dict(b11038='x0/base-11038',s1='y6/s1',s2='y6/s2',e1='x8/e1',c2='y0/mix/h/c2',c10='y0/mix/h/c10',n4='y0/research/n4').items():
    (W/f'UNSAFE-g-{n}.src').write_text(nest((R/f'candidates/{f}.src').read_text())+'\n')
