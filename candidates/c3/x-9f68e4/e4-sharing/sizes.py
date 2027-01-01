import sys; from gen import *; sys.path[:0]=[str(D.parents[3]/'lab'),str(D.parents[1]/'x-f4d10f/law')]
import uplc, waste
R=[]
for f in sys.argv[1:]:
    o=[]; n=waste.walk(uplc.parse(Path(f).read_text()),24,o); R.append((n-sum(o),n,sum(o),Path(f).stem))
for r in sorted(R)[:45]: print('content %d total %d pad %d %s'%r)
