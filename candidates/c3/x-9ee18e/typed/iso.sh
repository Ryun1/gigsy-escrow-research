X=bin/v20
M='(case (case (UL (HL FLD)) w) w)'; P='(\ h _ m (case m [(case (KO o) h) h]))'; R='[(case n s p) s y]'
gg(){ echo "$1 :: $($X "$2" --under 5036.3 --cmin 12 --secs 5 --show 1 --glue 10 --first 10 "${@:3}" 2>&1 | tail -1 | cut -c1-90)"; }
t(){ echo "[(\\ w $M) [(case OPT (\\ o [(\\ p [(\\ ! b $4) (\\ x n s y (eq x y $1 (\\ m m)))]) $2])) $3]]"; }
gg full "$(t "$R" "$P" unit '[p b]')"
gg arg8 "$(t "$R" "$P" '?8;' '[p b]')"
gg arg "$(t "$R" "$P" '?' '[p b]')"
gg P48 "$(t "$R" '?48:o;' unit '[p b]')"
gg P48nocap "$(t "$R" '?48:o' unit '[p b]')"
gg Pq "$(t "$R" '?' unit '[p b]')"
gg R73 "$(t '?73:n,y,s,s;' "$P" unit '[p b]')"
gg b28 "$(t "$R" "$P" unit '?28:b,p;')"
gg bq "$(t "$R" "$P" unit '?')"
gg R73kind "$(t '?73:n,y,s,s;' "$P" unit '[p b]')" --kind n=L,s=x --eager
gg Rkind "$(t "$R" "$P" unit '[p b]')" --kind n=L,s=x --eager
