"""tally.py [LOG..]: one line per kind of run in sweep.log: parts finished, sets tried, cut off, anything found"""
import re,sys; from collections import OrderedDict
for f in sys.argv[1:] or ['sweep.log']:
    k=OrderedDict()
    for b in open(f).read().split('## ')[1:]:
        l=b.split('\n'); n=re.sub(r' --part \d+/',' in parts of ',l[0]); r=k.setdefault(n,[0,0,0,0]); r[0]+='   finished' in l; r[1]+=sum(int(x) for x in re.findall(r'(\d+) sets with openers tried',b)); r[2]+='CUT OFF' in b; r[3]+=any(re.match(r'\d+\.\d+ \d+ bits',x) for x in l)
    print(f); [print(f'  {a} done, {t} sets, {c} cut off, {g} with a find | {n}') for n,(a,t,c,g) in k.items()]
