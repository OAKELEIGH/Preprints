"""Transfer and Moore calculations for On the Jones Conjecture. Python 3.10+, stdlib.

The topology is argued in the paper. These tests check the Newton numbers,
the truncated K-theory basis, and the Weyl character test for psi^3.
"""
from fractions import Fraction
from math import comb, factorial, prod

from check_eviii_newton import half, rootsD, positive, rational, dot


def valuation2(n):
    assert n != 0
    return (abs(n) & -abs(n)).bit_length() - 1


def newton_and_denominators():
    sample = rational((0, 1, 2, 3, 4, 5, 6, 8))[1]
    assert sample == rational((1, 2, 4, 8, 16, 32, 64, 128))[1]
    assert sample == 82186551873986483997821479536000
    assert valuation2(sample) == 7
    old = Fraction(sample, factorial(64))
    new = old / 2
    assert valuation2(old.denominator) == 56
    assert valuation2(new.denominator) == 57
    tests = []
    for k in range(1, 65):
        c = sum((-1)**(k-j) * comb(k, j) * j**64 for j in range(k+1))
        assert c > 0 and c % factorial(k) == 0
        assert c % 2 == int(k == 1)
        value = c * new
        scaled = value * 2**64
        tests.append(scaled.numerator * pow(scaled.denominator, -1, 256) % 256)
    assert tests == [128] + [0] * 63
    print("Newton s64(2e1) =", sample)
    print("v2 on ch64 before and after =", -56, -57)
    print("Indices k with nonzero mod-256 test:", [i+1 for i,x in enumerate(tests) if x])


def weyl_character_test():
    d = [v for v in rootsD if positive(v)]
    e = d + [v for v in half if positive(v)]
    assert len(d) == 56 and len(e) == 120

    def rho(roots):
        sums = list(map(sum, zip(*roots)))
        assert all(s % 4 == 0 for s in sums)
        return tuple(s // 4 for s in sums)

    rd, re = rho(d), rho(e)
    assert rd == (7,6,5,4,3,2,1,0) and re == (23,6,5,4,3,2,1,0)
    den = prod(dot(v, re) for v in e)
    assert den
    values = {}
    regular = []
    for a in (2,6):
        total = Fraction(0)
        for i in range(8):
            for sign in (-1,1):
                point = tuple(t + 10*(j == 0) + sign*a*(j == i)
                              for j,t in enumerate(rd))
                n = prod(dot(v, point) for v in e)
                if n:
                    regular.append((a,i,sign,point))
                total += Fraction(n,den)
        values[a] = total
    assert regular == [(6,0,1,re)] and values[6] - values[2] == 1
    print("Weyl terms: 31 singular, one regular at rho_E8.")
    print("Index pairing with (psi^3-1)x =", values[6] - values[2])


if __name__ == "__main__":
    newton_and_denominators()
    weyl_character_test()
    print("All finite checks passed.")
