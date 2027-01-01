#!/bin/bash
# web.sh < lines of "url name": saves pages in dl/golf/web
cd "$(dirname "$0")/../dl/golf/web" || exit 1
while read -r u n; do curl -sL -m 25 -A "curl" "$u" -o "$n.html" -w "$n %{http_code} %{size_download}\n"; done
