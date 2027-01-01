import re
D='candidates/c3/x-c05188/e-wo/'; b=open('candidates/c3/escrow/best-10174.src').read(); N0=r'(\ _ #headList)'
def sub(s,a,c,n=1):
    assert s.count(a)==n,(a,s.count(a)); return s.replace(a,c)
def named(s):
    s=s.replace(N0,'N'); return sub(s,'(let (W ',r'(let (N (\ _ #headList) W ')
def out(n,s): open(D+n+'.src','w').write(s)
out('ctl',b); out('n9',named(b))
# unit instead of false as the input test's miss: 1 bit, if a case on unit may have two branches
u=sub(b,'false (constr 1 res)','unit (constr 1 res)'); out('UNSAFE-unit',u)
# the outputs come off the stack: the hit hands back the fee, N eats it and takes the key
def fee(s):
    i=s.index('[W [#equalsData [#constrData kt'); d=0
    for j in range(i,len(s)):
        d+=s[j] in '(['; d-=s[j] in ')]'
        if d==0: break
    c=s[i:j+1]; m=re.search(r' \(case tx \(\\ _ #headList\)\)\]$',c); assert m
    return s[:i]+r'[(\ _ #headList) (case tx (\ _ '+c[:m.start()]+']))]'+s[j+1:]
f=fee(b); out('UNSAFE-fee',f); out('UNSAFE-fee-n',named(f))
# leftovers: all dropped by the last function instead of where they fall
l=sub(b,r'(\ own opt _ ',r'(\ own opt '); l=sub(l,r'(\ cre dl nil _ ',r'(\ cre dl nil _ _ '); out('left',l)
# both paths' deadline and start with the order turned (<= the other way), the paths otherwise the same
# W with the list first / knot with self last
w=sub(b,r'[(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]',r'X'); 
w=sub(w,'(case [#unListData raw] X)',r'[(\ p [(case [#unListData raw] p) p]) (\ h t s (case [test h] [(case t s) s] #headList))]'); out('selflast',w)
# self-application named and shared by the knot and the loop
v=sub(b,r'[(\ p [p p]) (\ s',r'[U (\ s'); v=sub(v,'(case t [s s])','(case t [U s])'); v=sub(v,'(let (W ',r'(let (U (\ p [p p]) W '); out('knot',v)
# key given to W for the equalities: signature and payment share it, the input keeps a test through O by a pick on the raw element
# fee put right: the tail has to be opened as well
i=f.index(r'(case tx (\ _ [W '); e=f.index(']))]',i); g=f[:i]+r'(case tx (\ _ os (case os '+f[i+len(r'(case tx (\ _ '):e]+'])))]'+f[e+4:]
out('fee2',g); out('fee2-n',named(g))
# W holds the equality and is told how to open an element: opener OP hands (what to compare, a list) to the test
W1=r'(\ op key raw (case [#unListData raw] [(\ p [p p]) (\ s h t [op (\ r (case [#equalsData key r] (\ _ (case t [s s])) #headList)) h])]))'
k=sub(b,r'(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))',W1)
k=sub(k,r'[W [O (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]','[W O own ins]')
k=sub(k,r'(case g [W [#equalsData cre]])',r'(case g (\ sg rs [W [C rs] cre sg]))')
k=sub(k,r'(\ kt [W [#equalsData [#constrData kt',r'(\ kt kl [W [C kl] [#constrData kt'); k=sub(k,'closed]]]]] (case tx','closed]]]] (case tx')
k=sub(k,'(let (W ',r'(let (C (\ l k x [k x l]) W '); out('opens',k)

# the same without the list: a missed input leaves its fields on the stack, a missed signer nothing
W2=r'(\ op key raw (case [#unListData raw] [(\ p [p p]) (\ s h t [op (\ r (case [#equalsData key r] (case t [s s]) #headList)) h])]))'
z=sub(b,r'(\ test raw (case [#unListData raw] [(\ p [p p]) (\ s h t (case [test h] (case t [s s]) #headList))]))',W2)
z=sub(z,r'[W [O (\ r res (case [#equalsData r own] false (constr 1 res)))] ins]','[W O own ins]')
z=sub(z,'[W [#equalsData cre]]',r'[W (\ k k) cre]')
z=sub(z,r'[W [#equalsData [#constrData kt',r'[W (\ k k) [#constrData kt'); z=sub(z,'closed]]]]] (case tx','closed]]]] (case tx'); out('UNSAFE-w1',z)
