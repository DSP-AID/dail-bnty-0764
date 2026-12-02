#!/usr/bin/env python3
"""Self-checks for the audit pipeline. Run: python3 tests/test_audit.py
Repo-dependent checks are skipped when the repositories are not present."""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SRC, "scripts"))
import route_closure  # noqa: E402

REPO = os.environ.get("GRH_LEAN_REPO", "../../../repos/grh-lean")


def check(name, cond):
    print(f"{'ok' if cond else 'FAIL'}: {name}")
    return cond


def main():
    ok = True
    for f in ["data/sec19_frontier_4e73536.tex", "data/sec18_frontier_head.tex",
              "data/sec17_4_3_effectiveK.tex", "data/readme_open_groups.md",
              "REPORT.md"]:
        ok &= check(f"shipped file {f}", os.path.isfile(os.path.join(SRC, f)))
    text = open(os.path.join(SRC, "data/sec19_frontier_4e73536.tex")).read()
    for tag in ["(N1)", "(N2)", "(C1)", "(C2)", "(C3)", "(K1)", "(I1)", "(I17)",
                "Ferrero", "Poitou"]:
        ok &= check(f"sec19 sample contains {tag}", tag in text)
    readme = open(os.path.join(SRC, "data/readme_open_groups.md")).read()
    ok &= check("README sample names the Vandiver/Soulé de la Torre finding",
                "Vandiver" in readme and "de la Torre" in readme)

    src = os.path.join(REPO, "grh", "src")
    if not os.path.isdir(src):
        print("SKIP: grh-lean repo not found - repo-dependent checks skipped")
        return 0 if ok else 1

    mods = route_closure.module_files(src)
    ok &= check("module count >= 800", len(mods) >= 800)
    route = route_closure.closure(mods, ["Main"])
    ok &= check("closure of Main == all modules (no orphaned proofs)",
                route == set(mods))
    for name in ["Lib/Cyclotomic/OddSha.lean", "New/Reduction/MainInequality.lean",
                 "Lib/GaloisRep/BaseChange/PrimeDegreeTransfer.lean"]:
        ok &= check(f"counterpart file exists: {name}", os.path.isfile(os.path.join(src, name)))

    def grep(pattern):
        r = subprocess.run(["grep", "-rEl", "--include=*.lean", pattern, "grh/src"],
                           cwd=REPO, capture_output=True, text=True)
        return r.stdout.strip()

    ok &= check("flatLaw absent from grh-lean", grep(r"\bflatLaw\b") == "")
    ok &= check("contrLaw absent from grh-lean", grep(r"\bcontrLaw\b") == "")
    ok &= check("seeSawWeilBiAction_commutes absent", grep("seeSawWeilBiAction_commutes") == "")
    ok &= check("no sorry in proof tree",
                subprocess.run(["grep", "-rEnw", "--include=*.lean", "sorry", "grh/src"],
                               cwd=REPO, capture_output=True, text=True).stdout.strip() == "")
    odd = open(os.path.join(src, "Lib/Cyclotomic/OddSha.lean")).read()
    ok &= check("OddSha header disclaims Ш^1 comparison", "no comparison with" in odd)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
