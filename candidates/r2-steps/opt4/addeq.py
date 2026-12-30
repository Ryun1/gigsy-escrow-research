import glob; D='candidates/r2-steps/opt4/'
have={open(f).read().strip() for f in glob.glob(D+'s/*')}; n=0
for l in open(D+'eq.tok').read().splitlines():
    if l.strip() not in have: open(D+'s/a_a_%02d'%(len(glob.glob(D+'s/a_a_*'))),'w').write(l+"\n"); n+=1
print("added",n)
