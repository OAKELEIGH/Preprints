"""Finite flag, lifting and marked root calculations. Python >= 3.11.

Usage: python flags.py CSV49 DB210.zip CHARTS
Only the tabular and polynomial inputs are checked. In particular the
geometric lift of nU, the new differentials and the Tate comparison
must be established in the paper.
"""
from collections import defaultdict
from functools import cache
from itertools import product
from math import comb
from pathlib import Path
import argparse
import csv
import hashlib
import json
import sqlite3
import zipfile

if not __debug__:
    raise SystemExit("Enable Python assertions")

ap = argparse.ArgumentParser(description=__doc__)
for arg in ("csv49", "db210", "charts"):
    ap.add_argument(arg, type=Path)
ap.add_argument("--compare-rev4", action="store_true",
                help="Also compute the earlier complete sphere windows in stem 124.")
opt = ap.parse_args()
S, N, D = "S0", "C2", "DC2h5"
rows = defaultdict(list)
cells = defaultdict(list)
starts = {}
ss_hash = {
    S: "1bda3eb3509a1741ef9d87e6e90210c75b5b3be483c5c6f7d0e17c456f1fc062",
    N: "b288a6039f43bf8912286f116d52d49269091bfd336fd93cd1105b0ce5dc923a",
    D: "8e0e3b83158eb7d78efb79b78608711128282bcb76fe67b7dbae6eb5fbb9288f",
}


def bits(code):
    return sum(1 << int(j) for j in code.split(",")) if code else 0


def span(vectors):
    space = {0}
    for v in vectors:
        space |= {v ^ a for a in space}
    return space


def read_csv(name):
    with (opt.csv49 / (name + ".csv")).open(encoding="utf16", newline="") as f:
        yield from csv.DictReader(f)


for name in (S, N, D):
    assert hashlib.sha256((opt.csv49 / (name + "_AdamsE2_ss.csv")).read_bytes()).hexdigest() == ss_hash[name]
    P = opt.charts / (name + ".js")
    if name == S and not P.exists():
        P = opt.charts / "LWX.js"
    # Parse only the literal JSON value. Do not run chart code.
    chart, _ = json.JSONDecoder().raw_decode(P.read_text(encoding="utf8").split(" = ", 1)[1])
    for item in chart["bullets"]:
        key = name, round(item["x"]), round(item["y"])
        assert starts.setdefault(key, item["i0"]) == item["i0"]
    covered = set()
    for r in read_csv(name + "_AdamsE2_basis"):
        key = name, int(r["stem"]), int(r["s"])
        j = int(r["index"])
        i = starts[key] + j
        assert i not in covered and len(cells[key]) == j
        assert r["mon"] == ",".join(map(str, chart["basis"][i]))
        covered.add(i)
        cells[key].append(r["mon"])
    assert len(covered) == len(chart["basis"])
    for r in read_csv(name + "_AdamsE2_ss"):
        key = name, int(r["stem"]), int(r["s"])
        d = r["diff"]
        rows[key].append((bits(r["base"]), None if d == "[NULL]" else bits(d), int(r["level"])))


@cache
def basis(n, k, s):
    data = rows[n, k, s]
    size = len(cells[n, k, s])
    assert len(data) == size and span(a for a, _, _ in data) == set(range(1 << size)), (n, k, s)
    return data


def ids(n, k, s, *indices):
    """Express raw chart monomial numbers as a vector in a single bidegree."""
    offs = [i - starts[n, k, s] for i in indices]
    assert all(0 <= i < len(basis(n, k, s)) for i in offs)
    return sum(1 << i for i in offs)


@cache
def boundary(n, k, s, last):
    """Recover B_last from sources. Reject any unassigned possible incoming arrow."""
    images = []
    for r in range(2, min(last, s) + 1):
        for a, b, level in basis(n, k + 1, s - r):
            if b is None and level >= 10000 - r:
                raise AssertionError(("open incoming", n, k, s, r, a))
            if level == 10000 - r and b:
                images.append(b)
    return span(images)


def quotient(n, k, s, cutoff, through=None):
    """Dimensions and adapted representatives of Z_through/B_cutoff.

    through=None tests all recorded outgoing arrows, requiring any open
    source to be resolved. Test independence on each page modulo B_(r-1).
    """
    outgoing = defaultdict(list)
    keep, incoming = [], []
    for x, y, level in basis(n, k, s):
        if level <= cutoff:
            incoming.append(x)
        elif level > 9000 and (through is None or 10000 - level <= through):
            assert y, ("open outgoing", n, k, s, x)
            outgoing[10000 - level].append(y)
        else:
            keep.append(x)
    assert span(incoming) == boundary(n, k, s, cutoff)
    for r, targets in outgoing.items():
        earlier = boundary(n, k - 1, s + r, r - 1)
        assert len(span([*earlier, *targets])) == len(earlier) << len(targets), (n, k, s, r)
    return sorted(keep)


