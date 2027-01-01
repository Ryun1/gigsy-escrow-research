# tab.py BASEBITS BASERUN DIG: core/open.txt with one way to open: keys from the named option. run as mem (cpu left 0). Rows a,b in thirds of a digging.
import sys
b,r,d=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]); s=float(sys.argv[4]) if len(sys.argv)>4 else 122.3
with open('core/open.txt','w') as f:
    for k in range(3,25):
        for v in range(3,25): print(k,v,b,round((r+(k/3-1)*d+(v/3-1)*s)/0.0577,3),0,'x',file=f)
