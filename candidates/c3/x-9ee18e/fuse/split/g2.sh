E='(\ h j m (case m [(case KEYS h) h]))'; X1='[[[p b] a] unit]'; X3='[[p b] a]'
echo "#### given"; START="$X1" STEP="$E" END=p ./gu.sh 5 1H 5036.23;  START="$X3" STEP="$E" END=p ./gu.sh 5 3H 5074.18
echo "#### controls: start open"
START='?28:b,p' STEP="$E" END=p ./gu.sh 10 1H 5036.23
START='?28:b,p' STEP="$E" END=p ./gu.sh 10 3H 5074.18
echo "#### at the limit, one piece open"
START="$X1" END=p STEP='?22' ./gu.sh 15 1H 5000.005
START="$X3" END=p STEP='?22' ./gu.sh 15 3H 5000.005
START="$X1" STEP="$E" ./gu.sh 15 1H 5000.005
START="$X3" STEP="$E" ./gu.sh 15 3H 5000.005
