#!/bin/bash
# t.sh LEVEL FILE..: closes open brackets at the end of each file, then prices it
cd /Users/xxxx/auto-research/gigsy-escrow-research; L=$1; shift
for f in "$@"; do python3 - "$f" <<'P'
import sys,re
p=sys.argv[1]; s=open(p).read().rstrip(); s=re.sub(r'[)\]\s]+$','',s) if False else s
st=[]; out=[]; com=False
for ch in s:
    if ch==';': com=True
    if ch=='\n': com=False
    if not com:
        if ch in '([': st.append(ch)
        elif ch in ')]':
            if not st: continue
            o=st.pop(); assert (o,ch) in (('(',')'),('[',']')), ('mismatch near', ''.join(out)[-60:])
    out.append(ch)
out+=[{'(':')','[':']'}[o] for o in reversed(st)]
open(p,'w').write(''.join(out)+'\n')
P
printf '%s ' "$(basename $f)"; lab/c3/moves.sh $L $f --check; done
