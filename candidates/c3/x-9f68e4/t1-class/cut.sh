#!/bin/bash
# cut.sh LIST LOG: the lines of LIST that LOG says were cut off
while read -r n; do grep -F "$n | " "$1"; done < <(awk '/^## /{n=$2} /CUT OFF/{print n}' "$2" | sort -u)
