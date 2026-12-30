import pathlib
s=pathlib.Path("candidates/y6/s1.src").read_text()
old="(case [#unConstrData w] (\\ _ #headList))"
assert s.count(old)==1
s=s.replace(old,"cred")
i=s.index("(\\ w extra "); 
# find matching paren
d=0
for j in range(i,len(s)):
    d+= s[j] in "([" ; d-= s[j] in ")]"
    if d==0: break
lam=s[i:j+1]
new="[open "+lam.replace("(\\ w extra ","(\\ cred _ extra ").replace("[#mkCons w ","[#mkCons [#headList fields] ")+"]"
s=s[:i]+new+s[j+1:]
pathlib.Path("candidates/r2-bits/t1.src").write_text(s)
