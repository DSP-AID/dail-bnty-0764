# Audit: Adriazola's open-statements list vs. the Lean dependency audit of `riemannHypothesis`

Repo audited (manuscript): `https://github.com/Adriazola/RH-Alpoge-Reconstruction` — reconstructed
HEAD `205d623e487f3c5d5a253a2915de321a522b61e1` (README "reconstructed HEAD").
Repo audited (Lean): `https://github.com/lsernau/grh-lean` — HEAD `72fead1f80235c144502ce9deb959304a0f687c4`,
tag `v1.0.0-riemann-hypothesis`, lean4 `v4.35.0` + pinned Mathlib.

## 1. What the bounty asks, and how it was answered

The list to audit is the manuscript's own list of **open statements** — what it calls
Section 19, "Open statements". That section was deleted at commit `74e2e2c` ("Integrate six
arguments and simplify K1"); its last full version is `manuscript/sec19_frontier.tex` at
commit `4e73536` (shipped verbatim as `data/sec19_frontier_4e73536.tex`). At HEAD the same
material lives on as Subsection **"Hypotheses in the final deduction"** (`sec:frontier`,
`manuscript/sec18_assembly.tex`; extract `data/sec18_frontier_head.tex`) plus the six-item list
in `README.md` (extract `data/readme_open_groups.md`). Both readings are audited item by item.

The Lean side is treated as ground truth exactly as the bounty says: the dependency audit of
`riemannHypothesis` in `lsernau/grh-lean`. `scripts/route_closure.py` re-computes that audit
from the import graph: **every one of the 803 modules in `grh/src` lies on the import closure of
`Main.lean`**, i.e. the whole tree feeds the single theorem `riemannHypothesis`; there are no
orphaned proofs. `scripts/axioms.sh` re-verifies the audit's other two facts: zero `sorry`,
zero `axiom`/`native_decide`/`implemented_by`/`@[extern]` in `grh/src` and `grh-compact/src`;
the only axioms on the route are `propext`, `Classical.choice`, `Quot.sound` (recorded in
`grh/comparator.json`). So "proved in Lean" = "a `theorem` in that tree", and the audit of the
manuscript list reduces to: **for each open statement, does a corresponding Lean theorem exist,
and does it actually say the same thing?** `scripts/probe_map.py` re-runs the presence/absence
evidence for every item; `tests/test_audit.py` asserts the load-bearing facts.

## 2. Headline verdict

**Not one item on the manuscript's open-statements list is fully certified by grh-lean, and the
manuscript never claims otherwise — but several statements it presents as backed by
"machine-checked counterparts" name Lean theorems that do not exist in this Lean repository at
all.** The strongest concrete flags:

1. **The §17.4.3 K1 bound has no Lean certification.** Sec 17.4.3 (`tw:effectiveK`,
   `data/sec17_4_3_effectiveK.tex`) proves a uniform bound
   `log|H^2(G_{L,S}, Z_p(e+1))| ≤ B_{C_K}` via Poitou–Tate duality, Soulé de la Torre's vanishing,
   and class-counting through cyclotomic layers. In grh-lean: **zero** hits for Poitou–Tate-based
   `H^2(G_{L,S}, Z_p(e+1))` cohomology of S-integers, Ferrero–Washington / μ=0, or Iwasawa
   main-conjecture inputs on that route (`Iwasawa` appears only in citations; `Ferrero`, `μ=0`: zero).
   The closest Lean object is `New.exists_length_shaOdd_le` (`grh/src/Lib/Cyclotomic/OddSha.lean`),
   which the file's own header disclaims: it bounds the length of a **model of odd cocycles**,
   "**no comparison with Ш^1 is proved**", only the finite-level `l ≡ 3 (4)` case, and for large `l`
   the needed bound "follows from" — but is not certified through — the Mazur–Wiles main conjecture.
   The repo's own `review/optimization_preservation/K1_proof_note.md` confirms: "**No Lean replay or
   independent review has been performed** for this note", and it tracks a *different* assertion
   also called Lemma K against the archived original (`GeneratorCountTuples/LemmaK.lean` — a file of
   the ~1.07M-declaration development, not of grh-lean).
2. **The cited "machine-checked counterparts" are names from the original development, not from
   grh-lean.** `sec14_bessel.tex:589–592` cites `seeSawWeilBiAction_commutes`, `flatLaw`,
   `contrLaw` as Lean facts backing the seesaw/periods argument. All three have **zero occurrences**
   anywhere in `grh-lean` (asserted in `tests/test_audit.py`). grh-lean's seesaw file
   (`Lib/Weil/Seesaw.lean`) proves different, differently-named results (`New.Exchange.modLift` …).
   The correspondence the manuscript gestures at resolves only against the archived original
   development, which is not public in this pairing — so per the bounty's own ground truth,
   those statements have **no Lean counterpart**.
3. **"Each of these statements is proved by the formal development" refers to the ~1.07M-declaration
   original, not to grh-lean** (`sec1_intro.tex:45–49`). Against grh-lean specifically, the audit
   below finds: weak base change ≠ (N1); no patching/classical-points machinery at all ≠ (N2);
   threshold constant `120 n q^{3/2}` absent ≠ (C2); no GSp4, no automorphy-lifting theorem, no
   patching ≠ (rank-four automorphy, tw:rankfour, Wach lifting estimate).

## 3. Item-by-item audit

Verdicts: **CERTIFIED** = Lean theorem states the same thing; **PARTIAL** = related Lean results
exist but the manuscript statement as given is not among them; **NONE** = no counterpart in the
`riemannHypothesis` dependency closure. Full grep evidence regenerated by `probe_map.py`
into `dist/statement_map.json`.

### 3.1 The six named open assertions (§19.1 / README groups)

| # | Manuscript statement (verbatim content, `data/sec19_frontier_4e73536.tex`) | Nearest grh-lean counterpart | Verdict / gap |
|---|---|---|---|
| **N1** | Isobaric base change of the Hecke character to `PGL_2/E`: automorphic, with the stated L-identity, local components, and uniqueness | `Lib/GaloisRep/BaseChange/PrimeDegreeTransfer.lean` (`New.exists_isWeakBaseChange_of_matching`, `New.IsStep`), `Arthur.lean`, `Solvent.lean` | **PARTIAL.** Lean gives only *weak* base change — matching L-factors at good places, built in prime-degree steps with `μ_5040`-type hypotheses, off a finite place set. The full isobaric lift with local components, the L-identity at all places, and uniqueness are not Lean theorems. |
| **N2** | Classical points at auxiliary level: nonabelian level raising, patching over a two-variable ring, one-dimensional branch | — (`patch`, `classical point`, `level raising`: zero hits in `grh/src`) | **NONE.** grh-lean's congruence machinery (`New/Congruences/*`) attaches representations to eigensystems by a different route; none of the N2 statements exists. |
| **C1** | Volume and flags: Tamagawa number of the mirabolic, flag counts, and the Siegel-mean identity | `Lib/General/TamagawaNumber.lean`; `Lib/SiegelWeil/WeilRep/WeilSiegel.lean` | **PARTIAL.** Ingredients certified; the assembled (C1) Siegel-mean identity is not stated as such. |
| **C2** | Archimedean decay at the threshold `120 n q^{3/2}`: matrix coefficients of the discrete series plus strong subconvexity | `Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean` | **PARTIAL.** Lean certifies ds coefficient decay and L² integrability of matrix coefficients; the threshold `120 n q^{3/2}` appears nowhere (the `120` constants in `grh/src` are unrelated sieve exponents). |
| **C3** | Near-orbit classification feeding the sieve | `Lib/SiegelWeil/OneVector/UnipotentMoments.lean`, `FinitePlaceDensity.lean`; `New/Spanning/MainTerm/GlobalSieve.lean` | **PARTIAL.** Unipotent-moment and sieve ingredients certified; the orbit-classification statement itself has no counterpart (`near orbit`: zero hits). |
| **K1** | Effective finiteness at bad primes — the uniform cohomology bound of Sec 17.4.3 (`tw:effectiveK`) | `Lib/Cyclotomic/OddSha.lean` (`New.exists_length_shaOdd_le`) | **PARTIAL at best, and the §17.4.3 route is uncertified** — see headline flag 1. Uniform length bound exists but for a *model of odd cocycles* at finite levels; `H^2(G_{L,S}, Z_p(e+1))`, Poitou–Tate, Soulé de la Torre, Ferrero–Washington: zero counterparts. |

### 3.2 The hypothesis paragraphs (§19.2–19.5 / sec:frontier paragraphs)

| Item | Nearest counterpart | Verdict / gap |
|---|---|---|
| **H2** (two archimedean estimates), **H3** (amplified second moment) | `Lib/DiscreteSeries/FlenstedJensen/*` | **PARTIAL.** Flensted-Jensen input certified; the assembled H2/H3 as consumed by Theorem A are not Lean theorems. |
| **Engines** (`r2:engines`: Hecke nondegeneracy; odd transfer + normalization, `r2:prop:Z1`) | `Lib/Adelic/Hecke/*`; `Lib/GLn/ShintaniLift.lean`; `New/Spanning/*` | **PARTIAL.** Hecke-algebra and Shintani-lift machinery certified; the engine statements (`nondeg`: zero hits) and prop Z1 themselves: none. |
| **L7** (period nonvanishing), **seesaw/periods/kernel expansion/main row/loop rows** (`w2:Sproof`) | `Lib/Weil/Seesaw.lean` | **NONE for the cited names.** `flatLaw`/`contrLaw`/`seeSawWeilBiAction_commutes` do not exist in grh-lean (headline flag 2); `kernel expansion`: zero hits. |
| **(I1)–(I17)** covolume comparison and **`w3:W3:unif`** (uniform Siegel-set count) | `New/Reduction/MainInequality.lean` (`TwistedLattice.CovolumeLe`, `IndexLe`); `OddSha.lean` | **PARTIAL.** Lean certifies a two-sided covolume/index inequality ("Theorems A and B") and the shaOdd bound; the (I1)–(I17) chain and W3:unif as stated are not Lean theorems. |
| **Rank-four automorphy and rigidity** (`tw:rankfour`, Wach lifting estimate, `lk:prop:ident`, `gd`, `d0`) | — (`GSp4`: zero hits; `automorphic`-lifting/`potently automorphic`: zero; `Wach`: one citation, answered by `Lib/PadicHodge/Kisin/Modules.lean`) | **NONE.** No GSp4, no automorphy-lifting theorem, no patching in the closure. Kisin-module machinery citing Wach exists but proves nothing like the manuscript's lifting estimate. |
| **Published inputs** (Gallagher Thm 7; C8/(C7); Thorner–Zaman + Stark (C9); Berger Thm 0.6/5.19; Rallis inner product vs Petersson; mass/formal-degree formulas; Ferrero–Washington) | `Lib/SiegelWeil/RallisInner/Doubling.lean` (+ inner-product files); `Lib/GLn/LocalLanglands/Petersson.lean`; `Lib/DiscreteSeries/Character/FormalDegree.lean` | **MIXED.** Rallis inner product/doubling, Petersson norms, formal degrees: **certified**. Gallagher, Thorner–Zaman, Stark, Ferrero–Washington: zero hits; Berger appears only as a header citation — Thm 0.6/5.19 has no counterpart. Note `grh/REFERENCES.md` itself: of 228 checked citations, only 66 places confirmed. |

### 3.3 Open statements the list **omits** (flag: list is not exhaustive)

- **The Vandiver-direction consequence itself.** README states the Vandiver-type corollary
  "is conditional on §17.4" — but §17/§19's own text (manuscript line "(G3) of Subsection 17.4,
  which lies outside the hypotheses of the published automorphy lifting theorem") shows (G3) is an
  *additional standing assumption*, and Sec 17.4.3's K1 bound is the very thing Lean doesn't
  certify (§3.1 K1). The list's K1 entry does not disclose this dependency chain.
- **The three places the README itself names as unverified**: §5 (K2), §6 (kernel-expansion
  uniqueness), §8 (odd-transfer normalization) — the sec:frontier successor at HEAD absorbs kernel
  expansion and odd transfer into "engines"/"L7" but grh-lean certifies neither (rows above).
- **The `1.07M-declaration formal development` claim** ("The formal development proves each of
  these statements", intro) is outside grh-lean's scope entirely; the repo README records that
  grh-lean was written *from* that archive with AI assistance and has had **no human review**.
- **The Vandiver-direction strength finding.** README (line 196): the window bound on Tate–Shafarevich
  groups implies a Vandiver-direction bound **stronger than the published bounds of Soulé (1999) and
  de la Torre Durán (2026)**, derived from an automorphy statement for residually reducible
  representations that lies **outside the hypotheses of the published automorphy lifting theorems** —
  stated as a hypothesis, not claimed. The §19/README open list never connects this to K1's uncertified
  status (§3.1 row K1), though §17.4.3 is exactly the input that would need it.
- **The external-boundary caveat.** README line 219: literature verification "under way, not complete";
  the largest external region (CM-field Galois representations, Harris–Taylor/Shin/Chenevier–Harris/
  Caraiani) has had no source-fidelity check. Consistent with grh-lean's own `REFERENCES.md`: of 228
  compared citations, only 66 places confirmed.

## 4. What *is* certified (for completeness)

`theorem riemannHypothesis` itself, plus `primeNumberTheorem`, `generalizedRiemannHypothesis`
(bounded conductors), `davenport`, `multiplicativeChaos`, from 803 modules and only the three
standard axioms; Tamagawa numbers, Weil–Siegel, Rallis inner products/doubling, Petersson, formal
degrees, Flensted–Jensen decay, weak base change, the Kisin-module replacement of Wach modules,
the shaOdd length bound, and the MainInequality covolume/index sandwich. The audit scripts in
`scripts/` re-derive all of this on a clean machine.

## 5. Reproducibility

`bash run_all.sh` regenerates `dist/statement_map.json`, `dist/route_closure.json`,
`dist/axiom_audit.txt`, `dist/self_check.txt`, `dist/samples.sha256`. No network, no keys;
repo-dependent checks skip gracefully if the two audited repos are absent.
