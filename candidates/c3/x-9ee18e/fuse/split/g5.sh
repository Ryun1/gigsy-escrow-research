E='(\ h j m (case m [(case KEYS h) h]))'; X1='[[[p b] a] unit]'; X3='[[p b] a]'; L=5000.005; RB='?75:n,y,h,h,p'
r(){ ./gu.sh "$@" | cut -c1-330; }
echo "## main+start: control, limit"
MAIN='?32:w,w' STEP="$E" START='?28:b,p' END=p r 50 3H 5036.23
MAIN='?32:w,w' STEP="$E" START='?28:b,p' END=p r 55 3H $L
echo "## step+start, END=p: u1 control, u3 control, limits"
STEP='?60' START='?28:b,p' END=p r 50 1H 5036.23
STEP='?60' START='?28:b,p' END=p r 50 3H 5074.18
STEP='?60' START='?28:b,p' END=p r 55 1H $L; STEP='?60' START='?28:b,p' END=p r 55 3H $L
echo "## step+round: u1 control, u3 control, limits"
START="$X1" STEP='?38' ROUND="$RB" r 50 1HR 5036.23; START="$X3" STEP='?60' ROUND="$RB" r 50 3HR 5074.18
START="$X1" STEP='?38' ROUND="$RB" r 55 1HR $L; START="$X3" STEP='?60' ROUND="$RB" r 55 3HR $L
echo ALLDONE
