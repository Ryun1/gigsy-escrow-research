import sys; sys.path.insert(0,'candidates/n2-cleanroom'); sys.path.insert(0,'lab')
from t import load
for f in sys.argv[1:]:
    s=load(f); open(f,'w').write(open(f).read().rstrip()+ ' '+s[len(s):]) if False else open(f.replace('.src','.bal.src'),'w').write(s+'\n')
