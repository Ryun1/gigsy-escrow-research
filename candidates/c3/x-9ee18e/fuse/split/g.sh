E='(\ h j m (case m [(case KEYS h) h]))'
echo "#### controls, one piece open"
START='[p b]' STEP="$E" ./gu.sh 10 1H 5036.23
STEP="$E" END=p ./gu.sh 10 1H 5036.23
START='[p b]' END=p STEP='?22' ./gu.sh 10 1H 5036.23
START='[p b]' STEP="$E" ./gu.sh 10 3H 5074.18
STEP="$E" END=p ./gu.sh 10 3H 5074.18
START='[p b]' END=p STEP='?22' ./gu.sh 10 3H 5074.18