def window(n, k, start, length, finite):
    return [quotient(n, k, start + j, j + 1, length - j if finite else None)
            for j in range(length)]


def diff(n, k, s, x, page, y):
    v = ids(n, k, s, x)
    target = ids(n, k - 1, s + page, y)
    earlier = boundary(n, k - 1, s + page, page - 1)
    assert target not in earlier
    assert any(a == v and b and level == 10000 - page and b ^ target in earlier
               for a, b, level in basis(n, k, s))


def db_query(archive, name, query):
    db = sqlite3.connect(":memory:")
    try:
        db.deserialize(archive.read("kervaire/" + name + ".db"))
        db.execute("pragma trusted_schema=off")
        db.execute("pragma query_only=on")
        return db.execute(query).fetchall()
    finally:
        db.close()


with opt.db210.open("rb") as f:
    assert hashlib.file_digest(f, "sha256").hexdigest() == (
        "3992dbc36af96f8a6d63456b5c4a0014ba7e5b76987ed0debbc0f8b7d7f03647")
with zipfile.ZipFile(opt.db210) as archive:
    q = dict(db_query(archive, "map_AdamsSS_DC2h5_to_C2_t200",
                      "select id,map from map_AdamsE2_DC2h5_to_C2"))
    assert (q[0], q[1], q[192]) == ("", "0", "163,1,1")
    # h_1 n = 0, as a relation on its own.
    assert db_query(archive, "S0_AdamsSS_t261",
                    "select rel from S0_AdamsE2_relations where t=38 and s=6 "
                    "and rel='1,1,24,1'") == [("1,1,24,1",)]

# Order-two equation. The survival of h_6^2 is an external theorem.
assert not basis(S, 127, 0) and not basis(S, 126, 1)
assert cells[S, 127, 1] == ["324,1"]
assert cells[S, 126, 2] == ["69,2"] and cells[S, 126, 3] == ["0,1,69,2"]
assert quotient(S, 126, 2, 1, 2) == [1]
diff(S, 127, 1, 2259, 2, 2317)
assert not any(basis(S, 125, s) for s in range(5))
print("Order: d2(h7) = h0 h6^2, including dimensions and low empty groups.")

