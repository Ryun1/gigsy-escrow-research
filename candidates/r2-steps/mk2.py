from pathlib import Path
s1=Path("candidates/y6/s1.src").read_text(); s2=Path("candidates/y6/s2.src").read_text()
def w(n,s): Path("candidates/r2-steps/"+n+".src").write_text(s)
SND="(\\ _ #headList)"
def snd(s): return s.replace(SND,"snd").replace("(let (open","(let (snd "+SND+" open",1)
def first(s):
    for z in ("w","bnd"): 
        a=f"(case [#unConstrData {z}] {SND})"; assert s.count(a)==1; s=s.replace(a,f"[first {z}]")
    i=s.index(" search ("); return s[:i]+" first [open (\\ a _ a)]"+s[i:]
w("v1",snd(s1)); w("v2",snd(s2)); w("v3",first(s1)); w("v4",first(s2))
