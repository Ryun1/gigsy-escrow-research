from fast import *
n=sys.argv[1]; c=contract(n)
for h,nm,o in [((),(),()),(('RHU',),(),()),((),('hd',),()),((),(),('open',)),((),(),('openG',))]:
    sv=Fast(c.sc,c.seg,helpers=h,named=nm,opens=o); t,bs=sv.go(); x=sv.write(sv.lay(bs),c.tree); l=linear(c.name,x)
    print(h,nm,o,round(t+(c.fixed or 0),1),l and round(l[0],1), l and l[1]); print('   ',[ (b[0],b[1],b[2],g['wn']) for b,g in bs]); print('   ',x)
