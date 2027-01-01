"""near.py NAME[-TAG]: writes the cheapest run for each size as near/NAME-BITS.src, and says which were on disk already"""
import sys,os,subprocess
A=os.path.dirname(os.path.abspath(__file__)); n=sys.argv[1]; base=n.split('.')[0]
os.makedirs(A+'/near',exist_ok=True)
for l in open(f'{A}/arch/{n}.tsv.bytes'):
    p,b,s=l.rstrip('\n').split('\t'); f=f'{A}/near/{n}-{b}.src'; open(f,'w').write(s+'\n'); print(p,b,f)
