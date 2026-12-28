"""Exact Weyl alternant computation for the table in On the Jones Conjecture.

All roots and orbit vectors below are stored with coordinates doubled.
This script has no local imports and does not enumerate fixed points.
Python >= 3.10. Run with assertions enabled.
"""
from itertools import combinations, product
from math import factorial, prod


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def positive_roots():
    for i, j in combinations(range(8), 2):
        for sign in (1, -1):
            v = [0]*8
            v[i], v[j] = 2, 2*sign
            yield tuple(v)
    for signs in product((1, -1), repeat=7):
        if prod(signs) == 1:
            yield (1,) + signs


def orbit(start):
    """Adjacent exchanges and a pair of sign changes generate W(D8)."""
    weights = [start]
    seen = {start}
    for v in weights:
        changes = [(-v[0], -v[1]) + v[2:]]
        for i in range(7):
            changes.append(v[:i] + (v[i+1], v[i]) + v[i+2:])
        for w in changes:
            if w not in seen:
                weights.append(w)
                seen.add(w)
    return weights


def exact_div(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def coefficient(mu, roots, constants):
    c = [1] + [0]*64
    for j, (alpha, a) in enumerate(zip(roots, constants, strict=True)):
        b = exact_div(dot(alpha, mu), 4)
        if a == b == 0:
            return 0
        for k in range(min(j+1, 64), 0, -1):
            c[k] = a*c[k] + b*c[k-1]
        c[0] *= a
    return c[64]


def check():
    roots = list(positive_roots())
    assert len(set(roots)) == 120

    def half_sum(rs):
        return tuple(exact_div(sum(col), 4) for col in zip(*rs))

    rho_k, rho_g = half_sum(roots[:56]), half_sum(roots)
    assert rho_k == (7, 6, 5, 4, 3, 2, 1, 0)
    assert rho_g == (23,) + rho_k[1:]
    constants = [exact_div(dot(alpha, rho_k), 2) for alpha in roots]
    den = prod(exact_div(dot(alpha, rho_g), 2) for alpha in roots)
    assert den > 0
    unit = 82186551873986483997821479536000
    data = [
        ((0,)*8,            1,    0),
        ((4,) + (0,)*7,     16,   1),
        ((2, 2) + (0,)*6,   112,  0),
        ((2,)*4 + (0,)*4,   1120, 7),
        ((1,)*8,            128,  0),
        ((3, -1) + (1,)*6,  1024, -8),
    ]
    print("orbit size | integrated Newton number | ratio to N")
    for rep, size, ratio in data:
        weights = orbit(rep)
        assert len(weights) == size
        total = sum(coefficient(mu, roots, constants) for mu in weights)
        value = exact_div(factorial(64)*total, den)
        assert value == ratio*unit and value % 128 == 0
        print(size, value, exact_div(value, unit), sep=" | ")
    assert unit % 256 == 128
    print("All Weyl alternant checks passed.")


if __name__ == "__main__":
    check()
