#!/bin/bash
cd "$(dirname "$0")/../dl/builtins"; C="bash ../../builtins/clone.sh"; G=https://github.com
$C stdlib $G/aiken-lang/stdlib lib
$C plutarch $G/Plutonomicon/plutarch-plutus Plutarch plutarch-ledger-api plutarch-extra
$C scalus $G/scalus3/scalus scalus-core/shared/src/main scalus-examples docs
$C cips $G/cardano-foundation/CIPs CIP-0109 CIP-0121 CIP-0122 CIP-0123 CIP-0132 CIP-0133 CIP-0138 CIP-0153 CIP-0156 CIP-0381 CIP-0085 CIP-0117 CIP-0168
$C midgard $G/Anastasia-Labs/midgard onchain
$C hydra $G/cardano-scaling/hydra hydra-plutus
$C aiken $G/aiken-lang/aiken crates/aiken-lang/src/gen_uplc crates/uplc/src/optimize crates/uplc/src/machine
$C designpat $G/Anastasia-Labs/aiken-design-patterns lib
ls . cips; du -sh .
