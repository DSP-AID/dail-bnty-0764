# The uniform bound at the bad primes

Working proof for independent review, 24 November 2026. The argument in §§1–3 is an alternative derivation of the quantitative assertion in manuscript §17 and §19.1(K1). Section 4 gives a separate proof of one of the archive's intermediate estimates. Section 5 records the outstanding comparison for a different assertion also called Lemma K.

The local archive has SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`, in agreement with the K1 handoff. Source references below are relative to `src/lean/src`. No Lean replay or independent review has been performed for this note.

## 1. From cohomology to an exponent and a generator count

For the literal archive target see `Formalism/SharpRestriction/ValuationFrobeniusEpsilon/UnitaryThreeIrreduciblePoints.lean:192–199`. In the same directory, `InstLocalRingSymplecticCoefficients.lean:1317–1319` identifies the abstract space with the quotient of `SelP` by coboundaries. Lines 142–186 identify continuous cocycles and the unramified condition away from $p$. At $p$, line 1423 asserts that a locally trivial cocycle belongs to `bkf`. To invoke Kato one needs the implication in a different direction: a global SelP cocycle must restrict at $p$ to a Bloch–Kato finite class. Line 1423 does not imply this. Likewise `IsRi` at line 1777 matches geometric Frobenius with Hecke data. One still needs the normalized classical newform realization for this very representation, including coefficient descent and the dual/Tate-twist convention. Neither the abstract name nor its Hodge–Tate multiset establishes these identifications. The source dependency audit adds a distinction. In the repository's November 22 table `audit/final_certification/Global_Ownership.tsv.gz`, both the quantitative `UpperTheory.V.LemmaK` and the separate two-twist `KatoTwoW` have exact dependency edges. The abstract `Formalism.MainNotions.V.LemmaK` and its `adm6` wrapper appear only through heuristic dot-notation edges. I traced a file-import path from Main to both formalism modules. This verifies that the declarations are available there; use of the abstract proposition by the final theorem remains undecided. The exact-edge `KatoTwoW.lean:10–14` already takes an attached classical newform as a hypothesis and asks for the trivial and quadratic twists. The public manuscript treats that application in §17. Do not turn the ambiguous dependency into a new manuscript hypothesis without establishing a real mathematical use.

**Review decision.** Check the finite-level cell count, transfer, Hurewicz and arithmetic comparison in §§1–3 independently before changing the public status. The separate Selmer interface and the archive's internal proof are open at the Kimi packet's scope.

## References

- C. Weibel, *Algebraic K-Theory of Rings of Integers in Local and Global Fields*, Theorem 73. https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/weibel-ints.pdf
- C. Weibel, *The K-book*, IV.1.14.1 and IV.1.17–18. https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf
- E. Bayer-Fluckiger, V. Emery and J. Houriet, *Hermitian lattices and bounds in K-theory of algebraic integers*, §§2.3, 3.1, Corollary 5.2. https://www2.math.ethz.ch/EMIS/journals/DMJDMV/vol-merkurjev/bayer_emery_houriet.pdf
