"""conv.py FILE.uplc: pretty-printed UPLC -> lab notation (names kept, shortened); -I, reads data only."""
import re,sys
s=open(sys.argv[1]).read(); s=re.sub(r'--[^\n]*','',s)
T=re.findall(r'"[^"]*"|[()\[\]]|[^\s()\[\]]+',s); p=0
names={}
def nm(x):
    if x not in names: names[x]='v%d'%len(names)
    return names[x]
def rd():
    global p
    t=T[p];p+=1
    if t=='[':
        o=['A']
        while T[p]!=']':o.append(rd())
        p+=1;return o
    if t=='(':
        o=[]
        while T[p]!=')':o.append(rd())
        p+=1;return o
    return t
F=set("headList tailList dropList mkCons ifThenElse fstPair sndPair nullList chooseList chooseUnit chooseData trace".split())
def c(x):
    if isinstance(x,str):return nm(x)
    h=x[0]
    if h=='A':return '['+' '.join(map(c,x[1:]))+']'
    if h=='lam':return '(\\ %s %s)'%(nm(x[1]),c(x[2]))
    if h=='builtin':return '#'+x[1]
    if h=='force':
        y=x[1]
        while y[0]=='force':y=y[1]
        return '#'+y[1] if y[0]=='builtin' else '!'+c(x[1])
    if h=='delay':return '~'+c(x[1])
    if h=='error':return 'error'
    if h=='case':return '(case '+' '.join(map(c,x[1:]))+')'
    if h=='constr':return '(constr '+x[1]+''.join(' '+c(y) for y in x[2:])+')'
    if h=='con':return str(x[2]) if len(x)<4 else str(x[1:])
    if h=='program':return c(x[2])
    return str(x)
sys.setrecursionlimit(20000);print(c(rd()))
