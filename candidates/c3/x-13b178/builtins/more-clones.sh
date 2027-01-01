#!/bin/bash
cd "$(dirname "$0")/../dl/builtins"; C="bash ../../builtins/clone.sh"; G=https://github.com
$C catalyst $G/input-output-hk/catalyst-onchain-libs src/plutarch-onchain-lib
$C wsc $G/input-output-hk/wsc-poc src/programmable-tokens-onchain
$C plutarch2 $G/mlabs-haskell/plutarch src
$C v4chal $G/Cerkoryn/plutus-v4-challenges challenges/plutus-v4-value-builtins
$C scarab $G/KD5UJC-XYZ/scarab uplc/src/main docs examples
du -sh .
