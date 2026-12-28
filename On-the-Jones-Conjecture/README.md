# On the Jones Conjecture

**Zhong Haoyu** · Preprint · Version 1 · 29 December 2026 · 14 pages

[Read the paper](./On-the-Jones-Conjecture.pdf) · [LaTeX source](./On-the-Jones-Conjecture.tex) · [Reproduce the calculations](./checks/README.md)

John Jones asked whether six homogeneous spaces of dimensions $4,8,16,32,64,128$ explain the occurrence of framed manifolds of Kervaire invariant one two dimensions lower. The title refers to this question in his [October 2010 lecture](https://people.math.rochester.edu/faculty/doug/otherpapers/jones3.pdf). His [June 2010 lecture](https://people.math.rochester.edu/faculty/doug/otherpapers/Jones-KerInv.pdf) describes Bökstedt’s proposed use of a top attaching map and its dual.

This preprint studies the last space $P=E_8/\mathrm{HSpin}(16)$, also known as EVIII. Write $X$ for the complement of the interior of a disc in $P$ and $f:S^{127}\to X$ for the boundary map. **Theorem 1.2** excludes every stable composite $\beta f$ detected by $h_6^2$, with $\beta:X\to S^1$. The argument applies to every such Kervaire representative, independently of its additive order.

## What changes under the transfer

A transfer from an oriented Grassmann bundle, followed by a Moore construction, gives a finite spectrum $P^\sharp$ over $P$. **Theorem 1.3** separates the tests below. The lift in the last two rows refers to the comparison of cofibres in diagram (3.1).

| Test | $P$ | $P^\sharp$ |
| --- | --- | --- |
| Top class detected by $\mathrm{Sq}^{64}$ | Yes | Yes |
| Largest power of two in a top Chern character denominator | $2^{56}$ | $2^{57}$ |
| Same bound on complexifications of real classes | $2^{56}$ | $2^{56}$ |
| Lift of the Kervaire image in $J$-homology | No | Yes |
| Spherical lift | No | No |

The second projective cell forces the obstruction $\eta^2\Sigma p=2\bar\eta\ne0$. Section 6 explains what this computes in stable homotopy. An identification with a specific Adams differential would require additional work.

## Guide to the proof

| Section | Argument |
| --- | --- |
| 2 | The half-spin bundle gives a comparison with the second James stage. An explicit circle detects a Steenrod square that obstructs self-duality. |
| 3 | [Minami’s Hurewicz calculation](https://doi.org/10.4064/fm-155-3-251-269) gives an obstruction with values in $\mathbb Z/256$. |
| 4 | Six residue orbits suffice for a uniform divisibility theorem. A Weyl alternant and an independent fixed point calculation give the same exact integers. |
| 5–6 | The transfer supplies the extra denominator. The obstruction to a sphere map occurs on $\mathbb C\mathrm P^2\wedge M$. |
| 7 | An integral character pairing rules out halving the specified transfer class by a single suspended Moore spectrum. |
| 8 | Corollary 8.1 gives a necessary condition on compressions to smaller complexes. |

The general geometric construction asked for by Jones remains undetermined by these results. The proofs do not use the other preprints in this repository.

## Build and status

Run `tectonic On-the-Jones-Conjecture.tex` from this directory to build the paper. The bibliography is included in the source. The finite calculations require Python 3.10 or later and use only its standard library.

This is a preprint with no claim of independent peer review. OpenAI’s ChatGPT assisted with mathematical development, drafting, and the accompanying programs. The programs verify finite calculations. The topological proofs and the use of published results are in the manuscript.
