#!/usr/bin/env python3
"""Statement-map probes: for every open item listed in the manuscript's
open-statements section (Section 19 as of commit 4e73536, "Hypotheses in
the final deduction" at HEAD), search the grh-lean proof tree for its
counterpart and classify what Lean actually proves.

The classification below encodes the line-by-line reading done in the audit
report (REPORT.md); the grep evidence is re-collected live so the verdicts
stay checkable on a clean machine.

Usage: python3 probe_map.py [--repo DIR] [--out FILE]
"""
import argparse
import json
import os
import re
import subprocess

ITEMS = [
    {
        "id": "N1",
        "manuscript": "(N1) base change: isobaric automorphic induction of the Hecke character to PGL2/E (L-identity, local components, uniqueness)",
        "probes": ["exists_isWeakBaseChange_of_matching", "IsStep", "weakBaseChange"],
        "counterpart": "grh/src/Lib/GaloisRep/BaseChange/{Arthur,PrimeDegreeTransfer,Solvent}.lean",
        "verdict": "partial",
        "note": "Lean proves only WEAK base change (matching L-factors at good places, prime-degree steps, mu_{5040} hypotheses); the manuscript's full isobaric lift with local components and uniqueness has no Lean counterpart.",
    },
    {
        "id": "N2",
        "manuscript": "(N2) classical points at auxiliary level (nonabelian level raising, patching over a two-variable ring, one-dimensional branch)",
        "probes": ["patch", "classical_point", "level_raising"],
        "counterpart": "none",
        "verdict": "none",
        "note": "zero hits for patching / classical points / level raising in grh/src.",
    },
    {
        "id": "C1",
        "manuscript": "(C1) volume and flags: Tamagawa number, flag counts, and the Siegel-mean identity",
        "probes": ["TamagawaNumber", "weilSiegel"],
        "counterpart": "grh/src/Lib/General/TamagawaNumber.lean; grh/src/Lib/SiegelWeil/WeilRep/{WeilSiegel,LocalWeilSiegel}.lean",
        "verdict": "partial",
        "note": "the ingredients are certified, but the assembled Siegel-mean identity of (C1) is not stated as such.",
    },
    {
        "id": "C2",
        "manuscript": "(C2) archimedean decay at the threshold 120 n q^{3/2} (matrix coefficients, strong subconvexity)",
        "probes": ["FlenstedJensen"],
        "counterpart": "grh/src/Lib/DiscreteSeries/FlenstedJensen/SquareIntegrability.lean",
        "verdict": "partial",
        "note": "Lean proves ds coefficient decay and L^2 matrix coefficients; the threshold statement 120 n q^{3/2} appears nowhere (the '120' constants in grh/src belong to unrelated sieve bounds).",
    },
    {
        "id": "C3",
        "manuscript": "(C3) near orbits: orbit classification feeding the sieve",
        "probes": ["near.?orbit", "OrbitClassification"],
        "counterpart": "grh/src/Lib/SiegelWeil/OneVector/{UnipotentMoments,FinitePlaceDensity}.lean; grh/src/New/Spanning/MainTerm/GlobalSieve.lean",
        "verdict": "partial",
        "note": "unipotent-moment and sieve ingredients exist; the (C3) orbit-classification statement itself has no Lean counterpart.",
    },
    {
        "id": "K1",
        "manuscript": "(K1) effective finiteness at bad primes: uniform bound log|H^2(G_{L,S},Z_p(e+1))| <= B_{C_K} (Sec 17.4.3, label tw:effectiveK)",
        "probes": ["H\\^2|Htwo", "Selmer", "exists_length_shaOdd_le"],
        "counterpart": "grh/src/Lib/Cyclotomic/OddSha.lean (New.exists_length_shaOdd_le)",
        "verdict": "partial",
        "note": "Lean bounds the length of a MODEL of odd cocycles, uniformly in (l,n,e), at finite levels only; the file header states 'no comparison with Ш^1 is proved' and that the large-l case 'follows from' (is not certified through) the Mazur-Wiles main conjecture. The Poitou-Tate/Soulé de la Torre route of Sec 17.4.3, H^2(G_{L,S},Z_p(e+1)), and the class-field counting through cyclotomic layers have zero counterparts in grh/src.",
    },
    {
        "id": "secfrontier_h2_h3",
        "manuscript": "H2 (two archimedean estimates) and H3 (amplified second moment), per Subsection 'Hypotheses in the final deduction'",
        "probes": ["subconvexity|subconvex"],
        "counterpart": "grh/src/Lib/DiscreteSeries/FlenstedJensen/*",
        "verdict": "partial",
        "note": "Flensted-Jensen input certified; the assembled H2/H3 statements as used by Theorem A are not Lean theorems.",
    },
    {
        "id": "engines",
        "manuscript": "the two engines: Hecke nondegeneracy (r2:engines) and odd transfer plus normalization",
        "probes": ["ShintaniLift", "nondeg"],
        "counterpart": "grh/src/Lib/Adelic/Hecke/*; grh/src/Lib/GLn/ShintaniLift.lean; grh/src/New/Spanning/*",
        "verdict": "partial",
        "note": "Hecke-algebra machinery and the Shintani lift are certified; the manuscript's engine statements (r2:engines, r2:prop:Z1) have no Lean counterpart.",
    },
    {
        "id": "L7_Z1",
        "manuscript": "(L7) period nonvanishing and prop Z1 (kernel expansion, main row, loop rows)",
        "probes": ["seeSawWeilBiAction_commutes", "flatLaw", "contrLaw", "kernelExpansion|kernel.expansion"],
        "counterpart": "grh/src/Lib/Weil/Seesaw.lean (theta lifts for families of characters)",
        "verdict": "none_for_cited_names",
        "note": "the exact names the manuscript cites as its machine-checked counterparts - flatLaw, contrLaw, seeSawWeilBiAction_commutes - do not exist anywhere in grh-lean; they belong to the original ~1.07M-declaration development, which is not in this repository.",
    },
    {
        "id": "I1_I17",
        "manuscript": "(I1)-(I17) covolume comparison and w3:W3:unif (uniformity of the Siegel-set count)",
        "probes": ["TwistedLattice.CovolumeLe", "CovolumeLe"],
        "counterpart": "grh/src/New/Reduction/MainInequality.lean; grh/src/Lib/Cyclotomic/OddSha.lean",
        "verdict": "partial",
        "note": "Lean certifies a two-sided covolume/index inequality (Theorems A and B of MainInequality) and the shaOdd length bound; the manuscript's (I1)-(I17) chain and w3:W3:unif as stated are not Lean theorems.",
    },
    {
        "id": "rankfour",
        "manuscript": "rank-four automorphy and rigidity (tw:rankfour): GSp4 automorphy lifting, Wach-module lifting estimate, lk:prop:ident, gd, d0",
        "probes": ["GSp4|Gsp4", "automorph", "Wach", "potently.?automorphic"],
        "counterpart": "grh/src/Lib/PadicHodge/Kisin/Modules.lean (Kisin modules citing N. Wach) - no automorphy-lifting theorem",
        "verdict": "none",
        "note": "zero hits for GSp4, automorphy/potently-automorphic, patching in grh/src; the Wach lifting estimate is replaced by Kisin-module machinery unrelated to the manuscript's estimate.",
    },
    {
        "id": "published_inputs",
        "manuscript": "published inputs: Gallagher Thm 7, C8/(C7), Thorner-Zaman + Stark (C9), Berger Thm 0.6/5.19, Rallis inner product vs Petersson, mass/formal-degree formulas, Ferrero-Washington",
        "probes": ["Gallagher", "Thorner", "Ferrero", "Berger", "RallisInner", "Petersson", "massFormula|formal.?degree"],
        "counterpart": "grh/src/Lib/SiegelWeil/RallisInner/* (doubling + inner product); grh/src/Lib/GLn/LocalLanglands/Petersson.lean; grh/src/Lib/DiscreteSeries/Character/FormalDegree.lean",
        "verdict": "mixed",
        "note": "Rallis inner product / doubling, Petersson norms and formal degrees ARE certified in grh/src; Gallagher Thm 7, Thorner-Zaman, Stark and Ferrero-Washington (mu=0) have zero hits, and Berger appears only as a citation in p-adic Hodge headers - the manuscript's Berger Thm 0.6/5.19 has no Lean counterpart. REFERENCES.md itself states only 66 of 228 checked citations had their places confirmed.",
    },
]


def grep(repo, pattern):
    r = subprocess.run(
        ["grep", "-rEil", "--include=*.lean", pattern, "grh/src"],
        cwd=repo, capture_output=True, text=True,
    )
    return sorted(r.stdout.split()) if r.stdout.strip() else []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="../../../repos/grh-lean")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    out = []
    for item in ITEMS:
        hits = {p: grep(args.repo, p) for p in item["probes"]}
        item = dict(item)
        item["grep_evidence"] = {
            k: {"files": v[:5], "count": len(v)} for k, v in hits.items()
        }
        out.append(item)
    text = json.dumps(out, indent=2)
    print(text)
    if args.out:
        with open(args.out, "w") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
