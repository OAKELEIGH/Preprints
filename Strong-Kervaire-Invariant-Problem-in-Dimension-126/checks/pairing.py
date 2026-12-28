"""Direct Moore pairing inputs on A2. Run python pairing.py CSV49 DB210.zip CHARTS.

The output tests individual E2 columns, using only assigned short boundaries.
It does not claim that the archive determines the full B4 or any open d5.
"""
import argparse
from collections import Counter, defaultdict
import csv
from functools import cache
import hashlib
from itertools import product
import json
from pathlib import Path
import sqlite3
import zipfile

if not __debug__:
    raise SystemExit("Enable assertions")
parser = argparse.ArgumentParser(description=__doc__)
for opt in ("csv49", "db210", "charts"):
    parser.add_argument(opt, type=Path)
args = parser.parse_args()
S, M, D = "S0", "C2", "DC2h5"
assert hashlib.sha256(args.db210.read_bytes()).hexdigest() == (
    "3992dbc36af96f8a6d63456b5c4a0014ba7e5b76987ed0debbc0f8b7d7f03647"
)
archive = zipfile.ZipFile(args.db210)


def db(name):
    conn = sqlite3.connect(":memory:")
    conn.deserialize(archive.read("kervaire/" + name + ".db"))
    conn.execute("pragma trusted_schema=off")
    conn.execute("pragma query_only=on")
    return conn


def csv49(name):
    with (args.csv49 / (name + ".csv")).open(encoding="utf16") as f:
        yield from csv.DictReader(f)


def bits(code):
    if code in (None, "[NULL]"):
        return None
    v = 0
    for i in filter(None, code.split(",")):
        v ^= 1 << int(i)
    return v


def span(vectors):
    space = {0}
    for v in vectors:
        space |= {w ^ v for w in space}
    return space


def mon(code):
    # The unpaired last integer of a module monomial names the module generator.
    a = list(map(int, filter(None, code.split(","))))
    u = a.pop() if len(a) % 2 else None
    return u, tuple(i for i, e in zip(a[::2], a[1::2]) for _ in range(e))


basis = defaultdict(list)
ss = {49: defaultdict(list), 210: defaultdict(list)}
rules = {}
for n in (S, M, D):
    conn = db(n + "_AdamsSS_t" + ("261" if n == S else "200"))
    code = n + "_AdamsE2"
    if n == S:
        gen = conn.execute("select name,t-s,s from S0_AdamsE2_generators where id=366")
        assert gen.fetchone() == ("x_{123,9}", 123, 9)
    # Check the entire ordered basis against CW49 CSV and the pinned chart.
    path = args.charts / (n + ".js")
    if n == S and not path.exists():
        path = args.charts / "LWX.js"
    chart = json.JSONDecoder().raw_decode(path.read_text(encoding="utf8").split(" = ", 1)[1])[0]
    if n == S:
        assert chart["gen_names"][366] == "x_{123,9}"
    first = {}
    for b in chart["bullets"]:
        key = (round(b["x"]), round(b["y"]))
        assert first.setdefault(key, b["i0"]) == b["i0"]
    tab = conn.execute(f"select t-s,s,mon from {code}_basis order by id")
    ordered = defaultdict(list)
    for k, s, text in tab:
        ordered[k, s].append(text)
        basis[n, k, s].append(mon(text))
    seen = set()
    for rec in csv49(code + "_basis"):
        k, s, j = (int(rec[x]) for x in ("stem", "s", "index"))
        idx = first[k, s] + j
        assert idx not in seen
        seen.add(idx)
        assert ordered[k, s][j] == rec["mon"] == ",".join(map(str, chart["basis"][idx]))
    assert len(seen) == len(chart["basis"]) == sum(map(len, ordered.values()))
    if n in (S, D):
        rels = list(conn.execute(f"select rel,t-s,s from {code}_relations where t<=200"))
        if n == D:
            assert set(rels) == {(r["rel"], int(r["stem"]), int(r["s"]))
                                 for r in csv49(code + "_relations")}
        for rel, k, s in rels:
            head, *tail = map(mon, rel.split(";"))
            rules.setdefault((n, head), tail)
    if n != S:
        for k, s, a, d, level in conn.execute(f"select t-s,s,base,diff,level from {code}_ss"):
            ss[210][n, k, s].append((bits(a), bits(d), level))
        for r in csv49(code + "_ss"):
            key = (n, int(r["stem"]), int(r["s"]))
            ss[49][key].append((bits(r["base"]), bits(r["diff"]), int(r["level"])))
    conn.close()

