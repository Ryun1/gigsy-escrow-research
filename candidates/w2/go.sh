# go.sh PROG REGION:EXTRA[:KEEP..] ..    one slot for the whole list
p=$1; shift; NAMES=candidates/w2/$p.names exec sh candidates/w0/run.sh cpu candidates/w2/rf6 candidates/x0/fast/cases.txt candidates/w2/$p.tok "$@"
