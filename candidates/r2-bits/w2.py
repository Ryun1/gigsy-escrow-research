"""hand variants of c10 and snap5; writes h-*.src"""
import pathlib
H=pathlib.Path("candidates/r2-bits"); c10=pathlib.Path("candidates/y0/mix/h/c10.src").read_text(); s5=pathlib.Path("candidates/r3-orch/snap5.src").read_text()
def sub(s,*ps):
    for a,b in ps:
        assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    return s
S=r"(\ _ #headList)"; W=f"(case [#unConstrData w] {S})"
def matchlam(s,start):
    i=s.index(start); d=0
    for j in range(i,len(s)):
        d+=s[j] in "(["; d-=s[j] in ")]"
        if d==0: return i,j+1
def cred(s):
    s=sub(s,(W,"cred"),("[#mkCons w ","[#mkCons [#headList fields] ")); i,j=matchlam(s,r"(\ w ")
    return s[:i]+"[open "+s[i:j].replace(r"(\ w ",r"(\ cred _ ",1)+"]"+s[j:]
out={"h-c10-cred":cred(c10),"h-s5-cred":cred(s5)}
# credential reached through the payment search, key by an explicit headList
i=c10.index("[[search [#equalsData [#constrData"); d=0
for j in range(i,len(c10)):
    d+=c10[j] in "(["; d-=c10[j] in ")]"
    if d==0: break
whole=c10[i:j+1]; k=1; d=0
for m in range(1,len(whole)):
    d+=whole[m] in "(["; d-=whole[m] in ")]"
    if d==0: break
sr=whole[1:m+1]
out["h-c10-late"]=c10[:i]+f"[#headList (case [#unConstrData (case [#unConstrData w] (\\ _ {sr}))] #dropList)]"+c10[j+1:]
# headList named
out["h-c10-head"]="(let (hd #headList) "+c10.strip().replace("#headList","hd")+")"
for n,s in out.items(): (H/f"{n}.src").write_text(s.strip()+"\n")
