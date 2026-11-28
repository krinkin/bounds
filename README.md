# Data and verification for "A Simple Constructive Bound on Circuit Size Change Under Truth Table Perturbation"

**Paper:** [A Simple Constructive Bound on Circuit Size Change Under Truth Table Perturbation](https://arxiv.org/abs/2603.09379)

## What this contains

Optimal AIG circuit sizes for all 222 NPN equivalence classes of 4-variable Boolean functions, a mutation graph connecting classes by single-bit truth table changes, and a script that verifies the bound |opt(f) - opt(f')| ≤ n for all edges.

## Files

- `data/npn4_opt_aig.csv` — 222 NPN-4 classes: hex representation, decimal representation, optimal AIG size, status (all exact). 222 exact, 0 upper bounds.
- `data/mutation_graph.json` — adjacency list connecting NPN classes that differ by a single truth table bit.
- `data/npn4_witnesses.json` — explicit 10-AND circuits for the two classes whose optimal size was previously an upper bound, with the input-indexing convention and the DRAT provenance of the matching lower bound.
- `scripts/verify_all.py` — standalone verification script. Python 3 standard library only, no dependencies.
- `scripts/verify_witnesses.py` — checks the two witness circuits by direct simulation. Standard library only.

## How to verify

```
python3 scripts/verify_all.py
```

Expected output:
- 222 exact classes, 0 upper bounds
- 995 exact-exact mutation edges
- Max |diff_opt| = 4 = n
- Distribution: |0|=301, |1|=421, |2|=221, |3|=45, |4|=7
- 0 violations
- 7 edges achieving |diff| = n

To check the two witness circuits:

```
python3 scripts/verify_witnesses.py
```

Expected output:
- 2 witnesses, 2 verified by direct simulation
- 0x1669: 24/24 permutations (totally symmetric)
- 0x166b: 6/24 permutations
- catalogue complete at 222 of 222

## One-row edits beyond four inputs

Mohamad Al-Zawahreh, [*Seven extremal one-bit edits at every input width from four onward*](https://doi.org/10.5281/zenodo.24619347) (2026). Two-page proof and circuit files for the seven four-input examples.

Mohamad Al-Zawahreh, [*Nine Days on P vs NP with AI*](https://doi.org/10.5281/zenodo.24616116) (2026), Section 4. Exact maximum of $n$ additional AND gates for a one-row edit at every input width $n \ge 2$.

## License

MIT — see [LICENSE](LICENSE).
