# tiny builders so parentheses can't go wrong
def lam(xs,b): return '(\\ %s %s)'%(xs,b)
def case(*a): return '(case %s)'%' '.join(a)
def app(*a): return '[%s]'%' '.join(a)
def let(ds,b): return '(let (%s)\n %s)'%('\n '.join('%s %s'%d for d in ds),b)
eq=lambda a,b: app('#equalsData',a,b)
K='[#unListData (data 82d87980d87a80)]'
def exp(tag,w,v): return app('#constrData',tag,app('#mkCons',w,app('#mkCons',v,K)))
def save(n,comment,s):
    import os
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),n),'w').write(comment+'\n'+s+'\n')
