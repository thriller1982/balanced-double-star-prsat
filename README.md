# Tight Asymptotic Proper Rainbow Saturation Numbers for Balanced Double Stars

**thriller1982** · [ORCID](https://orcid.org/0009-0005-9968-512X) · Preprint v1.0.0 · 14 December 2026

[Zenodo DOI 10.5281/zenodo.25175053](https://doi.org/10.5281/zenodo.25175053) · [English PDF](manuscript/balanced-double-star-prsat-en.pdf) · [中文论文](manuscript/balanced-double-star-prsat-zh.pdf) · [Release](https://github.com/thriller1982/balanced-double-star-prsat/releases/tag/v1.0.0)

Let $s \ge 2$ be an integer, and let $D(s) = S_{s+1,s+1}$ denote the balanced double star obtained from an edge by attaching $s$ private leaves to each endpoint. A proper edge-coloring of a graph is safe if it contains no rainbow copy of $D(s)$, and a graph $G$ is properly rainbow $D(s)$-saturated if $G$ admits a safe proper edge-coloring whereas $G + xy$ admits none for any non-edge $xy \notin E(G)$ (global recoloring permitted). We prove that for every fixed $s \ge 2$,
\[
\operatorname{sat}^*(n, D(s)) = \frac{(s+1)^2}{2s+3}\,n + O_s(1),
\]
closing the $1/(4s+6)$ linear-coefficient gap between the lower bound of Lane and Morrison and the upper bound of Buchanan. The proof combines high-high witness marking, witness minimization with deferred coloring, global recoloring for $s \ge 8$, exact rational budget certificates for $3 \le s \le 7$, and component accounting for $s = 2$.

## Reproduction

The two XeLaTeX sources are in `manuscript/`. Run XeLaTeX twice on each source. The Chinese edition uses `xeCJK` with SimSun and SimHei. Both editions contain identical mathematical statements and proofs. AI assistance is disclosed in the paper.

Run each Python verification script in `tools/` with assertions enabled:

```powershell
Get-ChildItem tools/*.py | ForEach-Object { python -I -B $_.FullName; if ($LASTEXITCODE) { throw $_.Name } }
```

See [REVIEW.md](REVIEW.md) for verification scope and limitations, and [LITERATURE-AUDIT.md](LITERATURE-AUDIT.md) for literature context.

Paper and documentation © 2026 thriller1982, [CC BY 4.0](LICENSE-DOCS.md). Code under [MIT](LICENSE).
