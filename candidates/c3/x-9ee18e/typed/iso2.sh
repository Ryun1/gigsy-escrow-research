. ./iso.sh > /dev/null
K="--kind n=L,s=x --eager"
gg R73+P48 "$(t '?73:n,y,s,s;' '?48:o;' unit '[p b]')"
gg R+P48,kinds "$(t "$R" '?48:o;' unit '[p b]')" $K
gg R73+P,kinds "$(t '?73:n,y,s,s;' '?48:o;' unit '[p b]')" $K
gg R73+arg "$(t '?73:n,y,s,s;' "$P" '?8;' '[p b]')"
gg P48+arg "$(t "$R" '?48:o;' '?8;' '[p b]')"
gg all "$(t '?73:n,y,s,s;' '?48:o;' '?8;' '[p b]')"
gg all,s=s "$(t '?73:n,y,s,s;' '?48:o;' '?8;' '[p b]')" --kind n=L --eager
gg grp "$(t "$R" '?8@5:o;' unit '?76@5:b,p;')"
gg grp60 "$(t "$R" '?8@5:o;' unit '?60@5:b,p;')"
gg grp50 "$(t "$R" '?8@5:o;' unit '?50@5:b,p;')"
