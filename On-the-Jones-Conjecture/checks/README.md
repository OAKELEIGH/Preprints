# The three Rosenfeld planes · Reproducing the calculations

[Paper overview](../README.md) · [Open PDF](../On-the-Jones-Conjecture.pdf)

Run the following commands from this directory with Python 3.10 or later. Keep assertions enabled. All calculations use exact arithmetic and the standard library. No downloaded tables or network access are needed.

~~~sh
python -B check_lower_alternant.py
python -B check_lower_localization.py
python -B check_alternant.py
python -B check_eviii_newton.py
python -B check_eviii_james.py
python -B check_eviii_grassmann_moore.py
~~~

## EIII and EVI · Table 2

The first pair of programs independently computes the six EIII and eight EVI orbit integrals in Section 4.3. They use the paper’s integer encoding of weights, with twice the sum of the equal tail coordinates in the last slot.

- [Weyl alternants](./check_lower_alternant.py) uses the descending polynomial recurrence of Lemma 4.2. It generates signed permutations directly, identifies residue classes by pairing with every root modulo two, and tests the character pairing of Proposition 7.1. It also checks the smaller exponent 27 from the EVI oriented two-plane transfer.
- [Rational localization](./check_lower_localization.py) generates the 27 and 63 fixed points by reflection, transports the signs of the tangent weights, and evaluates the fixed point formula at two regular points. It uses lattice coordinates (4.4) to reduce the weights. The EVI choice of positive first coordinate changes sixteen signs relative to the positive tail convention, leaving the orientation unchanged.

| Plane | Residue sizes in table order | Signed Newton numbers in table order |
| --- | --- | --- |
| EIII | 1, 1, 10, 20, 16, 16 | 0, 78, 78, 525096, −262548, −57388188 |
| EVI | 1, 1, 12, 30, 20, 32, 16, 16 | 0, 141430680, 0, 424292040, −6862999553844480, −565722720, 0, 1715749888461120 |

The residue sizes sum to 64 and 128. The EIII line and EVI adjoint orbit attain Newton valuations 1 and 3. Proposition 4.3 proves the uniform lower bounds. In EVI, equation (4.5) compares actual orbit multiplicities before cancellation.

## EVIII · Table 3

[Weyl alternants](./check_alternant.py) and [fixed point localization](./check_eviii_newton.py) compute the EVIII rows independently. The latter uses 135 fixed points and two rational evaluations. A supplementary calculation over $(\text{ℤ}/128)[t]/(t^8+t^4+t^3+t+1)$ verifies each denominator inverse by multiplication. The supplementary residues count each residue weight once. Multiply by the actual orbit multiplicities before interpreting them as integrated Newton numbers.

| Actual orbit size | Residue orbit size | Integrated Newton number divided by $n_{\mathrm{EVIII}}$ |
| ---: | ---: | ---: |
| 1 | 1 | 0 |
| 16 | 1 | 1 |
| 112 | 56 | 0 |
| 1120 | 70 | 7 |
| 128 | 64 | 0 |
| 1024 | 64 | −8 |

Here $n_{\mathrm{EVIII}}=82186551873986483997821479536000$, which is 128 modulo 256. Lemmas 4.1 and 4.5 justify the reduction for arbitrary orbits.

## Geometry and Hurewicz values

[The circle calculation](./check_eviii_james.py) gives the five half-spin multiplicities 7, 36, 42, 36, 7 in increasing weight order and checks the coefficients in the Thom formula. [The EVIII transfer calculation](./check_eviii_grassmann_moore.py) imports the rational localization routine from the same directory. It checks the two valuations, all 64 coefficients in (5.6), and the 32 Weyl terms in Section 7.

| Plane | Original exponent | Corrected exponent | Hurewicz target | Representative on the original plane | Representative after correction |
| --- | ---: | ---: | --- | --- | --- |
| EIII | 14 | 15 | 32 mod 64 | $8x$ | $16y_1$ |
| EVI | 28 | 29 | 64 mod 128 | $4x$ | $8y_1$ |
| EVIII | 56 | 57 | 128 mod 256 | None | $y_1$ |

These are checks of the finite inputs and arithmetic in the [paper](../On-the-Jones-Conjecture.pdf). The proofs concerning the Hurewicz map, Steenrod operations, transfers and spherical lifts are in the text.
