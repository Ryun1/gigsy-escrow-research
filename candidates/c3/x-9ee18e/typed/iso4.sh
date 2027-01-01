. ./iso.sh > /dev/null
for r in '?73:n,y,s,s;' '?73:n,y,s,s' '?' '[(case n s p) ? ?]' '[(case n ? ?) s y]' '[(case n ? p) s ?]' ; do
for p in '(\ h _ m ?)' '(\ h _ ?)' '(\ h ?)' '?'; do gg "$r  $p" "$(t "$r" "$p" unit '[p b]')"; done; done
