# DAiL bounty bnty_0764 — audit of the open-statements list vs. the `riemannHypothesis` Lean audit

Read **`REPORT.md`** first: item-by-item verdicts on every statement in the manuscript's
open-statements list (Section 19 at `4e73536`, "Hypotheses in the final deduction" at HEAD),
each checked against the dependency closure of `riemannHypothesis` in `lsernau/grh-lean`.

    bash run_all.sh        # regenerate all machine-readable results into ../dist/

- `scripts/route_closure.py` — re-computes the Lean dependency audit (import closure of `Main.lean`).
- `scripts/probe_map.py` — per-item counterpart probes with live grep evidence.
- `scripts/axioms.sh` — sorry / axiom / escape hatch audit of both Lean editions.
- `tests/test_audit.py` — asserts the load-bearing findings.
- `data/` — verbatim samples of the audited text (Section 19 at `4e73536`, the HEAD successor,
  Sec 17.4.3, README open groups, K1 note, grh-lean references/comparator extracts).

Audited sources: `Adriazola/RH-Alpoge-Reconstruction` @ `205d623`, `lsernau/grh-lean` @
`72fead1` (tag `v1.0.0-riemann-hypothesis`). Scripts default to `../../../repos/...`; override with
`--repo DIR` / `GRH_LEAN_REPO`. No network access or API keys needed.