# Section 4. Encode Q^s c as (s, degree of c). In A only Sq_*^1 y=x
# can contribute besides the identity. In L the bottom square is collapsed.
def nishida(r, s, degree):
    terms = set()
    for i in range(r // 2 + 1):
        if i > degree - 62 or comb(s - r, r - 2*i) % 2 == 0:
            continue
        power, base = s - r + i, degree - i
        if power >= base and (power, base) != (62, 62):
            terms ^= {(power, base)}
    return terms


z, u1 = {(63, 63)}, {(63, 62)}
t, w = [tuple(nishida(r, s, c) for r in (1, 2)) for s, c in ((65, 62), (64, 63))]
assert t == (set(), u1) and w == (z, u1)
solutions = [(a, b) for a, b in product((0, 1), repeat=2)
             if tuple((x if a else set()) ^ (y if b else set())
                      for x, y in zip(t, w)) == (z, set())]
assert solutions == [(1, 1)]
print("Moore cells: the unique homology solution is Q^65 x + Q^64 y.")

# All finite inputs on the h_5^2 branch, including classes without a complete lift.
assert cells[S, 62, 2] == ["18,2"]
assert not basis(S, 63, 0) and not any(basis(S, 62, s) for s in range(2))
for m in range(1, 9):
    partial = window(S, 62, 2, m, True)
    full = window(S, 62, 2, m, False)
    d = min(m, 3 if m <= 6 else 4)
    assert partial[:d] == [[1]] + [[]] * (d - 1) and 2*d >= m
    if m in (7, 8):
        assert partial[:7] == [[1], [], [], [], [1], [], [1, 2]]
        assert full[:7] == [[1], [], [], [], [1], [], [2]]
        count = lambda grid: 1 << sum(map(len, grid[1:]))
        assert (count(partial), count(full)) == (8, 4)
        print("h5^2 length", m, "components 8, complete image 4, common restriction at 4.")

# The second-layer calculation in Section 15 has no incoming d2.
if opt.compare_rev4:
    assert boundary(N, 80, 12, 2) == {0}
assert boundary(D, 61, 9, 2) == {0}
print("Second layer: B2 vanishes in D(61,9).")

# Lifting along q_D. The two unresolved d4 sources are allowed.
assert not any(basis(N, k, s) for k in (94, 95) for s in range(4))
assert cells[N, 94, 4] == ["1,1,7,2,69,1,0"] and cells[N, 94, 5] == [q[192]]
assert cells[D, 125, 5] == ["192", "340,1,0"]
assert sorted(basis(D, 125, 5)) == [(1, None, 9995), (2, 16, 9998)]
assert cells[D, 124, 7][4] == cells[S, 124, 7][2] + ",0"
assert boundary(D, 125, 5, 4) == {0}
assert ids(D, 125, 5, 3385) == ids(N, 94, 5, 1076) == 1
# q[192] gives m1076 and q[0] kills the other basis vector.
assert ids(D, 125, 5, 3386) == 2
assert quotient(D, 125, 5, 1, 2) == [ids(D, 125, 5, 3385)]
print("D3385 is the unique d2-cycle over m1076.")
assert ids(D, 125, 6, 3479) == 4
assert ids(D, 124, 10, 3801) == 128 and cells[D, 124, 10][7] == "0,2,367,1,0"
assert window(N, 94, 6, 4, True) == [[2, 4], [], [2], [1, 2]]
assert window(N, 94, 6, 4, False) == [[2, 4], [], [], [2]]
for s, j in ((6, 1), (6, 2), (8, 1), (9, 0), (9, 1)):
    mon = cells[D, 125, s][j]
    assert mon.endswith(",1") and mon[:-1] + q[1] == cells[N, 94, s][j]
    if (s, j) == (6, 1):
        assert (2, None, 9996) in basis(D, 125, 6)  # nU requires a geometric lift
    else:
        assert any(a == 1 << j and (level <= 9000 or 10000 - level > 10 - s)
                   for a, _, level in basis(D, 125, s))
assert cells[S, 31, 5][0] == "24,1" and (1, None, 9000) in basis(S, 31, 5)
assert cells[N, 63, 1] == ["69,1,0"] and cells[N, 94, 6][1] == "24,1,69,1,0"
assert window(S, 93, 2, 4, False) == [[], [], [], [1]]
assert cells[S, 93, 5][0] == "1,1,163,1"
print("Moore flags: dimensions (2,0,1,2), complete image (2,0,0,1).")
print("Five projection coordinates checked. The nU lift uses geometry, not an open d4.")

# On the sphere the two bottom-cell readings agree modulo B2 and
# the same functional detects their common class modulo B4 and B5.
def phi(v):
    return (v & bits("1,2,4")).bit_count() % 2


b4 = boundary(S, 124, 10, 4)
assert b4 == boundary(S, 124, 10, 5) == span(map(bits, ("2,4", "0,3", "1,4")))
assert len(b4) == 8 and all(phi(v) == 0 for v in b4)
s2664, s2666 = (ids(S, 124, 10, j) for j in (2664, 2666))
assert (s2664, s2666) == (bits("2"), bits("4"))
assert (s2664 ^ s2666) in boundary(S, 124, 10, 2)
assert phi(s2664) == phi(s2666) == 1
print("Sphere (124,10): B4 = B5, rank 3. The functional detects [2] = [4] modulo B5.")

# The filtration-ten test in stem 124 and its Moore image.
if opt.compare_rev4:
    assert window(S, 124, 7, 4, False) == [[4], [], [], [16]]
    assert window(S, 124, 6, 5, False) == [[], [], [], [], [16]]
# For each prescribed projection the last denominator in grade ten
# already contains all incoming boundaries, even for the shortest test.
for s, length in ((0, 10), (2, 8), (5, 5)):
    assert 1 + s + (length - 1) == 10
    assert not any(basis(S, 125, s + j) for j in range(5 - s))
    if opt.compare_rev4:
        assert quotient(S, 124, 10, length) == [ids(S, 124, 10, 2666)]
    assert boundary(S, 124, 10, length) == boundary(S, 124, 10, 10)
print("Grade 10: same boundary denominator at lengths 10, 8 and 5.")
if opt.compare_rev4:
    assert [quotient(S, 124, s, s) for s in range(10, 13)] == [[16], [], []]
assert cells[S, 124, 10][4] == "0,2,367,1" and ids(S, 124, 10, 2666) == 16
assert cells[S, 124, 9][2] == "0,1,367,1" and ids(S, 124, 9, 2591) == 4
assert cells[S, 124, 6] == ["339,1"] and cells[S, 124, 7][2] == "0,1,339,1"
diff(S, 125, 5, 2387, 2, 2447)
diff(S, 124, 9, 2591, 2, 2671)
diff(S, 124, 6, 2388, 5, 2669)
assert boundary(S, 123, 11, 4) == {0, ids(S, 123, 11, 2671)}
assert not any(basis(N, 125, s) for s in range(5))
assert cells[N, 125, 5] == ["340,1,0"] and cells[S, 125, 5] == ["340,1"]
assert ids(N, 125, 5, 2365) == 1 and basis(N, 125, 5) == [(1, None, 9995)]
assert boundary(N, 124, 11, 5) == span(ids(N, 124, 11, j) for j in (2730, 2732))
assert all(cells[N, 124, 11][j].endswith(",0") for j in (3, 5))
print("Sphere grade 10 and the Moore length-8 test: two d2, one d5, B4 and B5 checked.")
print("No assertion uses a value for the open differential on m2365.")
