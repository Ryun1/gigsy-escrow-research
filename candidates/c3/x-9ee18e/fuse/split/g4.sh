E='(\ h j m (case m [(case KEYS h) h]))'; X1='[[[p b] a] unit]'; X3='[[p b] a]'; L=5000.005; RB='?75:n,y,h,h,p'
r(){ ./gu.sh "$@" | cut -c1-330; }
echo "## main+start: 3H with main open holds u1 and u3 both"
MAIN='?16' STEP="$E" START='?28:b,p' END=p r 55 3H 5036.23
MAIN='?16' STEP="$E" START='?28:b,p' END=p r 55 3H $L
echo "## step+start, END=p"
STEP='?22' START='?28:b,p' END=p r 55 1H $L; STEP='?22' START='?28:b,p' END=p r 55 3H $L
echo "## step+round"
START="$X1" STEP='?22' ROUND="$RB" r 55 1HR $L; START="$X3" STEP='?22' ROUND="$RB" r 55 3HR $L
echo "## step+end, the one cut off"; START="$X3" STEP='?22' END='?12:p' r 55 3H $L
echo ALLDONE
