# content bits before/after the constant, so the padding can be steered
import sys; sys.path[:0]=["lab"]
import uplc
C="(data 82d87980d87a80)"
def content(s):
    b=uplc.bits(uplc.parse(s)); return b
for f in sys.argv[1:]:
    s=open(f).read(); base=content(s)
    # adding a leading app/lam pair before shifts by 4: infer pad from the change
    print(f.split('/')[-1], base)
