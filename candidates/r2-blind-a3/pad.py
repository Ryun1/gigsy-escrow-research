import sys; sys.path.insert(0,'lab'); import uplc
t=uplc.parse(open(sys.argv[1]).read())
o=uplc.bits
def b(t,at=24):
    if t[0]=='con' and t[1]=='data': a=at+10; print('data at',a,'pad',(a//8+1)*8-a)
    return o(t,at)
uplc.bits=b
# patch recursion
import types
src=open('lab/uplc.py').read()
print(b(t) if False else None); 
g=uplc.__dict__
f=o.__code__
o2=types.FunctionType(f,{**g,'bits':b})
o=o2
print(b(t))
