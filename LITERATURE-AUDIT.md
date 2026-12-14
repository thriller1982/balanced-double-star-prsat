# Literature comparison · 14 December 2026

Search covered arXiv, Semantic Scholar, OpenAlex, Crossref, and public author bibliographies (Morrison, Buchanan, Bushaw, Rombach). This is a comparison of theorem statements and boundaries, without claiming exhaustive priority across unpublished manuscripts.

## Scope of prior results

* **Lane–Morrison** ([arXiv:2409.15275v2](https://arxiv.org/html/2409.15275v2#S6.SS2), Section 6.2 Theorem 6.9(2) and Section 7 after Problem 7.2): established $(s/2)n - O_s(1) \le \operatorname{sat}^*(n, S_{s+1,s+1}) \le \frac{4s}{4s+1}\frac{s+1}{2}n + O_s(1)$ and explicitly asked for the tight leading constant for $s \ge 2$. Distinguished from their other paper on proper rainbow saturation (`doi:10.1016/j.disc.2026.115001`).
* **Buchanan** ([Ph.D. dissertation, 2025](https://calum-buchanan.github.io/papers/Buchanan_Dissertation_Published.pdf#page=148), Section 6.3, Corollary 6.12 and Theorem 6.13): proved the upper bound $\frac{p(p+q)}{2(p+q+1)}n + O(1)$ for double stars $S_{p,q}$ (matching $\frac{(s+1)^2}{2s+3}n + O_s(1)$ at $p = q = s+1$). His lower-bound strengthening (Corollary 6.12) requires $p < q$, leaving the balanced case $p = q = s+1$ open. Also distinguished from uncolored saturation of double stars ([Buchanan–Rombach, arXiv:2402.11387](https://arxiv.org/abs/2402.11387)).
* **Baker et al.** ([arXiv:2409.15258v2](https://arxiv.org/html/2409.15258v2#S3), Section 3; `doi:10.1016/j.disc.2026.115143`): covers trees of diameter at least $4$; double stars have diameter $3$.
* **Bo–Lian–Liu** ([arXiv:2609.03823](https://arxiv.org/abs/2609.03823)): studies weak rainbow saturation with sequential edge addition, distinct from unordered proper rainbow saturation.

Checked forward citations and author pages show no prior proof closing the tight $\frac{(s+1)^2}{2s+3}n + O_s(1)$ lower bound for balanced double stars $S_{s+1,s+1}$ across $s \ge 2$.
