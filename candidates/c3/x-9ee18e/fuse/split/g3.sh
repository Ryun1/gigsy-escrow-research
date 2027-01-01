E='(\ h j m (case m [(case KEYS h) h]))'; X1='[[[p b] a] unit]'; X3='[[p b] a]'; L=5000.005
r(){ ./gu.sh "$@" | cut -c1-330; }
echo "## B start+end";  STEP="$E" START='?28:b,p' END='?12' r 25 1H $L; STEP="$E" START='?28:b,p' END='?12' r 25 3H $L
echo "## A step+end";   START="$X1" STEP='?22' END='?12' r 25 1H $L; START="$X3" STEP='?22' END='?12' r 25 3H $L
echo "## D main";       MAIN='?16' START="$X1" STEP="$E" END=p r 15 1H $L; MAIN='?16' START="$X3" STEP="$E" END=p r 15 3H $L
echo "## D control";    MAIN='?16' START="$X1" STEP="$E" END=p r 20 1H 5036.23; MAIN='?16' START="$X3" STEP="$E" END=p r 20 3H 5074.18
echo "## E round";      START="$X1" STEP="$E" ROUND='?40' r 25 1HR $L; START="$X3" STEP="$E" ROUND='?40' r 25 3HR $L
echo "## E control";    START="$X1" STEP="$E" ROUND='?40' r 30 1HR 5036.23;  START="$X3" STEP="$E" ROUND='?40' r 30 3HR 5074.18
echo "## F hit+main";   MAIN='?16' HITB='?8' START="$X1" STEP="$E" END=p r 25 1H $L; MAIN='?16' HITB='?8' START="$X3" STEP="$E" END=p r 25 3H $L
echo ALLDONE
