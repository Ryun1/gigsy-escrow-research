export START='?12:b' END='?12'
P='(\ q (case KEYS [q q]))'
STEP="$P" ./go.sh 25 G 5000.005
STEP="$P" ./go.sh 10 G 5000.005 --lets 1 --lits 0
STEP="$P" ./go.sh 10 G 5000.005 --lets 1
STEP="$P" ./go.sh 10 G 5000.005 --lets 2 --lits 0
