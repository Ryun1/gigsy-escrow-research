"""sz.py FILE..: bits and bytes only, no evaluation"""
import sys; sys.path[:0]=['lab']
import uplc
for f in sys.argv[1:]:
    try: t=uplc.parse(open(f).read()); print(f.split('/')[-1], uplc.bits(t), uplc.size(t))
    except Exception as e: print(f.split('/')[-1],'does not parse',type(e).__name__,e)
