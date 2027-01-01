P='(\ q (case KEYS [q q]))'; E3='(\ h j m (case m [(case KEYS h) h]))'
STEP="$P" ./go.sh 20 G 5002.53
STEP="$P" ./go.sh 20 G 5000.005
STEP="$E3" ./go.sh 15 H 5000.005
STEP="$E3" ./go.sh 15 H 5101.95
STEP="(\ h m (case m [(case KEYS h) h]))" ./go.sh 15 Y 5000.005
START='[p b]' ./go.sh 15 G 5000.005
