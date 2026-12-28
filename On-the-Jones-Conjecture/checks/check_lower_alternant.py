"""Independent Weyl alternants and arithmetic checks for EIII and EVI.

Use Python 3.10+ with assertions enabled. No local imports.
Roots are doubled. The character (x_1,...,x_r,c,...,c) is encoded as
(2*x_1,...,2*x_r,2*(8-r)*c). The last coordinate is twice the tail sum.
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def divide(a, b):
    q, rem = divmod(a, b)
    assert not rem
    return q


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def valuation(n):
    assert n
    return (n & -n).bit_length()-1


def roots(r):
    """The tail coordinate comes first in the chamber order."""
    d = [tuple(2*((k == i) + sign*(k == j)) for k in range(8))
         for i, j in combinations(range(r), 2) for sign in (-1, 1)]
    if r == 6:
        d.append((0,)*6 + (2, 2))
    tangent = [v + (1,)*(8-r) for v in product((-1, 1), repeat=r)
               if prod(v) == 1]
    return d, tangent


def rho(positive):
    return tuple(Fraction(sum(column), 4) for column in zip(*positive))


def signed_permutations(char):
    v = char[:-1]
    axis = {char[-1]} if len(v) == 5 else {char[-1], -char[-1]}
    signs = [s for s in product((-1, 1), repeat=len(v)) if prod(s) == 1]
    return {tuple(a*b for a, b in zip(p, s))+(t,)
            for p in set(permutations(v)) for s in signs for t in axis}


def coord(root, char):
    r = len(char)-1
    assert len(set(root[r:])) == 1
    return divide(dot(root[:r+1], char), 4)


def integral(orbit, positive, m, constants, denominator):
    total = 0
    for mu in orbit:
        c = [1] + [0]*m
        for root, a in zip(positive, constants, strict=True):
            b = coord(root, mu)
            for k in range(m, 0, -1):
                c[k] = a*c[k] + b*c[k-1]
            c[0] *= a
        total += c[m]
    return divide(total*factorial(m), denominator)


def mod2_weight(mu, positive):
    # All root pairings modulo two identify a weight modulo twice
    # the weight lattice. This is independent of the basis in the paper.
    return tuple(coord(root, mu) % 2 for root in positive)


def rows(r):
    nought = (0,)*(r+1)
    axis = (0,)*r+(4,)
    first = (2,)+(0,)*(r-1)+(2,)
    pair = (2, 2)+(0,)*(r-1)
    if r == 5:
        return [(nought, 1, 1, 0), (axis, 1, 1, 78), (first, 10, 10, 78),
                (pair, 20, 40, 525096), ((1,)*5+(3,), 16, 16, -262548),
                ((1,)*5+(7,), 16, 16, -57388188)]
    return [(nought, 1, 1, 0), (axis, 1, 2, 141430680), (first, 12, 24, 0),
            (pair, 30, 60, 424292040),
            ((2,)*3+(0,)*3+(2,), 20, 320, -6862999553844480),
            ((1,)*6+(2,), 32, 64, -565722720),
            ((1,)*5+(-1, 0), 16, 32, 0),
            ((1,)*5+(-1, 4), 16, 64, 1715749888461120)]


def index_test(r, positive, rho_k, rho_g):
    """The shifted orbit difference for the test of psi^3."""
    shift = {5: 3, 6: 5}[r]
    w = {5: Fraction(2, 3), 6: Fraction(1)}[r]
    signs = (1,) if r == 5 else (1, -1)
    regular = []
    for k, sign in product((1, 3), signs):
        weight = rho_k[:r] + tuple(t + (shift+k*sign)*w for t in rho_k[r:])
        if all(dot(root, weight) for root in positive):
            regular.append((k, sign, weight))
        else:
            assert dot(weight, weight) < dot(rho_g, rho_g)
    assert regular == [(3, 1, rho_g)]

def transfer_test(r, m, newton):
    before = Fraction(newton, factorial(m))
    exponent = valuation(before.denominator)
    assert exponent == 7*m//8
    after = before/2
    assert valuation(after.denominator) == exponent+1
    e = valuation(3**m-1)
    assert e == r+1
    target = m-e+1
    multiplier = 2**(exponent-target)
    assert multiplier == {5: 8, 6: 4}[r]
    assert valuation(newton) == {5: 1, 6: 3}[r]
    for k in range(1, m+1):
        coeff = sum((-1)**(k-i)*comb(k, i)*i**m for i in range(k+1))
        assert coeff % factorial(k) == 0 and coeff % 2 == (k == 1)
        assert valuation((after*coeff).denominator) <= exponent + (k == 1)
    value = 2**m*before*multiplier
    residue = value.numerator * pow(value.denominator, -1, 2**e) % 2**e
    assert residue == 2**(e-1)
    print("Base and corrected exponents:", exponent, exponent+1)
    print("Target exponent, scaling, test mod", 2**e, ":", target, multiplier, residue)


def compare_lifts():
    """Arithmetic of the three comparisons in Corollary 8.2."""
    cases = [(16, 78, 13, 16), (32, 141430680, 28, 8),
             (64, 82186551873986483997821479536000, 56, 1)]
    print("m | base KU | base real | corrected KU | corrected real | linear coefficient")
    for m, n, real_exp, scale in cases:
        x = Fraction(n, factorial(m))
        y = x/2
        e = valuation(3**m-1)
        d = m-e+1
        before = valuation(x.denominator)
        after = valuation(y.denominator)
        assert (before, after) == (7*m//8, 7*m//8+1)
        assert valuation(((2 if m == 16 else 1)*x).denominator) == real_exp
        assert valuation((2*y).denominator) == before
        assert scale == 2**(after-d)
        # Inspect all residues of the cyclic test for multiples of y.
        modulus = 2**e
        test = 2**m*y
        unit = test.numerator * pow(test.denominator, -1, modulus) % modulus
        hits = [k for k in range(modulus) if k*unit % modulus == modulus//2]
        assert min(hits) == scale
        assert {k % 2 for k in hits} == {int(m == 64)}
        assert any(k % 2 == 0 for k in hits) == (before >= d)
        print(m, before, real_exp, after, before, scale % 2, sep=" | ")


def check(r):
    d, tangent = roots(r)
    positive = d+tangent
    m = len(tangent)
    assert (len(positive), m) == {5: (36, 16), 6: (63, 32)}[r]
    rho_k, rho_g = rho(d), rho(positive)
    constants = [divide(dot(a, rho_k), 2) for a in positive]
    den = prod(divide(dot(a, rho_g), 2) for a in positive)
    assert den > 0
    index_test(r, positive, rho_k, rho_g)
    covered = set()
    print({5: "EIII", 6: "EVI"}[r], "residue size | orbit size | Newton number")
    for y, order, size, expected in rows(r):
        orbit = signed_permutations(y)
        residues = {mod2_weight(mu, positive) for mu in orbit}
        assert len(residues) == order and len(orbit) == size
        assert covered.isdisjoint(residues)
        covered.update(residues)
        num = integral(orbit, positive, m, constants, den)
        assert num == expected
        if r == 6 and any(y):
            multiplier = divide(size, 2*order)
            v = valuation(multiplier)
            assert v <= 3 and num % 2**(3+v) == 0
        if r == 5:
            c1 = divide(sum(mu[-1] for mu in orbit), 4)
            assert num % 4 == (2*c1) % 4
        print(order, size, num, sep=" | ")
    assert len(covered) == 2**(r+1)
    transfer_test(r, m, rows(r)[1][-1])
    if r == 6:
        vector = signed_permutations((4,)+(0,)*6)
        extra = integral(vector, positive, m, constants, den)
        assert extra == 13266805087339920 and valuation(extra) == 4
        print("EVI oriented two-plane transfer:", extra)


if __name__ == "__main__":
    check(5)
    check(6)
    compare_lifts()
    print("All lower-plane alternant checks passed.")
