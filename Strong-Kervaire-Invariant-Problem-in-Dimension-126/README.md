# The Strong Kervaire Invariant Problem in Dimension 126

**Zhong Haoyu** · Preprint · Version 2, revised · 28 December 2026

[Read the paper](./Strong-Kervaire-Invariant-Problem-in-Dimension-126.pdf) · [LaTeX source](./Strong-Kervaire-Invariant-Problem-in-Dimension-126.tex) · [Reproduce the finite checks](./checks/README.md) · [Guide to the inputs](./checks/sources.md)

This paper studies Questions 1.6 and 1.7 of [Lin, Wang and Xu](https://arxiv.org/pdf/2412.10879v2#page=3). Theorem A constructs an order-two representative detected by $h_6^2$. Theorem B places the square of every representative detected by $h_5^2$ in Adams filtration ten. Theorem C places its Moore image in filtration eleven.

## Reading the argument

| Method | Choice controlled | Where to look |
| --- | --- | --- |
| Mah functor | Fix the nullhomotopy on the preceding projective stage and compare the resulting lift spaces. | §§3, 18–19 |
| Hensel lifting | A length-17 solution agrees through length 13 with a complete one. For the square, eight finite candidates give the same value at length seven. | §§3–6, 10–11, 13, 19 |
| Θ-stratification | Read the multiplicities of two flags on the graded image. Five lifts in four successive quotients eliminate all deeper corrections in the decisive grade. | §§3, 15, 18 |
| Toda brackets and the shuffle formula | Use a common nullhomotopy for the shuffle in stem 45. Fix the extension in the restricted Toda bracket for the square. | §§3, 16–18 |

Part I treats both possible filtration ranges and can be read independently of Part II. Appendix B recovers the sphere differential of §7 without using the CW210 differential table.

## Which Leibniz rule is used?

Section 3.6 separates ordinary products on one Adams page from the [generalized Leibniz rule of Lin, Wang and Xu](https://arxiv.org/pdf/2412.10879v2#page=31). For changes of page, Lemma 3.5 compares two equalities for one chosen lift. Lemma 3.6 computes the second layer of a two-cell composite and keeps the possible boundary error. Sections 13 and 14 explain why that error has different effects in the two applications.

Appendix A recovers the sphere differential in §6 from a differential on the cone of η. Section 9 checks a vanishing on the sixth page by multiplication in the Moore spectrum. The [input guide](./checks/sources.md#leibniz-rules-and-proof-records) lists the relevant original machine records and which conclusions are taken as inputs.

The projective statements concern relative lifts with the Tate marking. The argument leaves open whether the projection to the whole of $T_{63}$ is nonzero. The checks use the published Adams computations and cover finite linear algebra and products. The geometric comparisons are arguments in the paper.

## Build

From this directory run `tectonic Strong-Kervaire-Invariant-Problem-in-Dimension-126.tex` with the standard TeX bundle. The bibliography is included in the source.

The tag for this revision is `strong-kervaire-126-v2-rev2`. Earlier versions remain available as [v2, revision 1](https://github.com/infinity-topos/Preprint/tree/strong-kervaire-126-v2-rev1/Strong-Kervaire-Invariant-Problem-in-Dimension-126), [v2](https://github.com/infinity-topos/Preprint/tree/strong-kervaire-126-v2/Strong-Kervaire-Invariant-Problem-in-Dimension-126) and [v1](https://github.com/infinity-topos/Preprint/tree/8a7567410dd8414f4b00ecde2e8fcd1ee82f7629/Strong-Kervaire-Invariant-Problem-in-Dimension-126).
