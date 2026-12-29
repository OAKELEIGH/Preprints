# On the Jones Conjecture

**Zhong Haoyu** · Preprint · Version 2 · 29 December 2026 · 18 pages

[Read the paper](./On-the-Jones-Conjecture.pdf) · [LaTeX source](./On-the-Jones-Conjecture.tex) · [Reproduce the calculations](./checks/README.md) · [Version 1](https://github.com/infinity-topos/Preprint/tree/c140183c9ac71c8904c90c09584522269434bc91/On-the-Jones-Conjecture)

John Jones asked whether six homogeneous spaces of dimensions $4,8,16,32,64,128$ explain the occurrence of framed manifolds of Kervaire invariant one two dimensions lower. The title refers to the question in his [October 2010 lecture](https://people.math.rochester.edu/faculty/doug/otherpapers/jones3.pdf). His [June 2010 lecture](https://people.math.rochester.edu/faculty/doug/otherpapers/Jones-KerInv.pdf) describes Bökstedt’s use of a top attaching map and its dual.

Version 2 extends the EVIII study to the Rosenfeld planes EIII and EVI. For each plane $P$ of real dimension $2m$, remove the interior of a disc to obtain $X$, and let $f:S^{2m-1}\to X$ be the attaching map. Can a stable composite $\beta f$, with $\beta:X\to S^1$, have Kervaire invariant one?

## Three sharp bounds

**Theorem 1.2** computes the image of the top Chern character pairing on all three planes. For $m=16,32,64$ the image is $2^{-7m/8}\mathbb{Z}_{(2)}$. The exponents come from integrated Newton numbers of minimal 2-adic valuation. The threshold is the exponent required to lift the Kervaire image through the comparison of cofibres in diagram (3.1), using [Minami’s Hurewicz calculation](https://doi.org/10.4064/fm-155-3-251-269).

| Plane | Group | Stem | Minimal Newton valuation | Denominator exponent | Threshold | Lift in $J$-homology |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| EIII | $E_6$ | 30 | 1 | 14 | 11 | Yes |
| EVI | $E_7$ | 62 | 3 | 28 | 26 | Yes |
| EVIII | $E_8$ | 126 | 7 | 56 | 57 | No |

For EVIII this excludes every such composite through the full attaching map. For EIII and EVI the homology test admits lifts. The paper leaves the corresponding spherical factorizations undecided. A compression to a smaller complex can also change the extension problem for the second map.

## The Moore correction

**Theorem 1.3** uses the line of weight $\omega$ on EIII, a transfer with fibre $S^2$ on EVI, and an oriented Grassmann bundle on EVIII. Each gives a finite spectrum $P^\sharp$ over $P$ preserving the top square $\mathrm{Sq}^m$. Here the real exponent is measured on complexifications of real classes.

| Plane | Complex exponent before → after | Real exponent before → after | Does the corrected $J$-lift require the linear term? |
| --- | ---: | ---: | --- |
| EIII | 14 → 15 | 13 → 14 | No |
| EVI | 28 → 29 | 28 → 28 | No |
| EVIII | 56 → 57 | 56 → 56 | Yes |

**Corollary 8.2** shows that all representatives of the $J$-homology lifts for EIII and EVI come from the quotient that removes the first projective cell. In EVIII every representative needs this cell. The obstruction $\eta^2\Sigma p=2\bar\eta\ne0$ on the next cell rules out a spherical lift for the EVIII correction. The stable calculation does not identify a particular Adams differential.

## Reading the proof

| Section | Argument |
| --- | --- |
| 2 | The second James stage and the obstruction to self-duality of each full punctured plane |
| 3 | A single Hurewicz criterion for stems 30, 62 and 126 |
| 4 | The full character lattices, orbit congruences and exact Newton numbers. Table 2 covers EIII and EVI, Table 3 covers EVIII. |
| 5–6 | The geometric transfers, real and complex bounds, and obstruction on the first two projective cells |
| 7 | A common character pairing excluding division of the chosen transfer classes by a single suspended Moore spectrum |
| 8 | Necessary conditions for compression and a comparison of the three sets of lifts |

## Build and status

Run `tectonic On-the-Jones-Conjecture.tex` from this directory. The bibliography is included in the source. The six verification programs require Python 3.10 or later and use only its standard library.

This preprint addresses a particular version of Jones’s geometric question and makes no claim of a general construction or independent peer review. The arguments do not depend on the other preprints in this repository. OpenAI’s ChatGPT assisted with mathematical development, drafting, and the programs. The finite checks are separate from the topological proofs in the manuscript.
