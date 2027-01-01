#!/bin/bash
cd "$(dirname "$0")/../../../.."; F=$(find candidates/c3 inbox lab/c3 -name '*.md' -not -path '*/node_modules/*')
while IFS='|' read -r name re; do echo "### $name"; grep -niE "$re" $F | sed 's#candidates/c3/##' | cut -c1-330 | head -6; done <<'P'
interpreter / path as data|interpreter|path (as|in) (a )?(byte|data|list|constant)|bytecode
serialise|serialiseData|serialise the
whole-tree walk|whole tree|generic (fold|walk)|visits every|every node|any depth
repeat by numeral|church|numeral|apply .* n times|twice combinator
program's own function reused|entry function|program itself|own top|outermost lambda|whole program .* loop
data list equality|equalsData .* (list|tail)|compare .* lists? at once
fold without knot|no knot|without recursion|unroll
case on constant list / data|constant list|case .* on a constant
map lookups|unMapData.*(datum|value)|as a map
failure as control|run out|budget .* instead of fail
constr as state / streams|constr 0|scott|stream
P
