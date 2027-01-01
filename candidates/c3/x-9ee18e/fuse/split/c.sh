P='(\ q (case KEYS [q q]))'; Q='(\ q [(case KEYS q) q])'
echo "-- control"; START='?28:b,p' END='?12:p' STEP="$P" ./go.sh 40 G 5002.53
echo "-- end names p"; START='?28:b,p' END='?12:p' STEP="$P" ./go.sh 45 G 5000.005
echo "-- end does not name p"; START='?40:b,p,p' END='?12' STEP="$P" ./go.sh 30 G 5000.005
