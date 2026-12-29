# Reading the calculations section by section

Use the numbering of the English paper and the zero-based coordinates of its appendix. Each pair is (stem, filtration). In this guide [CW49](https://doi.org/10.5281/zenodo.14875532) is the default source of spectral sequence rows, [CW210](https://doi.org/10.5281/zenodo.14475507) the indicated second source. The [sphere appendix](https://arxiv.org/pdf/2412.10879v2#page=55) is cited as LWX. The basis and the staircase in a fixed bidegree are different lists. All arrows are interpreted on their own page.

## Section 3. Marked lifts and finite precision

The Mah functor retains paths to a chosen target. For Θ-stratification, §3.4 constructs the two flags on the graded image. Their block multiplicities label the components of the fixed locus in the flag variety. The attracting loci on the quotient stack use [Halpern-Leistner, Example 5.3.8](https://arxiv.org/pdf/1411.0627#page=126). The lifting argument in Lemma 16.2 computes the required information about the original filtered groups.

For a fixed extension or lift we use the term *restricted Toda bracket* in the sense of [Christensen and Frankland, Definition 3.7](https://arxiv.org/pdf/1510.09216v3#page=11). The shuffle formula is [Isaksen, Wang and Xu, Theorem 2.34(5)](https://arxiv.org/pdf/2001.04511v3#page=29). Section 18 implements this equality on representatives by keeping the same middle nullhomotopy. In §19.4 the chosen extension stays fixed while the other nullhomotopy varies.

The first possible projective stage uses [Miller, §§1 and 3](https://math.mit.edu/~hrm/papers/miller-jones-kahn-priddy.pdf). The normalization of the Tate diagonal uses [Nikolaus and Scholze, Theorem III.1.7](https://arxiv.org/pdf/1707.01799#page=70). The finite quotient multiplications use [van Nigtevecht, Theorem 3.24 and Notation 4.29](https://svann.science/files/publications/intro-fil-syn.pdf#page=65). Lemma 3.3 keeps the same homotopy on both faces. Lemma 3.4 bounds the loss of precision for linear lifts and removes the quadratic ambiguity on the stated kernel.

The input for the filtration quotients is [LWX, Theorem 3.8 and Propositions 3.11–3.12](https://arxiv.org/pdf/2412.10879v2). The image of realization is given by [Burklund, Hahn and Senger, Corollary 9.21](https://arxiv.org/pdf/1910.14116v3). The induction in Lemma 3.2 produces the complete torsion lifts used for corrections.

### Leibniz rules and proof records

On one page the product rule requires both factors on that page. The [generalized Leibniz rule, Theorem 6.1](https://arxiv.org/pdf/2412.10879v2#page=31) has two further crossing tests for transporting a differential along extensions. In (4) the input differential or the source extension must have no crossing. In (5) the target extension must have no crossing. [Example 6.8](https://arxiv.org/pdf/2412.10879v2#page=33) explains why the distinction matters. For filtered spectra see [Wu, Theorems 3.20 and 3.24](https://arxiv.org/pdf/2606.02779v2#page=54).

In the [proof archive conventions](https://arxiv.org/pdf/2412.10876v2#page=19), `N` denotes naturality, `XX` and `XY` record deductions about squares, products or images, and `Syn` denotes a generalized Leibniz deduction. The codes `SynCs` and `SynIn` concern the generalized Mahowald trick. The common choice in Lemma 3.3 follows the triangle comparison in [LWX, Lemma 6.11](https://arxiv.org/pdf/2412.10879v2#page=35).

Section 3.6 compares the first and last `Syn` records below. The two middle records are retained for comparison with revision 4. The flag in the last column describes only the input Adams differential. The two releases have matching rows, so their agreement checks consistency of the data.

| Section | CW49 | CW210 | Map in the log | Input crossing |
| --- | --- | --- | --- | --- |
| 6 | 3/2608607 | 12/11603446 | `Ceta__S0` | yes |
| 11 (rev. 4) | 3/2412337 | 12/11230808 | `RP3_4__RP1_2` | no |
| 19 (rev. 4) | 3/2411723 | 12/11230017 | `S0__S0_by_2` | no |
| Appendix B | 3/2411648 | 12/11229864 | `S0__CW_eta_nu_by_sigma` | no |

In §6 the projection has filtration jump zero, so there is no room for a crossing of its source extension by [Definition 5.9](https://arxiv.org/pdf/2412.10879v2#page=29). Appendix A derives the sphere result directly from the cone differential in CW49 3/2608597 and CW210 12/11537969. The proof keeps the same corrected lift through the projection and the connecting map. Appendix B uses the last row as an external input. The program checks the archived flags and maps without inferring condition (5) from a flag.

Lemma 3.5 transports a specified lift and its boundary. In §14 the Moore-valued map is defined over $R_4$, so naturality through $d_4$ suffices. In §15 the factor $h_6$ supports $d_2$. The second layer of the composite is computed before leaving $E_2$, and its ambiguity vanishes because $B_2$ at $D(61,9)$ is zero. The finite square in §20 uses Lemma 3.4 on the kernel of restriction.

## Sections 4–6. The order problem

- The combination $Q_1(y)-Q_3(x)$ occurs in [Burklund and Xu, proof of Theorem 7.15](https://arxiv.org/pdf/2302.11869v3#page=52) in lower-index notation. Lemmas 4.1 and 4.2 give a criterion for realizing the homology pair and apply it to this combination. `flags.py` computes both columns of the matrix from the Nishida relations and solves the two equations over the field of two elements. The pullback and the identification of both images of the connecting class in Proposition 4.3 are geometric arguments.
- In section 4 the sphere vanishes in stems 124, 125, 126 and 127 through filtrations 4, 3, 1 and 0, respectively. The group at (126,2) has dimension one. The Moore groups in stem 63 have dimensions 0, 1 and 0 in filtrations 0 through 2. In stems 126 and 127 they vanish through filtrations 1 and 0. The order of the class in stem 62 uses [LWX, Remark 7.5 and Lemma 7.10](https://arxiv.org/pdf/2412.10879v2#page=43). The extended square uses [Kuhn and McCarty, Proposition 1.3 and Section 2.3](https://arxiv.org/pdf/1109.3694v3). The common choice of homotopy is made in section 4.
- In section 5 the extra $d_4$ from $s_{3741}$ comes from [LWX, pp. 55 and 61](https://arxiv.org/pdf/2412.10879v2#page=55). CW49 leaves the target open. The companion $d_4$ from $s_{3742}$ hits $s_{4028}$. Either coefficient of $s_{4028}$ in the first target gives the same span. The two windows at filtrations 19–30 have totals (dimension, incoming rank, outgoing rank, remainder) equal to (31,10,20,1) and (34,26,8,0). The high-filtration cutoff uses [Chang, Definition 6, Theorem 4 and Corollary 3](https://arxiv.org/pdf/2009.02834v2) and nonvanishing uses [Wang and Xu, proof of Proposition 1.12](https://arxiv.org/pdf/1601.02184v4).
- In section 6 the cone of $\nu$ uses CW49 part 3 id 2667663, part 1 id 49418, and the three rows of (127,22). The finite lift is proved in Lemma 6.1. In the sphere, $d_2s_{3391}=s_{3479}$, and $h_2$ sends the candidates $s_{3155},s_{3156},s_{3158}$ to $0,s_{3478},s_{3479}$. The two Moore images in (124,15) are independent modulo $B_2=0$.
- The sixth differential on $s_{2882}+s_{2884}$ is in [LWX, Table 11](https://arxiv.org/pdf/2412.10879v2#page=63). CW210 id 11603446 adds the cycle $s_{2883}$ to this source. At (126,16) the target indeterminacy is $B_5=B_4=\langle s_{3324},s_{3325}\rangle$. In stem 126 starting at filtration 13, the common length-ten test uses in order $s_{3067}$, the pair $s_{3145},s_{3147}$, zero, $s_{3323}$, $s_{3402}$ and $s_{3482}+s_{3484}$. The last two $\eta$ products are outside the specified earlier boundary spaces. The correction in the Moore spectrum uses $d_3$ on $m_{2973}$ and $m_{2974}+m_{2975}$.

## Sections 7–11. The filtration-ten branch

- Section 7 uses CW210 part 20, record 19041529, for the sphere differential. The target survives the shorter boundaries. The independent derivation in Appendix B uses the low stems of [Isaksen, Wang and Xu, Table 1](https://arxiv.org/pdf/2001.04511v3). The comparison uses CW210 Ext maps on the two pushouts and CW49 differentials on $C\eta,C\nu,H$. In $J(134,9)$ four independent directions pass $d_3$ and two independent directions support $d_2$. This gives $B_3=B_2$ in (133,12), which is essential before projecting. The program `auxiliary.py` uses no CW210 differential table.
- In section 8 the open incoming possibilities at (125,14) are on pages 6, 8 and 12. The first is already within $B_7$. [LWX, Fact 7.6, Remark 7.7 and Theorem 1.4](https://arxiv.org/pdf/2412.10879v2#page=44) exclude the other two. The length-ten sphere window in stem 126 uses the result of section 7 only after its derivation.
- The Moore vectors $m_{2642},m_{2643}$ are needed through pages 4 and 6. In (126,12) the recorded $B_4$ is spanned by $m_{2978},m_{2979}$. In (126,14) we use $B_6=B_4=\langle m_{3183},m_{3184},m_{3185}\rangle$ and $p_*m_{3182}=s_{3069}$. For the sum of the corrections, `auxiliary.py` checks that $h_1^2$ kills $Z_3(126,8)$ and bounds $Z_9,Z_8,Z_7$ in stem 128 in grades 8, 9, 10 respectively. Only $s_{2879}$ can remain in grade 9 and $h_0s_{2879}$ lies outside $B_2$. No choice of $d_9s_{2879}$ is needed.
- In section 9 the stem 74 hits from $s_{872}$ and $s_{976}$ leave $d_0g^3$. At (96,13) the only boundary direction is $s_{1535}+s_{1536}$. The proof needs $s_{1344}\in Z_6$ and $s_{1418},s_{1419}\in Z_4$. At (136,21) the $B_8$ directions are $s_{4626},s_{4628}$. CW210 1/501473 gives $s_{4173}\in Z_5$. The products $m_2s_{4173}=m_{4649}$ and $m_2s_{4627}=m_{5195}$ exclude the remaining sixth differential, in agreement with CW210 1/527337. Only survival through $d_6$ is needed for $s_{4173}$. CW210 9/8320721 gives $s_{3992}\in Z_8$.
- Section 10 uses the $d_4$ from $s_{2877}$ and the $d_3$ from $s_{2959}$, whose raw target contains $s_{3143}=d_2s_{3061}$. Both $s_{3059}$ and $s_{3060}$ pass $d_6$. The complete lift of $s_{3072}+s_{3074}$ is from [LWX, Table 4](https://arxiv.org/pdf/2412.10879v2#page=58). Its $h_2,h_0$ products are $s_{3400},s_{3158}$. The length-eight lift of a combination is derived in section 10.
- Section 11 divides by $\tau^2$ before projection and applies the test of §6 at weight 139. In $C\eta$ the source in (129,8) hits the image of $s_{3060}$. In (128,12) five independent boundaries and four outgoing directions exhaust the group. The target of the open $d_5$ on $H_{4458}$ is unused.

## Section 12. The Moore pairing

The two restrictions of the classical pairing and the formula for $(\Sigma i)E$ appear in [Araki–Toda I, Lemma 4.5](https://ir.library.osaka-u.ac.jp/repo/ouka/all/8121/ojm02_01_04.pdf#page=32) and [II, Lemma 7.1](https://ir.library.osaka-u.ac.jp/repo/ouka/all/4430/ojm03_01_09.pdf#page=6). For the correspondence between a lift and its transpose see [Beaudry–Goerss–Henn, §3.1](https://arxiv.org/pdf/1712.08182v4#page=23). The passage to the synthetic pairing $\mathcal E$ uses [Pstrągowski, Remark 4.5](https://arxiv.org/pdf/1803.01804v3#page=39) on finite spectra. Lemma 12.2 evaluates the pairing on the smash square and the chosen Toda representatives. Proposition 12.3 uses the same ordered pairing for both paths around the comparison square.

For the comparison through $C\theta_4$ see [Machine proofs, Tables 7–8](https://arxiv.org/pdf/2412.10876v2#page=7). The composite through the two intermediate cell maps kills the bottom sphere. The application in §16 uses the parameter over $\eta$. An earlier instance of transporting a different $d_5$ along the Moore pairing is CW49 3/2435418–2435420. These precedents fix neither of the two fifth differentials calculated here.

The program `products.py` checks the dimensions of $E_N(31,s)$ for $s=0,1$, the symbol $m_2$ in $(2,1)$ and the vanishing of $E_S(33,1)$. The last group controls the effect of changing the homotopy in the comparison square after reduction modulo $\tau$. The argument identifying the pairing is geometric.

### Changing the pairing input

One could try to determine $\alpha$ in $d_5^Kz=A_1+\alpha A_2$ by varying the parameter in the comparison of Proposition 12.3. For a parameter of symbol $m\in E_N(k,s)$ the bottom restriction gives

$$
(F_m)_*A_2=j_{D*}\big((p_*m)x_{123,9}\big)\in E_D(k+122,s+9).
$$

The common tables reach internal degree 200 in $D$, giving $k+s\le 69$. The optional `pairing.py` tests all 408 Moore basis columns in this range. For both CW49 and CW210, 382 images vanish on $E_2$. Of the remaining 26, the assigned incoming images account for 9 by $d_2$, 7 more by $d_3$ and 3 more by $d_4$. The calculation uses only a lower bound on $B_4$. It makes no assumption about unassigned arrows.

| Bidegrees of the remaining parameters | Obstruction to a length-four lift |
| --- | --- |
| $(19,5),(27,9),(43,9)$ | Nonzero $d_2$ |
| $(38,8),(45,10),(50,11)$ | Nonzero $d_3$ modulo $B_2$ |
| $(2,1)$ | The lift over $\eta$ exists by §12 |

Each of these seven input groups is one-dimensional. In all other bidegrees the images of every basis vector lie in the recorded boundary subspace, so homogeneous linear combinations give no further possibilities. The input over $\eta$ sends $z$ to $D_{3385}$. Its fifth differential is precisely the one deduced in §16. Treating that value as known would require an independent argument.

This calculation concerns the family $F_m$ in the stated range. Section 14 instead changes the target to $N$ and tests a possible incoming $d_4$ before applying $j_K$. The test needs only four layers and does not require an extension over $K$.

## Sections 13–16. The two fifth differentials

- Lemma 13.2 uses the empty CW49 groups in stem 125 and filtrations 0 through 4. `flags.py` checks that the three denominators $B_{10},B_8,B_5$ agree at (124,10) and that only $D_{3385}$ survives $d_2$ above $m_{1076}$. The lengths 10, 8 and 5 refer to fixed top projections. No value of a $d_{10}$ or $d_8$ on the other cofibers is assumed. Sections 17 and 18 construct $W$ with both prescribed images, and §19 determines the first obstruction.
- Section 13.1 uses [Machine proofs, Notation 2.4 and Remark 2.6](https://arxiv.org/pdf/2412.10876v2#page=5) and [Burklund and Xu, Construction 7.7](https://arxiv.org/pdf/2302.11869v3#page=46). The Moore dimensions in stem 31 in filtrations 1–4 are 1, 0, 1, 0. Both (32,0) and (32,1) vanish. Lemma 13.1 proves the comparison through $d_4$. Section 14.1 lifts to length seven on the Moore spectrum.
- Section 14 uses [Isaksen, Wang and Xu, Lemma 5.65 and Table 8](https://arxiv.org/pdf/2001.04511v3) by realization. The classical target at (91,9) has $B_4=0$. The two independent Moore directions at (123,8) support $d_3,d_4$. In the three-cell complex the (123,9) target has $B_4=0$. Multiplying by $g$ gives zero, $[0,1]$ and $[1]$ on $z,A_1,A_2$, respectively, in their target degrees.
- The $d_2$ on $K_{6364}$ is CW49 1/66719, open in CW210. Only $K_{6200}=j_{K*}m_{4395}$ can add a boundary direction after $d_3$. For Lemma 14.2 the groups $E_S(6,s)$ and $E_N(7,s)$ vanish for $3\le s\le6$. The resulting map has bottom symbol $u=m_9$ over $h_2^2$. Both $m_{13}$ and $m_{14}$ in $E_N(9,3)$ are annihilated by $s_{3963}$, so the source $m_{4395}=s_{3963}m_2$ maps to zero regardless of the choice of lift.
- On the four bottom images $m_{4727},\ldots,m_{4730}$ the only nonzero output is $m_{5705}=[3]$ on the first. In $N(150,15)$ the only incoming image through $d_3$ is $[1]$ from $(151,12)$ by CW49 3/2055867. The coordinate $[3]$ therefore detects the first input modulo $B_3$. The relation $h_5u=m_{124}\ne0$ obstructs extending this particular map over $K$.
- Section 15 uses CW49 id 202830 and the bottom $d_3$ on $[3]$ of the dual in (62,5). The value on $[0]$ is left open. At (61,9) the only cycle direction is $[0,1]$. In stem 62 the groups in filtrations 6 and 7 are $d_2$ targets. The four basis elements in filtration 8 all pass $d_2$ and multiply to zero by $h_5^2$. The extra boundary $[0,5,7]$ is obtained by the connecting-map argument.
- In §16, `flags.py` checks the four quotient dimensions $(2,0,1,2)$ and the corresponding complete image $(2,0,0,1)$. Lemma 16.2 constructs the missing lift of $nh_6[0]$ using $nh_1=0$. Surjectivity makes the last-layer test a sphere calculation. At (124,10), $B_4=B_5$ has rank three and is annihilated by $\varphi(v)=v_1+v_2+v_4$. The representatives $[2],[4]$ agree modulo $B_2$ and have value one. The program checks these facts separately from the optional rank calculation on $D$.
- The optional rank calculation pulls the bottom differentials from [LWX, Table 7](https://arxiv.org/pdf/2412.10879v2#page=60). The assigned directions have rank four. The extra boundary gives rank at least five. The two length-four cycles give the matching upper bound. On the quotient, the functional supported on the coordinates 2, 4, 5 and 7 detects $[7]$.

## Sections 17–19. Realizing the square

- Section 17 uses the vanishing of $\theta_4^2$ in [Isaksen, Wang and Xu, Lemma 7.137](https://arxiv.org/pdf/2001.04511v3#page=96), the vanishing of the 61-stem in [Wang and Xu, Theorem 1.9](https://arxiv.org/pdf/1601.02184v4) and the 62-stem in [LWX, Lemma 7.10](https://arxiv.org/pdf/2412.10879v2#page=45). The two conditions on the same Moore representative are proved in Proposition 17.2.
- The alternatives for the bracket in section 18 are in [Isaksen, Wang and Xu, Lemma 6.10 and Remark 6.11](https://arxiv.org/pdf/2001.04511v3#page=66). The two low detections use [Isaksen, proof of Lemma 4.2.90](https://arxiv.org/pdf/1407.8418v2#page=77). The checks include $h_2m_{226}=m_{269}$, the vanishing of the low incoming groups in stem 53, and $h_4x=0$. The branch is determined in Lemma 18.1.
- The exclusion of the incoming $d_3$ on $K_{2155}$ uses $h_1p'=c_0h_5^2$, $h_3p'=0$, $h_4h_5=0$ and the nonzero $h_0$ products in stems 70 and 92. The three-cell short data are $d_2H_0$, vanishing in (31,4), the $d_3$ of $K_{1798}$ and the $d_2$ cycles $K_{1676},K_{2155}$. Section 18 proves the further cycle conditions. The map $j_K$ kills $T(v_qU)$ and sends $m_{1613}$ to $K_{2276}$, local vector $[2]$ at (108,6). The other potential source $K_{2224}$ is a $d_2$ boundary. The product test and correction use the Moore products $h_5^2m_{195}=0$, $`i_*(h_1h_6g_2)=m_{1613}`$ and $`i_*(h_1h_4^2h_6)=m_{1059}`$.
- Section 19 uses the reverse pullback of §3.2 to compute the sphere obstruction for all lifts of the prescribed symbol. The vanishing of the four-layer image in Lemma 16.2 eliminates every change of lift. The class $\tau^4 s_{2666}$ is nonzero by the sphere functional in §16. The comparison of all representatives uses [LWX, Lemma 7.10](https://arxiv.org/pdf/2412.10879v2#page=45). The older rank calculation using CW49 ids 2603883, 2346601 and 2411723 is a separate consistency check.

## Section 20. The marked two-cell root

The initial Moore projection has symbol zero. The lift to the next layer has top projection $s_{2671}$, nonzero in Ext and zero modulo the sphere $B_4$. The projected Moore boundary space intersects this $B_4$ trivially, so the first symbol of the chosen lift survives. The data are checked in `flags.py`, including the incoming subspace $B_5(N;124,11)$, the nonzero $d_5s_{2388}$ and the one-dimensional source at $(124,6)$. The argument does not assign the open differential of $m_{2365}$.

For the finite inputs at lengths seven and eight, the program computes the image of complete representatives and the full finite group separately. The detection lengths $7,8$ refer to weight $128$. In the original projective tower the bottom shift gives weight $124$ and lengths $11,12$. These are obstructions relative to a chosen path.
