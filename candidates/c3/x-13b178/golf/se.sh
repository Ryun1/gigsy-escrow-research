#!/bin/bash
# se.sh PATH OUT : fetch from the Stack Exchange API into dl/golf/se
curl -s --compressed "https://api.stackexchange.com/2.3/$1" -o "$(dirname "$0")/../dl/golf/se/$2"; sleep 0.2
