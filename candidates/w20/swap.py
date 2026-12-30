from pathlib import Path
W=Path(__file__).resolve().parent
def end(s,i):
    d=0;k=i
    while True:
        d+=(s[k] in '[(')-(s[k] in '])'); k+=1
        if d==0: return k
def sw(s):
    j=s.index('] poster] #chooseList') if '] poster] #chooseList' in s else s.index(') poster] #chooseList')
    i=[i for i in range(j) if s.startswith('(case [#equalsData ',i) and end(s,i+6)==j+len('] poster]')][-1]+len('(case [#equalsData ')
    x=s[i:j+1]; return s[:i]+'poster '+x+s[j+1+len(' poster'):]
for n in('UNSAFE-g-b11038','UNSAFE-g-c2','UNSAFE-g-c10'):
    (W/(n+'-swap.src')).write_text(sw((W/(n+'.src')).read_text()))
