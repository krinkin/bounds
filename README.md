# Data and verification for "A Simple Constructive Bound on Circuit Size Change Under Truth Table Perturbation"

**Paper:** arXiv (submitted, link to be added)

## What this contains

Optimal AIG circuit sizes for all 222 NPN equivalence classes of 4-variable Boolean functions, a mutation graph connecting classes by single-bit truth table changes, and a script that verifies the bound |opt(f) - opt(f')| ≤ n for all edges.

## Files

- `data/npn4_opt_aig.csv` — 222 NPN-4 classes: hex representation, decimal representation, optimal AIG size, status (exact or upper bound). 220 exact, 2 upper bounds.
- `data/mutation_graph.json` — adjacency list connecting NPN classes that differ by a single truth table bit.
- `scripts/verify_all.py` — standalone verification script. Python 3 standard library only, no dependencies.

## How to verify

```
python3 scripts/verify_all.py
```

Expected output:
- 220 exact classes, 2 upper bounds
- 987 exact-exact mutation edges
- Max |diff_opt| = 4 = n
- Distribution: |0|=300, |1|=414, |2|=221, |3|=45, |4|=7
- 0 violations
- 7 edges achieving |diff| = n

## License

MIT
