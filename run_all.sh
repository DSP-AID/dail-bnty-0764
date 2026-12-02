#!/usr/bin/env bash
# One-command verification: probe map + route closure + axiom audit + tests,
# writing machine-readable results to ../dist/. No network, no API keys.
set -eu
cd "$(dirname "$0")"
mkdir -p ../dist
python3 scripts/probe_map.py --out ../dist/statement_map.json | tail -1 >/dev/null
python3 scripts/route_closure.py --out ../dist/route_closure.json | tail -1 >/dev/null
bash scripts/axioms.sh > ../dist/axiom_audit.txt
python3 tests/test_audit.py | tee ../dist/self_check.txt
sha256sum data/* | sort > ../dist/samples.sha256
echo "all artifacts in ../dist/"
