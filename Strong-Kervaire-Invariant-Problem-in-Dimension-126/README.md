# The Strong Kervaire Invariant Problem in Dimension 126

**Zhong Haoyu** · Preprint · Version 2 · 28 December 2026

[Read the paper](./Strong-Kervaire-Invariant-Problem-in-Dimension-126.pdf) · [LaTeX source](./Strong-Kervaire-Invariant-Problem-in-Dimension-126.tex) · [Reproduce the finite checks](./checks/README.md) · [Guide to the inputs](./checks/sources.md)

This paper studies Questions 1.6 and 1.7 of [Lin, Wang and Xu](https://arxiv.org/pdf/2412.10879v2#page=3). Theorem A constructs an order-two representative detected by $h_6^2$. Theorem B places the square of every representative detected by $h_5^2$ in Adams filtration ten. Theorem C places its Moore image in filtration eleven.

## Reading the argument

| Method | Choice controlled | Where to look |
| --- | --- | --- |
| Space-valued Mahowald functor | Fix the nullhomotopy on the preceding projective stage and compare the resulting lift spaces. | §§3, 18–19 |
| Hensel lifting | A length-17 solution agrees through length 13 with a complete one. For the square, eight finite candidates give the same value at length seven. | §§3–6, 10–11, 13, 19 |
| Syn–Bruhat comparison | Lift five directions in four successive quotients to remove every deeper correction at once. | §§3, 15, 18 |
| Marked Toda brackets | Reuse a chosen nullhomotopy to resolve the bracket in stem 45 and identify the first square obstruction. | §§3, 16–18 |

Part I treats both possible filtration ranges and can be read independently of Part II. Appendix A identifies the external computations. Appendix B recovers the sphere differential of §7 without using the CW210 differential table.

The projective statements concern relative lifts with the Tate marking. The argument leaves open whether the projection to the whole of $T_{63}$ is nonzero. The checks use the published Adams computations and cover finite linear algebra and products. The geometric comparisons are arguments in the paper.

## Build

From this directory run `tectonic Strong-Kervaire-Invariant-Problem-in-Dimension-126.tex` with the standard TeX bundle. The bibliography is included in the source. The paper-specific Git tag is `strong-kervaire-126-v2`. The [previous version](https://github.com/infinity-topos/Preprint/tree/8a7567410dd8414f4b00ecde2e8fcd1ee82f7629/Strong-Kervaire-Invariant-Problem-in-Dimension-126) remains available in the repository history.
