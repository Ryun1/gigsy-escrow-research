import sys; from parts import *
n=sys.argv[1]; e,cap,mx,want=map(int,sys.argv[2:6])
print('==',n,'spellings up to +',e,'cap',cap,'parameters',mx); run(globals()[n],e,cap,mx,want,two=int((sys.argv+[0])[6]))
