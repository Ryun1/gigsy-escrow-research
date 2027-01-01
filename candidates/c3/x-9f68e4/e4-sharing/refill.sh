#!/bin/bash
# refill.sh NAME [OPTIONS]: lab/c3/refill on one of this folder's programs, with finds written to refill/found here
R=/Users/xxxx/auto-research/gigsy-escrow-research; E=$R/candidates/c3/x-9f68e4/e4-sharing; n=$1; shift
cd $E/refill && exec nice -n 10 $R/lab/c3/refill/target/release/refill $R/lab/c3/work/escrow.cases $E/$n.tok "$@"
