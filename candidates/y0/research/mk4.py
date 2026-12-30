D='/Users/xxxx/auto-research/gigsy-escrow-research/candidates/y0/research/'
s=open(D+'n1.src').read()
i=s.index('(case [#equalsData poster [[search'); j=s.index('] (case rest error extra))',i)
key=s[i+len('(case [#equalsData poster '):j]; rest=s[j+len('] (case rest error extra))'):]; pre=s[:i]
P=[('n4','(case rest error (case [#equalsData %s poster] extra))'),('n5','(case rest error (case [#equalsData poster %s] extra))'),('n6','(case [#equalsData %s poster] (case rest error extra))'),
   ('n7','(case (case rest error [#equalsData %s poster]) extra)'),('n8','(case (case rest error [#equalsData poster %s]) extra)')]
for n,t in P: open(D+n+'.src','w').write(pre+t%key+rest)
