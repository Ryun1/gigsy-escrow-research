#!/bin/sh
# t.sh name [fast] : balance q/name.txt into q/name.src and price it
D=candidates/fresh2/q
for n in "$@"; do [ "$n" = fast ] && continue; python3 $D/bal.py $D/$n.txt $D/$n.src || exit 1
sh candidates/fresh2/tool.sh price $D/$n.src | grep -v ^reference
case " $* " in *" fast "*) sh candidates/fresh2/tool.sh fast $D/$n.src;; esac; done
