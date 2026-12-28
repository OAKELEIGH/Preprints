"""Independent rational localization for EIII and EVI.

Run with Python >= 3.10 and assertions enabled.  No local imports.
The roots are doubled eight-vectors.  A character x of E6 or E7 is
encoded by (2*x[0], ..., 2*x[n-1], 2*sum(x[n:])), n = 5 or 6.
The last 8-n coordinates of x agree.  All scalar products below use
the *same* doubling for roots and characters, so the factors cancel.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, prod


# Each row is (encoded character, residue orbit size, orbit size, integral).
ROWS = {
    5: (
        ((0, 0, 0, 0, 0, 0), 1, 1, 0),
        ((0, 0, 0, 0, 0, 4), 1, 1, 78),
        ((2, 0, 0, 0, 0, 2), 10, 10, 78),
        ((2, 2, 0, 0, 0, 0), 20, 40, 525096),
        ((1, 1, 1, 1, 1, 3), 16, 16, -262548),
        ((1, 1, 1, 1, 1, 7), 16, 16, -57388188),
    ),
    6: (
        ((0, 0, 0, 0, 0, 0, 0), 1, 1, 0),
        ((0, 0, 0, 0, 0, 0, 4), 1, 2, 141430680),
        ((2, 0, 0, 0, 0, 0, 2), 12, 24, 0),
        ((2, 2, 0, 0, 0, 0, 0), 30, 60, 424292040),
        ((2, 2, 2, 0, 0, 0, 2), 20, 320, -6862999553844480),
        ((1, 1, 1, 1, 1, 1, 2), 32, 64, -565722720),
        ((1, 1, 1, 1, 1, -1, 0), 16, 32, 0),
        ((1, 1, 1, 1, 1, -1, 4), 16, 64, 1715749888461120),
    ),
}


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def reflect(x, r):
    """Apply reflection in the root r/2 to the full vector x."""
    q, rem = divmod(dot(x, r), 4)
    assert rem == 0
    return tuple(a-q*b for a, b in zip(x, r, strict=True))


def fixed_points(n):
    """Enumerate left cosets by the image of an axis or an unoriented line.

    In EIII, W(D5) fixes the vector with the last three entries equal
    and all others zero.  In EVI, W(D6) x W(A1) preserves the line of
    e7+e8.  The orbit sizes certify completeness by the Weyl indices.
    Only complementary-root reflections are needed for the traversal.
    """
    t = 8-n
    halves = [u+(v,)*t for u in product((-1, 1), repeat=n)
              for v in (-1, 1) if prod(u)*v**t == 1]
    coordinate = -1 if n == 5 else 0
    tangent = [r for r in halves if r[coordinate] > 0]
    assert len(tangent) == 2**(n-1)

    def key(x):
        return x if n == 5 else min(x, tuple(-a for a in x))

    axis = (0,)*n + (4,)*t
    todo = [(axis, ())]
    seen = {key(axis)}
    for x, word in todo:
        for r in tangent:
            y = reflect(x, r)
            if key(y) not in seen:
                seen.add(key(y))
                todo.append((y, word+(r,)))
    assert len(todo) == {5: 27, 6: 63}[n]
    return [word for x, word in todo], tangent


def evaluations(n, words, tangent, base):
    """Return the compressed inverse translates of z and signed Euler factors."""
    z = tuple(4*base**i for i in range(n)) + (4*base**n,)*(8-n)
    points = []
    for word in words:
        p = z
        for r in reversed(word):
            p = reflect(p, r)
        assert len(set(p[n:])) == 1
        # Tangent weights keep their chosen orientations under transport.
        den = prod(dot(r, p) for r in tangent)
        assert den != 0
        points.append((p[:n+1], den))
    return points


def integrate(orbit, points, degree):
    value = sum(Fraction(sum(dot(w, p)**degree for w in orbit), den)
                for p, den in points)
    assert value.denominator == 1
    return value.numerator


def residue(y):
    """Reduce in an integral basis of the character lattice."""
    assert all((a-y[0]) % 2 == 0 for a in y[:-1]) and sum(y) % 4 == 0
    coords = (y[0],) + tuple((a-y[0])//2 for a in y[1:-1]) + (sum(y)//4,)
    return tuple(x % 2 for x in coords)


def weight_orbit(y):
    """Generate W(D_n) by swaps and a double sign change, plus W(A1) in EVI."""
    n = len(y)-1
    seen = {y}
    todo = [y]
    for w in todo:
        moves = [(-w[0], -w[1])+w[2:]]
        moves.extend(w[:i]+(w[i+1], w[i])+w[i+2:] for i in range(n-1))
        if n == 6:
            moves.append(w[:-1]+(-w[-1],))
        for x in moves:
            if x not in seen:
                todo.append(x)
                seen.add(x)
    return todo


def v2(a):
    assert a != 0
    return (a & -a).bit_length()-1


def check(n):
    words, tangent = fixed_points(n)
    points = [evaluations(n, words, tangent, b) for b in (2, 3)]
    degree = len(tangent)
    residues = set()
    values = []
    print({5: "EIII", 6: "EVI"}[n], len(words), "fixed points")
    # Twice the cocharacters (1^8)/2 and (1^8)/2 + e1 - e2.
    odd_counts = []
    for c in ((1,)*8, (3, -1)+(1,)*6):
        products = [dot(c, r) for r in tangent]
        assert all(p % 4 == 0 for p in products)
        odd_counts.append(sum((p//4) % 2 for p in products))
    assert odd_counts == {5: [10, 6], 6: [16, 16]}[n]
    print("Odd-weight real planes on the two circles:", odd_counts)
    print("encoded weight | residue size | orbit size | integrated Newton number")
    for y, order, size, expected in ROWS[n]:
        orbit = weight_orbit(y)
        multiplicities = Counter(map(residue, orbit))
        assert len(orbit) == size and len(multiplicities) == order
        assert set(multiplicities.values()) == {size//order}
        assert residues.isdisjoint(multiplicities)
        residues.update(multiplicities)
        first, second = (integrate(orbit, pts, degree) for pts in points)
        assert first == second == expected
        values.append(first)
        print(y, order, size, first, sep=" | ")
    assert residues == set(product((0, 1), repeat=n+1))

    # The paper proves the uniform divisibility for arbitrary lifts.
    minimum = min(v2(a) for a in values if a)
    assert minimum == v2(values[1]) == {5: 1, 6: 3}[n]
    exponent = v2(factorial(degree))-minimum
    assert exponent == {5: 14, 6: 28}[n]
    e = v2(3**degree-1)
    scale = {5: 8, 6: 4}[n]
    test = Fraction(2**degree*scale*values[1], factorial(degree))
    assert test.denominator % 2
    residue_test = test.numerator*pow(test.denominator, -1, 2**e) % 2**e
    assert residue_test == 2**(e-1)
    print("Top denominator exponent:", exponent)
    print("Scaled test:", residue_test, "mod", 2**e, "with multiplier", scale)


if __name__ == "__main__":
    check(5)
    check(6)
    print("Both exact localization checks passed.")
