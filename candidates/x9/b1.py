import sys; sys.path.insert(0,'candidates/x9')
from mk import prog
d='candidates/x9/'
def w(n,**k): open(d+n+'.src','w').write(prog(**k)+'\n')
w('p0-r1'); w('p0-r2',pay='r2'); w('p1-r1-lockcps',lock='cps'); w('p1-r2-lockcps',lock='cps',pay='r2')
w('p2-r1-S',S='sec',lets='sec (\\ _ #headList)'); w('p2-r2-S',S='sec',lets='sec (\\ _ #headList)',pay='r2'); w('p3-r2-S-lockcps',S='sec',lets='sec (\\ _ #headList)',pay='r2',lock='cps')
