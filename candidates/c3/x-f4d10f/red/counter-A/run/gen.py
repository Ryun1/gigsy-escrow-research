"""gen.py: attackA.py = the groups of w-b87ff1-red/attack7756.py (copied), new groups, mutants made for counter-A."""
from pathlib import Path
H=Path(__file__).resolve().parent; L=(H/"../../../../w-b87ff1-red/attack7756.py").resolve().read_text().split("\n")
i0=next(i for i,l in enumerate(L) if l.startswith("def tx_(")); i1=next(i for i,l in enumerate(L) if l.startswith('print("group: contexts'))
body="\n".join(L[i0:i1]).replace('N//3','NR//3').replace('for i in range(N): go(count(r),"random",i<2500)','for i in range(NR): go(count(r),"random",i<2500)')
(H/"attackA.py").write_text((H/"top.py").read_text()+"\n"+body+"\n"+(H/"more.py").read_text())
