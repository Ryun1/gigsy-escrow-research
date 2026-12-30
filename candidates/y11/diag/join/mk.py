# variants with a known partner, to see whether each kind of joint move makes the partner in ONE step
import sys; D=sys.argv[1]+'/'
s=open('candidates/r3-orch/snap5.src').read().strip()
def one(t,a,b,n=1): assert t.count(a)==n,(a,t.count(a)); return t.replace(a,b)
o={}
o['snap']=s
# arg-out partner: callers of search unwrap the list themselves (one caller has the list waiting)
t=one(s,'(case [#unListData raw] [','(case raw [')
t=one(t,'[search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] ins]','[search [open (\\ r res (case [#equalsData r own] false (constr 1 res)))] [#unListData ins]]')
t=one(t,'(case txr (\\ _ #headList))]) ','(case txr (\\ _ #headList))]) ') if '(case txr (\\ _ #headList))]) ' in t else t
o['argout_part']=t
# open: the continuation's field list unwrapped twice: open ends in k; callers of open that take the head
u=one(s,'(\\ k x (case [#unConstrData x] (\\ _ fs (case fs k))))','(\\ k x (case x (\\ _ fs (case fs k))))')
import re
def wrapopen(t):
    # every [open K X] or [open K]: argument 2 gets unConstrData; missing one is eta-expanded
    out='';i=0
    while True:
        j=t.find('[open ',i)
        if j<0: return out+t[i:]
        d=0
        for e in range(j,len(t)):
            d+= t[e] in '[('; d-= t[e] in '])'
            if d==0: break
        inner=t[j+6:e]; d=0; parts=[]; cur=''
        for ch in inner:
            if ch==' ' and d==0: parts.append(cur); cur=''; continue
            d+= ch in '[('; d-= ch in '])'; cur+=ch
        parts.append(cur); parts=[wrapopen(p) for p in parts]
        global c; c+=1
        out+=t[i:j]+( '[open %s [#unConstrData %s]]'%tuple(parts) if len(parts)==2 else '(\\ q%d [open %s [#unConstrData q%d]])'%(c,parts[0],c)); i=e+1
c=0
b=u.index('[open [open'); o['open_argout']=u[:b]+wrapopen(u[b:])
for k,v in o.items(): open(D+k+'.src','w').write(v+'\n')
