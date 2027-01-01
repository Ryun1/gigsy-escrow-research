"""gt.py: templates t/ORDER-BUILD-OPEN.t. ORDER: the four names, k = x n (next key, rest of the keys), s = the walk itself, y = the signer; the last ones are the ones a hit leaves open.
BUILD: g = step p outside, w = START (g668); 1 = option opened round the step, w = START then a dummy, main (case (case S w) w) (u1); 3 = the same without dummy, main [w [w S]] (u3).
OPEN: letters of what's open: P step, S start, R next round with the end, H hit, M main."""
import itertools
S='(UL (HL FLD))'; M1=f'(case (case {S} w) w)'; M3=f'[w [w {S}]]'
def frame(o,op):
    nm={'k':'x n','s':'s','y':'y'}; N=' '.join(nm[c] for c in o); hit='?12;' if 'H' in op else '(\\ m m)'
    return f"(\\ {N} (eq x y ?73:n,y,s,s; {hit}))"
def build(o,b,op):
    B=frame(o,op); st='?76@5:b,p;k'
    if 'M' in op:
        if b=='g': return f"[(\\ p [(\\ ! b ?88@5:b,p;ks) {B}]) ?8@5;ks]"
        return f"[(\\ ! W ?24:W;s) (case OPT (\\ o [(\\ p [(\\ ! b ?76@5:b,p;) {B}]) ?8@5:o;]))]"
    if b=='g': return f"[(\\ p [(\\ ! b [(\\ w {M1}) {st}]) {B}]) ?8@5;k]"
    m=M1 if b=='1' else M3; a=' ?8;]' if b=='1' else ''
    return f"[(\\ w {m}) {'[' if a else ''}(case OPT (\\ o [(\\ p [(\\ ! b ?76@5:b,p;) {B}]) ?8@5:o;])){a}]"
if __name__=='__main__':
    for o in ('sky','ksy','kys','yks','syk','ysk'):
        for b in 'g13':
            for op in ('PSR','PSRH','PSRM','PSRHM'):
                if 'M' in op and b=='3': continue
                open(f't/{o}-{b}-{op}.t','w').write(build(o,b,op)+'\n')
