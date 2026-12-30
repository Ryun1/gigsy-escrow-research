from var import *
F=open('hand/f2.src').read()
X_start="(case [#unConstrData red] (\\ tag"
i=F.index("[(case sg [search [#equalsData poster]]) "); j=i+len("[(case sg [search [#equalsData poster]]) ")
d=0
for k in range(j,len(F)):
    d+=F[k] in "(["; d-=F[k] in ")]"
    if d==0: break
X=F[j:k+1]; rest=F[k+1:].lstrip(); assert rest[0]=="]"
e=F[:i]+"(case sg [search (case "+X+" error [#equalsData poster])])"+rest[1:]
e=rep(e,("(\\ poster dl nil x2 ","(\\ poster dl nil "))
sc("q1",e)
