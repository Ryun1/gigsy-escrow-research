from price import *; import parts, itertools
C=scored("escrow"); far=dict(map="list-case",winner="o",start="o",eqname="yes",cname="yes",names="NH",infov="value",value="tail",mkname="yes")
F={**parts.BASE,**far}; G={"frame":["map","winner"],"time":["start"],"red":["infov"],"datum":["eqname"],"pay":["cname"],"search":["value"],"names":["names"],"mkname":["mkname"]}
B=parts.BASE; c=lambda ch:(lambda p:p and 5.5*p[0]+p[1])(price(s,C)) if (s:=parts.build(ch)) else None
b=c(F); one={}
for g,ks in G.items(): one[g]=c({**F,**{k:B[k] for k in ks}}); print(g, one[g] and round(one[g]-b,2))
tot=b+sum(v-b for v in one.values() if v)
for a,d in itertools.combinations(G,2):
    v=c({**F,**{k:B[k] for k in G[a]+G[d]}})
    if v is None: print("pair fails",a,d); continue
    w=v-one[a]-one[d]+b; tot+=w
    if abs(w)>.01: print(a,d,round(w,2))
print("sum",tot,"real",c(B))
