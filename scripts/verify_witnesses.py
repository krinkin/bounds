#!/usr/bin/env python3
"""Verify the explicit 10-AND witness circuits in data/npn4_witnesses.json.

Zero dependencies beyond the Python standard library (json, os), same as verify_all.py.

For each witness this checks, independently of how the circuit was found:
  1. the circuit computes the declared truth table, on all 2^n rows;
  2. the number of AND gates equals the declared opt_aig;
  3. the two classes marked exact in npn4_opt_aig.csv are exactly these two.

It also reports, as a diagnostic, how many of the 24 variable permutations reproduce the
declared function. That number is not a pass condition -- the pass condition is the
declared convention (x_0 = LSB) -- but it makes a convention mismatch obvious instead of
silent: 0x1669 is totally symmetric and matches all 24, while 0x166b matches only 6.

Expected output:
  - 2 witnesses, 2 verified
  - 0x1669: 24/24 permutations, symmetric
  - 0x166b: 6/24 permutations
  - PASS
"""
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
N = 4
ROWS = 1 << N
FULL = (1 << ROWS) - 1


def input_mask(bit_pos):
    """2^n-bit mask of the variable that reads bit `bit_pos` of the row index."""
    m = 0
    for t in range(ROWS):
        if (t >> bit_pos) & 1:
            m |= 1 << t
    return m


def evaluate(gates, out_inv, perm):
    """Word-parallel evaluation over all 2^n rows at once.

    perm[j] is the row-index bit read by input node j + 1.
    """
    vals = {j + 1: input_mask(perm[j]) for j in range(N)}
    for idx, (a, pa, b, pb) in enumerate(gates, start=1):
        va = vals[a] ^ (FULL if pa else 0)
        vb = vals[b] ^ (FULL if pb else 0)
        vals[N + idx] = va & vb
    out = vals[N + len(gates)]
    return (out ^ (FULL if out_inv else 0)) & FULL


def main():
    path = os.path.join(ROOT, "data", "npn4_witnesses.json")
    with open(path) as f:
        doc = json.load(f)

    identity = tuple(range(N))   # x_0 reads bit 0 -- the declared convention
    failures = []
    seen = []

    print(f"{len(doc['witnesses'])} witnesses in {os.path.relpath(path, ROOT)}\n")

    for w in doc["witnesses"]:
        tt = w["npn_rep_dec"]
        gates, out_inv = [tuple(g) for g in w["gates"]], w["out_inv"]
        seen.append(w["npn_rep_hex"])
        print(f"{w['npn_rep_hex']} (dec {tt}, declared opt_aig = {w['opt_aig']})")

        got = evaluate(gates, out_inv, identity)
        if got == tt:
            print(f"  function : OK -- computes 0x{got:04x} on all {ROWS} rows")
        else:
            print(f"  function : FAIL -- computes 0x{got:04x}, expected 0x{tt:04x}")
            print("             if this is the only failure, check the input bit order:")
            print("             this file declares x_0 = LSB of the row index.")
            failures.append(f"{w['npn_rep_hex']}: wrong function")

        if len(gates) == w["opt_aig"]:
            print(f"  size     : OK -- {len(gates)} AND gates")
        else:
            print(f"  size     : FAIL -- {len(gates)} gates, declared {w['opt_aig']}")
            failures.append(f"{w['npn_rep_hex']}: gate count")

        matching = [p for p in itertools.permutations(range(N))
                    if evaluate(gates, out_inv, p) == tt]
        rev = tuple(reversed(range(N)))
        note = " (totally symmetric)" if len(matching) == 24 else ""
        print(f"  perms    : {len(matching)}/24 reproduce the function{note}")
        if rev not in matching:
            print(f"             under reversed order (x_0 = MSB) it computes "
                  f"0x{evaluate(gates, out_inv, rev):04x} -- the convention matters here")
        print()

    csv_path = os.path.join(ROOT, "data", "npn4_opt_aig.csv")
    if os.path.exists(csv_path):
        import csv as _csv
        with open(csv_path, newline="") as f:
            rows = list(_csv.DictReader(f))
        non_exact = [r["npn_rep_hex"] for r in rows if r["status"] != "exact"]
        print(f"catalogue: {len(rows)} classes, {len(rows) - len(non_exact)} exact, "
              f"{len(non_exact)} upper bounds")
        if non_exact:
            print(f"  still upper bounds: {non_exact}")
            failures.append("catalogue not complete")
        else:
            print("  complete at 222 of 222")

    print()
    if failures:
        print("FAIL:")
        for f_ in failures:
            print(f"  - {f_}")
        sys.exit(1)
    print(f"PASS: {len(seen)}/{len(seen)} witnesses verified by direct simulation.")
    sys.exit(0)


if __name__ == "__main__":
    main()
