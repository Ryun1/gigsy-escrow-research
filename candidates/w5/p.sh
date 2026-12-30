# p.sh OUT ARGS..: one enumeration run, result appended to OUT (sorted, first 12 solutions)
cd /Users/xxxx/auto-research/gigsy-escrow-research/candidates/w5; o=$1; shift; ./fsyn "$@" 2>&1 | sort -u | tail -12 >> $o
