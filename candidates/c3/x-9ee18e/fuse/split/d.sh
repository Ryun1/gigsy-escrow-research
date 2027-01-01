P='(\ q (case KEYS [q q]))'
export START='?28:b,p' END='?12:p' STEP="$P"
./go.sh 20 G 5000.005 --lits 0 --lets 1
./go.sh 20 G 5000.005 --lits 0 --lets 1 --par 12 --aref 8
START='?28:b,p' END='?30:p' ./go.sh 20 G 5000.005
