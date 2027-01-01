#!/bin/bash
# try.sh ARGS..: one run of the core search, through slot.sh
cd "$(dirname "$0")/core" || exit 1; exec ../../../slot.sh ./target/release/core2 "$@"
