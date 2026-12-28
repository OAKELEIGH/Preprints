"""Check the circle weights and Steenrod coefficients in On the Jones Conjecture."""

from collections import Counter
from itertools import product
from math import comb


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def weights(twice_cocharacter):
    """Real half-spin representation complexified, weights (signs)/2."""
    counts = Counter()
    for signs in product((-1, 1), repeat=8):
        if signs.count(-1) % 2:
            continue
        weight, remainder = divmod(dot(signs, twice_cocharacter), 4)
        assert remainder == 0
        counts[weight] += 1
    assert sum(counts.values()) == 128
    assert all(counts[j] == counts[-j] for j in counts)
    return counts


def odd_planes(counts):
    return sum(n for j, n in counts.items() if j > 0 and j % 2)


def choose(n, j):
    return comb(n, j) % 2 if 0 <= j <= n else 0


def verify():
    r2 = (2, -2, 0, 0, 0, 0, 0, 0)
    s2 = (1,) * 8
    a2 = tuple(r + s for r, s in zip(r2, s2, strict=True))
    assert dot(r2, s2) == 0 and dot(r2, r2) == dot(s2, s2) == 8
    counts = [weights(t) for t in (r2, s2, a2)]
    assert [odd_planes(c) for c in counts] == [32, 28, 36]
    for name, c in zip("rsa", counts, strict=True):
        print(name, dict(sorted(c.items())), "odd real 2-planes", odd_planes(c))
    m = odd_planes(counts[-1])
    w = [choose(m, k) for k in range(6)]
    inv = [choose(m + k - 1, k) for k in range(6)]
    adj = [(inv[k-1] if k >= 1 else 0) ^
           (inv[k-2] if k >= 2 else 0) for k in range(6)]
    assert w == inv == [1, 0, 0, 0, 1, 0]
    assert adj == [0, 1, 1, 0, 0, 1]
    print("w, 1/w, (y+y^2)/w mod y^6:", w, inv, adj)
    assert divmod(696729600, 2**7 * 40320) == (135, 0)
    print("All finite checks passed.")


if __name__ == "__main__":
    verify()
