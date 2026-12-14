# Proof review and finite checks

Internal AI-assisted audit and independent verification, 14 December 2026. No external peer review or full-graph formal proof certificate (e.g., Lean) is claimed.

## Mathematical review highlights

* **Global recoloring vs. fixed-coloring saturation.** Saturation after adding a non-edge $xy$ allows changing the entire proper edge-coloring. Witness selection (Section 3) preserves high-high center obstructions while recoloring low-low edges, adjustable edges ($2 \le k_h \le s$), and weight-$0$ empty-slot edges around two distant isolated candidate vertices.
* **Upper bound and sparse-$H$ baseline (Section 2).** The explicit cyclic block construction works for all $n \ge 12(2s+3)$ with $t \ge 10$, max block size $< 6s+8$, and minimum cyclic step $> 6s+8$. Every edge in $G_{n,s}$ touches a degree-$s$ vertex, so $G_{n,s}$ contains no $D(s)$ subgraph at all.
* **Witness swapping and small parameters (Sections 4–5).** The witness-swap lemma (Lemma 4.1) extends to all $F_u \le 1, t_u \ge 2$ without needing three candidate colors. For $3 \le s \le 5$, the tighter incoming account-slot bound $I = \max(0, b - d - 2D)$ applies; for $2 \le k_h \le s$, the single-exception fixed-edge lemma (Lemma 5.1) applies strictly within $2 \le k_h \le s$.
* **$s = 2$ component accounting (Section 6).** Independent ($q=0$) components are eliminated by Vizing's theorem on a shared $4$-color palette. Non-independent components satisfy $n_1 \le n_3 + 2 - q$, forcing positive net deficits only when $q = 1$. The $(y, v, u, z)$ three-branch recoloring (Lemma 6.1(b)) preserves properness at $y, v, z$ and blocks both $uv$ and $yv$.

## Reproduction

From `public/` in PowerShell (Python 3.14 verified here):

```powershell
Get-ChildItem tools/*.py | ForEach-Object { python -I -B $_.FullName; if ($LASTEXITCODE) { throw $_.Name } }
```

Matching outputs are recorded in `evidence/`:

* `verify_small_s_budgets.py`: uses exact `fractions.Fraction` arithmetic to check all `63 / 240 / 905 / 3402 / 12825` Type-1 profiles for $s \in \{3,4,5,6,7\}$, verifies the exact resolution adjustments at $s=4$ and $s=6$, and verifies `2,382,350` base budget $(s,k,b)$ tuples across $8 \le s \le 100$.
* `verify_cyclic_upper_bound.py`: constructs `1,584` cyclic graphs across $2 \le s \le 25$ (`5,400,400` circulant undirected edges total), checking $s$-regularity on circular vertices, independence of hubs, block sizes, and edge counts, plus exhaustive non-edge saturation checks at $(s=2, n=84)$ (`3,378` non-edges) and $(s=3, n=108)$ (`5,586` non-edges).
* `verify_s2_component_algebra.py`: verifies `27,704` connected component degree profiles ($V \le 30$), excess-$2$ and excess-$3$ outer hub expenditure bounds, and all `186` valid color configurations in the three-branch $(y,v,u,z)$ recoloring of Lemma 6.1(b).

Finite arithmetic and small-graph checks support local lemmas and constructions; they do not replace the asymptotic proof in the manuscript.
