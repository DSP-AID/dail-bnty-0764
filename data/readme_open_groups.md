>
> This morning I posted a manuscript and repository status reflecting the result of a global dependency audit: every live internal dependency in the Lean route had been assigned either to a reconstructed mathematical mechanism or to an explicit external boundary. I want to clarify that this was a statement about coverage of the formal route, not a claim that every internal theorem had already been written out as a complete conventional proof.
>
> A referee pass this afternoon pushed the human-proof audit further and found that the list of open statements in the current manuscript is incomplete. The largest newly exposed piece is a $\mathrm{GSp}_4$ argument that had been absorbed into the non-generic cases. The referee also isolated several points that need specialist attention, including `RegDet`, a patching step that moves between different points, and the role of the internal theorem `AdjointLiftingTheorem`. No false statement was identified; the effect of the pass was to make the remaining frontier more precise.
>
> A separate reconciliation of the external boundary also found a substantial number of literature inputs that are used by the route but are not yet represented in the current external-theorem ledger, most of them foundational results in automorphic forms and representation theory. I am therefore treating the present manuscript as a reconstruction in progress rather than a finished conventional proof. The next step is to produce a complete verification map of the remaining internal and external obligations, referee that map, and then work through the resulting finite list systematically.
>
> I am leaving the earlier status material in place so that the chronology of the reconstruction and its corrections remains visible.
>
> **Status, 23 November 2026.** The reconstruction has now reached a 225-page working manuscript, [`manuscript/main.pdf`](manuscript/main.pdf). Reconciling the final dependency audit with the manuscript clarified an important distinction in the status reported here on 22 November. The audit closed the live Lean dependency graph at the level of dependency identification and mathematical packaging. Every live internal dependency had been located, assigned to a reconstructed component, or isolated behind an explicit boundary. The audit did **not** mean that every internal statement on that route had already been written out with a complete conventional proof.
>
> The current manuscript makes that boundary explicit. Its Section 19 lists the internal statements for which a conventional proof is still being reconstructed, together with the published inputs whose exact forms still need source verification. The manuscript therefore does **not yet** constitute a proof of the Riemann hypothesis independent of the Lean development.
>
> I am actively working to complete the original goal of this repository, a human-readable mathematical proof that can be checked from the paper and its cited literature without any appeal to Lean. At the same time I am working to compress the exposition. The increase from 66 pages to 225 pages came from opening the internal packages that the earlier manuscript had summarized and writing out the mathematics they contain.
>
> This is a very large argument, and the reconstruction is developing quickly. Please treat the manuscript as a working document while this process continues. Corrections and specialist scrutiny are extremely welcome.
>
> **Historical status, 22 November 2026.** The statement below gives the conclusion of the final dependency audit as it was understood at that stage. It is kept here unchanged.
>
> **Status, 22 November 2026.** The internal reconstruction phase is complete. A final dependency audit starting from the Lean theorem `riemannHypothesis` finds no unresolved internal mathematical residuals on the live proof route. The exact-edge live subgraph contains 766,788 declarations, including 622,409 theorems. Every live internal mathematical dependency has been reconstructed at the human-proof level, assigned to an already reconstructed package, or transferred to an explicit external theorem boundary. The remaining work is source-fidelity verification of those external inputs and reconciliation of the audit into the human-readable manuscript. Details are in [`STATUS.md`](docs/STATUS.md). The certification report and its tables are in [`audit/final_certification/`](audit/final_certification/), and every report it cites is in [`audit/`](audit/).
>
> This repository does not claim an independent proof of RH by the reconstruction author. The proof being reconstructed is Alpöge's formally verified proof. The manuscript posted here predates the final audit and has not yet been reconciled with it.

### Manuscript status recorded on 23 November 2026

Status as of 23 November 2026. [`STATUS.md`](docs/STATUS.md) gives the details.

The manuscript [`manuscript/main.pdf`](manuscript/main.pdf) proves the Riemann hypothesis from the published theorems it cites and from a finite list of internal statements that it states precisely and does not yet prove. Each such statement appears as a numbered hypothesis at its point of use, and Section 19 collects them with their dependencies. The open internal statements are the following.

- The residual engines of the nondegeneracy of Hecke operators that controls the loss (Section 12).
- The normalization and odd-transfer statements that make the theta lifts a chain datum (Section 11).
- The automorphic inputs for Bessel Poincaré series, namely the kernel expansion, the multiplicity formula, the main-row and loop-row estimates, and the seesaw relation in the theta tower behind the Bessel identity (Section 14).
- The covolume bound with a constant uniform in the level of deep covers, and a few norm and multiplicity statements in the height computation (Section 15).
- The bound for Tate–Shafarevich groups on windows of scales and the congruence bound at the twisted places (Section 17).
- The check that Sections 11 to 17 give the conditions on the chain used in the proof of Theorem A (Section 18).

One finding concerns the strength of these statements. The bound for Tate–Shafarevich groups on windows implies a bound in the direction of Vandiver's conjecture that is stronger than the published bounds of Soulé (1999) and of de la Torre Durán (2026). The Lean development derives it from an automorphy statement for residually reducible Galois representations that lies outside the hypotheses of the published automorphy lifting theorems for residually reducible representations. The manuscript states this step as a hypothesis and does not claim it.

No statement on the route has failed. The Lean development proves each of the statements above, and the Lean and Mathlib communities certified that development on 21 November 2026. The remaining work is to write their proofs as conventional mathematics, to finish the comparison of the cited published theorems with their sources, and to compress the exposition.

## Record of 22 November 2026

The two passages below are the purpose paragraph and the status section of this file as they stood on 22 November 2026. They are kept here unchanged.

The purpose of this repository is to provide a human-readable proof of the Riemann hypothesis. Given how quickly this has all developed, I cannot guarantee that everything in this repository is correct. I am actively working through it and hope that the fact that the manuscript here is currently fewer than 70 pages provides some relief as we collectively process these astonishing results. All priority of the results belongs to Levent and Claude. The architecture of the argument and all of its major mechanisms have been reconstructed, and a final global audit of Alpöge's formal proof has found no unresolved internal residual on the live route. The comparison of the named published theorems with the literature is under way but not finished. The manuscript posted here predates the final audit (see [Current status](#current-status)). I am actively working to clean up the manuscript so that it reads more clearly. My ultimate hope is that this makes the process of human verification easier for the community.

### Current status (22 November 2026)

Status as of 22 November 2026. [`STATUS.md`](docs/STATUS.md) gives the details.

The internal reconstruction phase is complete. The final global audit started from the Lean declaration that proves `riemannHypothesis`, rebuilt the live dependency graph with no depth cap, and gave every live declaration an owner and a status. Its internal residual set is empty. What remains is the source-fidelity check of the external theorem boundary, the reconciliation of the audit into the manuscript, and an independent line-by-line check of the resulting human proof.
