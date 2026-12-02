#!/usr/bin/env python3
"""Reproduce the import-graph dependency closure of `riemannHypothesis`.

Parses the `import` lines of every module in grh/src (the lean4 toolchain
build order is not needed - a topological pass over the import graph is),
starts from Main.lean, and reports which modules the proof of
`theorem riemannHypothesis` actually depends on. This is the ground-truth
route used by the audit: everything outside the closure cannot influence
the certified theorem.

Usage: python3 route_closure.py [--repo DIR] [--out FILE]
"""
import argparse
import json
import os
import re
import sys

IMPORT_RE = re.compile(r"^import\s+(.+)$", re.M)


def module_files(src_dir):
    mods = {}
    for root, _, files in os.walk(src_dir):
        for f in files:
            if f.endswith(".lean"):
                p = os.path.join(root, f)
                mod = os.path.relpath(p, src_dir)[: -len(".lean")].replace(os.sep, ".")
                mods[mod] = p
    return mods


def imports_of(path):
    with open(path, encoding="utf-8") as fh:
        head = fh.read()
    m = IMPORT_RE.search(head)
    if not m:
        return []
    out = []
    for line in head[head.index(m.group(0)) :].splitlines():
        mm = re.match(r"^import\s+(.+)$", line)
        if mm:
            out += [x.strip() for x in mm.group(1).replace(",", " ").split()]
        elif line and not line.startswith(" "):
            break
    return out


def closure(mods, roots):
    seen, stack = set(), list(roots)
    while stack:
        m = stack.pop()
        if m in seen or m not in mods:
            continue
        seen.add(m)
        stack += imports_of(mods[m])
    return seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="../../../repos/grh-lean")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    src = os.path.join(args.repo, "grh", "src")
    if not os.path.isdir(src):
        sys.exit(f"no grh/src under {args.repo}")
    mods = module_files(src)
    route = closure(mods, ["Main"])
    result = {
        "modules_in_src": len(mods),
        "modules_on_riemann_hypothesis_route": len(route),
        "off_route_modules": sorted(set(mods) - route),
        "route_head": "Main.lean proves theorem riemannHypothesis",
    }
    print(json.dumps(result, indent=2))
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(result, fh, indent=2)


if __name__ == "__main__":
    main()
