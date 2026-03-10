# A Lipschitz Bound on Boolean Circuit Size Under Truth Table Perturbation

Reproducibility package for the Lipschitz bound on the mutation graph of 4-input Boolean functions. Paper link: TODO

## Result

For any two Boolean functions $f, g: \{0,1\}^n \to \{0,1\}$ whose truth tables differ in exactly one bit:

$$|\text{opt}(f) - \text{opt}(g)| \leq n$$

where $\text{opt}(f)$ is the minimum number of AND gates in an And-Inverter Graph (AIG) computing $f$.

Verified computationally for all $n = 4$ NPN equivalence classes (222 classes, 987 exact-exact edges on the mutation graph). The bound is tight: 7 edges achieve $|\Delta| = 4 = n$.

## Data

- `data/npn4_opt_aig.csv` -- All 222 NPN-4 classes with exact or upper-bound AIG gate counts (220 exact, 2 upper bounds).
- `data/mutation_graph.json` -- Adjacency list of the mutation graph. Vertices are NPN representatives (decimal). An edge connects two classes if some member of one class differs from some member of the other by exactly one truth table bit.

## Verification

```
python3 scripts/verify_all.py
```

No dependencies beyond the Python 3 standard library.

Expected output:

```
Total NPN classes:   222
  Exact:             220
  Upper bound:       2

Exact-exact edges:   987
Max |diff_opt|:      4

Distribution of |diff_opt|:
  |diff|   count        %
       0     300    30.4%
       1     414    41.9%
       2     221    22.4%
       3      45     4.6%
       4       7     0.7%

Tight edges (|diff| = 4): 7
  0x0001 (opt=3) -- 0x0180 (opt=7)
  0x0003 (opt=2) -- 0x0181 (opt=6)
  0x0007 (opt=3) -- 0x0119 (opt=7)
  0x000f (opt=1) -- 0x01aa (opt=5)
  0x001f (opt=3) -- 0x01ea (opt=7)
  0x0356 (opt=5) -- 0x19e1 (opt=9)
  0x0357 (opt=3) -- 0x0776 (opt=7)

PASS: Lipschitz bound |diff_opt| <= 4 verified on all 987 edges
```

## License

MIT
