#!/bin/bash
# build.sh VERSION: builds lazy/ and keeps it as lazy-VERSION; the old binary stays when the build fails
cd "$(dirname "$0")/lazy" || exit 1; cargo build --release 2>&1 | grep -E "^error" -A8; [ "${PIPESTATUS[0]}" = 0 ] && cp target/release/lazy ../lazy-$1 && echo "built lazy-$1"
