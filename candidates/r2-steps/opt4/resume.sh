cd /Users/xxxx/auto-research/gigsy-escrow-research
.venv/bin/python -c 'import sys; sys.path[:0]=["lab/r2","lab"]; import check; check.JOBS=1; a=["round2","candidates/r2-steps/both-tags-1510.src","--full"]; sys.argv[1:]=a; check.main(a) if check.main.__code__.co_argcount else check.main()' > candidates/r2-steps/both-tags-full.log 2>&1
cd candidates/r2-steps/opt4; STOP=$(( $(date +%s) + 7200 )) sh run.sh
