#!/usr/bin/env bash
# Axiom / sorry audit of the grh-lean proof tree (clean machine: grep only).
set -u
REPO="${1:-../../../repos/grh-lean}"
cd "$REPO" || exit 2
echo "== toolchain =="
cat grh/lean-toolchain
echo "== sorry in grh/src and grh-compact/src =="
grep -rEnw --include=*.lean "sorry" grh/src grh-compact/src | wc -l
echo "== axioms / escapes =="
grep -rnE --include=*.lean "^axiom |native_decide|implemented_by|@\[extern" grh/src grh-compact/src | wc -l
echo "== PrintAxioms.lean (the project's own axiom check) =="
cat grh/scripts/PrintAxioms.lean
echo "== permitted axioms recorded by the harness config =="
grep -A5 permitted_axioms grh/comparator.json | head -7
