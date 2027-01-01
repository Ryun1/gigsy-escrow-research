#!/bin/bash
# table.sh: core/open.txt, the cheapest openings for each (keys' list run VK/3 times, signers' list VS/3 times). Lines: VK VS BITS MEM CPU PRICE PROGRAM
cd "$(dirname "$0")/loopdp" || exit 1; : > ../core/open.tmp
for k in $(seq 3 24); do for v in $(seq 3 24); do ./target/release/loopdp two-of-three --vk "$k" --vs "$v" --under 2900 | sed -n "s/^P /$k $v /p" >> ../core/open.tmp || exit 1; done; done; mv ../core/open.tmp ../core/open.txt; wc -l ../core/open.txt
