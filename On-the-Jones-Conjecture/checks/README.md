# Exact calculations for On the Jones Conjecture

All commands below run from this directory with Python 3.10 or later. Keep assertions enabled. No package installation, downloaded tables or network access is required.

~~~sh
python -B check_alternant.py
python -B check_eviii_newton.py
python -B check_eviii_james.py
python -B check_eviii_grassmann_moore.py
~~~

## Two routes to Table 2

The first script generates the positive roots and the signed-permutation orbits directly. It evaluates the degree-64 coefficient of the Weyl discriminant by the descending recurrence in Section 4.2. It has no local imports.

The second script uses the 135 fixed points. It keeps track of orientation signs, enumerates the six residue orbits, and checks the numbers by exact rational localization at two evaluation points. It also performs a supplementary check over $(\mathbb Z/128)[t]/(t^8+t^4+t^3+t+1)$, verifying each denominator inverse by multiplication. The six residues printed by this supplementary test count each residue weight once. The actual orbit multiplicities in Table 2 must be applied before interpreting them as integrated Newton numbers.

Both scripts independently compute the following values. Coordinates in the programs are doubled where needed to represent half-integral weights.

| Actual orbit size | Residue orbit size | Integrated Newton number divided by $N$ |
| ---: | ---: | ---: |
| 1 | 1 | 0 |
| 16 | 1 | 1 |
| 112 | 56 | 0 |
| 1120 | 70 | 7 |
| 128 | 64 | 0 |
| 1024 | 64 | −8 |

Here $N=82186551873986483997821479536000$, with $N\equiv128\pmod{256}$. Lemmas 4.1 and 4.2 supply the proof for every orbit in the lattice.

## Further checks

The third script calculates the half-spin multiplicities in Lemma 2.2 and the coefficients for the Thom formula in Proposition 2.3. The multiplicities on the chosen circle are $7,36,42,36,7$ in increasing weight order.

The fourth script imports the rational localization routine from the second script. It checks the two Chern character valuations, all 64 coefficients in (5.6), and the 32 terms of the Weyl character test in Proposition 7.1. Exactly one term is regular and the index pairing is one.

The arguments concerning the Hurewicz map, fibrations, transfers and stable extensions are in the [paper](../On-the-Jones-Conjecture.pdf).