conn = db("map_AdamsSS_C2_to_S0_t200")
projection = dict(conn.execute("select id,map from map_AdamsE2_C2_to_S0"))
assert projection == {int(r["id"]): r["map"] for r in csv49("map_C2_to_S0")}
conn.close()
archive.close()
assert basis[D, 0, 0] == [(0, ())]
assert basis[S, 123, 9][0] == (None, (366,))
assert basis[M, 2, 1] == [(1, ())] and projection[1] == "1,1"
assert basis[M, 0, 0] == [(0, ())] and projection[0] == ""


@cache
def reduce_D(u, factors):
    # Each step adds a monomial multiple of an archived relation over F_2.
    counts = list(Counter(factors).items())
    for exps in product(*(range(a + 1) for _, a in counts)):
        x = tuple(i for (i, a), e in zip(counts, exps) for _ in range(e))
        tail = rules.get((D, (u, x)), rules.get((S, (None, x))))
        if tail is None:
            continue
        rest = tuple(i for (i, a), e in zip(counts, exps) for _ in range(a - e))
        out = set()
        for v, y in tail:
            out ^= reduce_D(u if v is None else v, tuple(sorted(rest + y)))
        return frozenset(out)
    return frozenset({(u, factors)})


def image(m, target):
    # j_D((p m) x_{123,9}), where j_D sends 1 to the bottom generator 0.
    u, x = m
    out = set()
    for term in filter(None, projection[u].split(";")):
        v, y = mon(term)
        assert v is None
        out ^= reduce_D(0, tuple(sorted(x + y + (366,))))
    return sum(1 << basis[target].index(w) for w in out)


def short(tab, target, v):
    # Compare the spans of the given incoming vectors and the given
    # source images after each page. Missing values contribute no columns.
    n, k, s = target
    values = []
    found = None
    for page in (2, 3, 4):
        incoming = [a for a, d, l in tab[target] if 2 <= l <= page and d is not None]
        values.extend(d for _, d, l in tab[n, k+1, s-page]
                      if l == 10000-page and d is not None)
        assert span(values) == span(incoming)
        if found is None and v in span(values):
            found = page
    return found


expected = {(2, 1): None, (19, 5): 2, (27, 9): 2, (38, 8): 3,
            (43, 9): 2, (45, 10): 3, (50, 11): 3}
for release, tab in ss.items():
    total = nonzero = 0
    remaining = {}
    removed = Counter()
    for (n, k, s), inputs in list(basis.items()):
        if n != M or k+s > 69:
            continue
        assert k >= 0 and s >= 0
        target = (D, k+122, s+9)
        for m in inputs:
            total += 1
            v = image(m, target)
            if not v:
                continue
            nonzero += 1
            page = short(tab, target, v)
            if page is not None:
                removed[page] += 1
                continue
            # No input combinations in these degrees can cancel an outgoing arrow.
            assert len(inputs) == len(tab[M, k, s]) == 1
            a, d, level = tab[M, k, s][0]
            assert a == 1
            if (k, s) == (2, 1):
                assert v == 1 << 5 and d is None and level == 9000
                remaining[k, s] = None
                continue
            page = 10000-level
            assert page in (2, 3) and d == 1
            dest = (M, k-1, s+page)
            assert (1, 1, page) in tab[dest]
            if page == 3:
                # No earlier incoming d2, including any unassigned d2.
                assert not basis[M, k, s+1]
                assert not any(l == 2 for _, _, l in tab[dest])
            remaining[k, s] = page
    assert (total, nonzero) == (408, 26)
    assert remaining == expected
    assert removed == {2: 9, 3: 7, 4: 3}
    print('Counts by first recorded page:', sorted(removed.items()))
    print(f"CW{release}: {total} columns, {nonzero} nonzero on E2, "
          f"{nonzero-len(remaining)} in recorded B4.")
    print("Remaining inputs and outgoing pages (None for m2):", sorted(remaining.items()))
