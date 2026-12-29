# The Strong Kervaire Invariant Problem in Dimension 126

**Zhong Haoyu** · Preprint · Version 2, revision 6 · 29 December 2026

[Read the PDF ↗](./Strong-Kervaire-Invariant-Problem-in-Dimension-126.pdf) · [LaTeX source](./Strong-Kervaire-Invariant-Problem-in-Dimension-126.tex) · [Reproduce the finite checks](./checks/README.md) · [Guide to the inputs](./checks/sources.md)

This paper studies Questions 1.6 and 1.7 of [Lin, Wang and Xu](https://arxiv.org/pdf/2412.10879v2#page=3). Theorem A constructs an order-two representative detected by $h_6^2$. Theorem B places the square of every representative detected by $h_5^2$ in Adams filtration ten. Theorem C places its Moore image in filtration eleven.

## Reading the argument

| Method | Choice controlled | Where to look |
| --- | --- | --- |
| Mah functor | Fix the nullhomotopy on the preceding projective stage and compare the resulting lift spaces. | §§3, 19–20 |
| Hensel lifting | A length-17 solution agrees through length 13 with a complete one. For the square, eight finite candidates give the same value at length seven. | §§3–6, 10–11, 14, 20 |
| Θ-stratification | Read the multiplicities of two flags on the graded image. Five lifts in four successive quotients eliminate all deeper corrections in the decisive grade. | §§3, 16, 19 |
| Toda brackets and the shuffle formula | Use a common nullhomotopy for the shuffle in stem 45. Fix the extension in the restricted Toda bracket for the square. | §§3, 17–19 |

Part I treats both possible filtration ranges and can be read independently of Part II. Appendix B recovers the sphere differential of §7 without using the CW210 differential table.

## How Moore duality enters both arguments

For the order problem, §4.2 starts with $y^2$ in the extended square after collapsing $x^2$. The operation $`\mathrm{Sq}_*^1`$ requires $Q^{64}y$ in the top class. Its $`\mathrm{Sq}_*^2`$ forces the addition of $Q^{65}x$. Lemma 4.1 uses Moore duality to realize the two homology classes as a single spherical class. Restoring $x^2$ gives the attaching map $\eta$ used in Proposition 4.3.

In §§6 and 11 the same two tests on a Moore class $W$ give a filtration bound for $\tau^2 W$. The tests use the top projection $pW$ and the extension $\bar\eta W$. Section 8 applies the extension once to the sum of the corrections. Section 11 divides in the complete Moore group before passing to the sphere.

Section 12 constructs the classical Moore pairing by taking the cofiber in each variable and folding the boundary. The same construction for a fixed attachment $T$ gives a family of comparisons from $K=C(T)$ to shifts of its dual. Pairing with the bottom inclusion gives $p$ on the Moore cells. Pairing with a lift of $\eta$ detects a component that $p$ kills. The last layer of a finite quotient tests this component without requiring exactness on an Adams page.

Section 13.2 compares tests at lengths 10, 8 and 5. In §14.2 a lift over $\nu^2$ gives a Moore-valued map. It kills the only possible source of a new boundary and singles out one target coordinate. This leaves a single Leibniz equation for the coefficient of $A_2$. The [parameter calculation](./checks/sources.md#changing-the-pairing-input) explains the choice of target.

On the candidate plane for $d_5^Kz$, the top projection, multiplication by $g$ and the comparison over $\eta$ read $(1,0)$, $(1,1)$ and $(0,1)$, respectively (§16). The first two force both coefficients. The third gives the dual differential. In §18 the same $K$ kills the unwanted product because $j_KT=0$. Section 19 reads the sphere value directly from the dual differential for every length-five lift with the prescribed symbol.

## Which Leibniz rule is used?

Section 3.6 separates ordinary products on one Adams page from the [generalized Leibniz rule of Lin, Wang and Xu](https://arxiv.org/pdf/2412.10879v2#page=31). For changes of page, Lemma 3.5 compares two equalities for one chosen lift. In §14 the $R_4$-linear contraction commutes with $d_4$ by naturality. Section 15 computes the composite at length two while $h_6$ is available on $E_2$.

Appendix A recovers the sphere differential in §6 from a differential on the cone of η. Section 9 checks a vanishing on the sixth page by multiplication in the Moore spectrum. The [input guide](./checks/sources.md#leibniz-rules-and-proof-records) lists the relevant original machine records and which conclusions are taken as inputs.

The projective statements concern relative lifts with the Tate marking. The argument leaves open whether the projection to the whole of $T_{63}$ is nonzero. The checks use the published Adams computations and cover finite linear algebra and products. The geometric comparisons are arguments in the paper.

## Build

From this directory run `tectonic Strong-Kervaire-Invariant-Problem-in-Dimension-126.tex` with the standard TeX bundle. The bibliography is included in the source.

The tag for this revision is `strong-kervaire-126-v2-rev6`. Earlier versions remain available as [v2, revision 5](https://github.com/infinity-topos/Preprint/tree/strong-kervaire-126-v2-rev5/Strong-Kervaire-Invariant-Problem-in-Dimension-126), [v2, revision 4](https://github.com/infinity-topos/Preprint/tree/strong-kervaire-126-v2-rev4/Strong-Kervaire-Invariant-Problem-in-Dimension-126), [v2, revision 3](https://github.com/infinity-topos/Preprint/tree/strong-kervaire-126-v2-rev3/Strong-Kervaire-Invariant-Problem-in-Dimension-126), [v2, revision 2](https://github.com/infinity-topos/Preprint/tree/strong-kervaire-126-v2-rev2/Strong-Kervaire-Invariant-Problem-in-Dimension-126), [v2, revision 1](https://github.com/infinity-topos/Preprint/tree/strong-kervaire-126-v2-rev1/Strong-Kervaire-Invariant-Problem-in-Dimension-126), [v2](https://github.com/infinity-topos/Preprint/tree/strong-kervaire-126-v2/Strong-Kervaire-Invariant-Problem-in-Dimension-126) and [v1](https://github.com/infinity-topos/Preprint/tree/8a7567410dd8414f4b00ecde2e8fcd1ee82f7629/Strong-Kervaire-Invariant-Problem-in-Dimension-126).
