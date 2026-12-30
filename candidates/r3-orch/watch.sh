#!/bin/zsh
# watch.sh LAST_COMMENT_ID CODE_ID: every minute, looks at the Round 2 thread, the contract, the judge, the rules and the bot; stops and prints what changed. Heartbeat in watch.beat.
code() { local o="" s; for p in scripts/round2 bounty/round-2 CHEAPER.md .github/workflows; do s=$(gh api "repos/Ennyw/Gigsy/commits?path=$p&per_page=1" -q '.[0].sha[0:10]' 2>/dev/null); [ -n "$s" ] || return 1; o="$o$s."; done; echo $o; }
[ "$1" = code ] && { code; exit; }
B=candidates/r3-orch/watch.beat; end=$(( $(date +%s) + 8*3600 ))
while [ $(date +%s) -lt $end ]; do
  L=$(gh api --paginate 'repos/Ennyw/Gigsy/issues/47/comments?per_page=100' -q '.[].id' 2>/dev/null | tail -1); M=$(code)
  if [ -n "$L" ] && [ -n "$M" ]; then
    echo "$(date -u) $L $M" > $B
    if [ "$L" != "$1" ] || [ "$M" != "$2" ]; then
      date -u; echo "code $M (was $2)"; gh api --paginate 'repos/Ennyw/Gigsy/issues/47/comments?per_page=100' -q ".[]|select(.id>$1)|\"\(.id) \(.user.login) \(.created_at) \(.html_url)\n\(.body[0:1200])\""; exit 0
    fi
  fi
  sleep 60
done; echo "8 hours without a change"
