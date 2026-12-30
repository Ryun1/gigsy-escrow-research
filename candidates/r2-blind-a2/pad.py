import sys;sys.path.insert(0,'lab');import uplc
for p in sys.argv[1:]:
  t=uplc.parse(open(p).read())
  def f(t,at):
    if t[0]=='con' and t[1]=='data': print('pad',8-(at+10)%8)
    k=t[0]
    if k in('lam','force','delay'): return f(t[1],at+4)
    if k=='app': return f(t[2],f(t[1],at+4))
    if k in('case','constr'):
      at=f(t[1],at+4) if k=='case' else at+12
      for b in t[2]: at=f(b,at+1)
      return at+1
    return uplc.bits(t,at)
  print(p,f(t,24))
