"""Check the combined correction in Section 8 and the Ext comparison in Appendix B.
Only CW49 supplies Adams differential rows. The CW210 queries use
basis elements, relations, generators and maps on the second page.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import sqlite3
import zipfile

S, E, F = "S0", "Ceta", "Cnu"
H, K, J = "CW_eta_nu", "CW_eta_V_nu", "CW_eta_nu_V_nu"
SHA210 = "3992dbc36af96f8a6d63456b5c4a0014ba7e5b76987ed0debbc0f8b7d7f03647"
SHA49 = {
    S: "1bda3eb3509a1741ef9d87e6e90210c75b5b3be483c5c6f7d0e17c456f1fc062",
    E: "d1d0183ddf687c7b0dd13fa2d536341a22ba4496617f474018f149fd604b78ca",
    F: "169774455de3121a4319dcdd9fd16ca8a800d05a1e0497db1f6842e7efe423db",
    H: "8268c507f58092f50904ef1af6ad627f1f6c52574da84acf3deacc59d09c6571",
}
SHA49_DB = {
    S: "518a2ed86af6d4f7bcdc5db135ab6252bd50df34492ae208663aa1c140a820ed",
    E: "ca0f379210e07d2908576c6e0ddb8889db9b17c8ef426a68b0831bb3f606b477",
    F: "e1274528151c3391f5e5f4de72f8428a68b5e145a07bb3cc946781efd9bfdbbe",
    H: "90348cf74380b68dca4c6bcac1ff372289ab1a2c5dd58ebd2ea3c0751f0497ae",
}
DEG = {
    S: [(127,7), (128,5), (126,10), (127,8), (126,11), (127,12), (128,10),
        (126,8), (125,10), (125,11), (128,8), (128,9), (127,11), (127,13)],
    E: [(134,9), (133,11)],
    F: [(134,8), (134,9), (133,11)],
    H: [(134,8), (134,9), (133,11), (133,12)],
    K: [(7,1), (134,8), (134,9), (133,11)],
    J: [(7,1), (134,8), (134,9), (133,11), (133,12)],
}
GEN = [394,396,397,414,415,427,412,413]
MAPS = {(E,K):[0], (F,K):[0,1,4,418], (K,J):[0,4,7,718], (H,J):[0,1,4,6]}
RELS = {
    S: ["1,2,412,1", "1,2,413,1", "0,1,1,1",
        "1,1,395,1;1,1,394,1", "1,1,394,1;1,1,392,1;0,2,396,1",
        "1,1,85,1;0,1,2,1,75,1"],
    J: ["323,1,7;397,1,4;3,1,397,1,0", "322,1,10;427,1,4", "0,1,414,1,4;443,1,2"],
}


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def key(n,k,f):
    return f"{n}/{k}/{f}"


def query_db(z, prefix):
    # Load exactly one database into an ephemeral, read-only connection.
    name, = [x for x in z.namelist() if x.startswith("kervaire/"+prefix+"_t") and x.endswith(".db")]
    db = sqlite3.connect(":memory:")
    db.deserialize(z.read(name))
    db.execute("pragma query_only=on")
    db.execute("pragma trusted_schema=off")
    return db


def compare_basis(n, old_folder, db):
    p = old_folder / f"{n}_AdamsSS_t{261 if n == S else 200}.db"
    if digest(p) != SHA49_DB[n]:
        raise ValueError(f"Expected original cw49 SQLite database for {n}")
    old = sqlite3.connect(":memory:")
    old.deserialize(p.read_bytes())
    old.execute("pragma query_only=on")
    old.execute("pragma trusted_schema=off")
    query = f"select id, mon, repr from {n}_AdamsE2_basis where s=? and t=? order by id"
    for k, f in DEG[n]:
        old_rows = list(old.execute(query, (f, k+f)))
        assert old_rows and old_rows == list(db.execute(query, (f, k+f))), (n, k, f)
    old.close()
    print(f"{n}: cw49 and cw210 bases agree in all {len(DEG[n])} selected bidegrees.")


def extract(folder, archive, old_folder=None):
    if digest(archive) != SHA210:
        raise ValueError("Expected cw210 kervaire_database.zip")
    rows, bases, maps, rels, names = {}, {}, {}, {}, {}
    for n in SHA49:
        p = folder / (n + "_AdamsE2_ss.csv")
        if digest(p) != SHA49[n]:
            raise ValueError(f"Expected original cw49 file for {n}")
        with p.open(encoding="utf-16") as f:
            for r in csv.DictReader(f):
                k, s = int(r["stem"]), int(r["s"])
                if (k,s) in DEG[n]:
                    rows.setdefault(key(n,k,s), []).append([r["base"], r["diff"], int(r["level"])])
    with zipfile.ZipFile(archive) as z:
        for n in DEG:
            db = query_db(z, n+"_AdamsSS")
            if old_folder and n in SHA49_DB:
                compare_basis(n, old_folder, db)
            for k, f in DEG[n]:
                res = db.execute(f"select mon from {n}_AdamsE2_basis where s=? and t=? order by id", (f,k+f))
                bases[key(n,k,f)] = [r[0] for r in res]
            for rel in RELS.get(n, []):
                r, = db.execute(f"select rel from {n}_AdamsE2_relations where rel=?", (rel,))
                rels.setdefault(n, []).append(r[0])
            if n == S:
                for i in GEN:
                    names[str(i)] = db.execute("select name from S0_AdamsE2_generators where id=?", (i,)).fetchone()[0]
            db.close()
        for (a,b), indices in MAPS.items():
            n = a+"_to_"+b
            db = query_db(z, "map_AdamsSS_"+n)
            maps[n] = {str(i): db.execute(f"select map from map_AdamsE2_{n} where id=?", (i,)).fetchone()[0]
                       for i in indices}
            db.close()
    return dict(Adams_cw49=rows, basis_cw210=bases, relations_cw210=rels,
                maps_cw210=maps, names_cw210=names)


def span(rows):
    values = {frozenset()}
    for row in rows:
        values |= {r ^ frozenset(row) for r in values}
    return values


def check(data):
    rows = data["Adams_cw49"]
    B = data["basis_cw210"]
    assert data["relations_cw210"] == RELS
    assert [data["names_cw210"][str(i)] for i in GEN] == [
        "x_{126,8,3}", "x_{127,7}", "x_{127,7,2}", "x_{126,9}",
        "x_{127,8}", "x_{126,11}", "x_{125,10}", "x_{125,10,2}"]
    assert all(k.split("/")[0] in SHA49 for k in rows)

    def mon(n,k,f,i):
        return B[key(n,k,f)][i]

    def row(n,k,f,source):
        matches = [(d, l) for x,d,l in rows[key(n,k,f)] if x==source]
        assert len(matches)==1, (n,k,f,source)
        return matches[0]

    def vec(x):
        return frozenset(map(int, x.split(",")))

    def boundaries(n,k,f,r):
        return span([vec(x) for x,d,l in rows[key(n,k,f)] if l<=r])

    def d2cycles(n,k,f):
        # All d2 values here are fixed. The table is in a row-echelon basis.
        tab = rows[key(n,k,f)]
        assert len(span([vec(x) for x,d,l in tab])) == 2**len(B[key(n,k,f)])
        outputs = [vec(d) for x,d,l in tab if l==9998]
        assert len(span(outputs)) == 2**len(outputs)
        return span([vec(x) for x,d,l in tab if l!=9998])

    def cycle_bound(k,f,page):
        # Give an upper bound on Z_page using only assigned outgoing rows.
        # On each page check independence modulo all earlier target boundaries.
        tab = rows[key(S,k,f)]
        assert len(tab) == len(B[key(S,k,f)])
        assert len(span([vec(x) for x,d,l in tab])) == 2**len(tab)
        remaining = []
        outputs = {}
        for x,d,level in tab:
            r = 10000-level
            if 2 <= r <= page and d not in ("", "[NULL]"):
                outputs.setdefault(r, []).append(vec(d))
            else:
                remaining.append(vec(x))
        for r, images in outputs.items():
            earlier = boundaries(S,k-1,f+r,r-1)
            assert len(span([*earlier, *images])) == len(earlier)*2**len(images)
        return span(remaining)

    # Section 8. The two longer Moore corrections give top symbols in
    # Z_3(126,8). Check the reductions of h1 (s2651+s2654) and h1 s2655
    # to multiples of h0. The last vector s2656 already has an h0 factor.
    assert cycle_bound(126,8,3) == span([{0,3},{4},{5}])
    rules = {head:tail for head,*tail in (r.split(";") for r in data["relations_cw210"][S])}
    a,b,c,d = [mon(S,126,8,i) for i in (0,3,4,5)]
    middle, = rules["1,1,"+a]
    assert rules[middle] == ["1,1,"+b, "0,2,396,1"]
    assert c.startswith("69,1,") and rules["1,1,"+c[5:]] == ["0,1,2,1,75,1"]
    assert d.startswith("0,6,") and rules["0,1,1,1"] == []

    # For Delta = partial_3 Z, successive divisions by tau require only
    # these three upper bounds. No value is used for d9 on s2879.
    assert cycle_bound(128,8,9) == span([])
    assert cycle_bound(128,9,8) == span([{2}])
    assert mon(S,128,9,2) == "0,1,3,1,68,1,69,1"  # s2879
    assert mon(S,128,10,3) == "0,2,3,1,68,1,69,1"  # h0 s2879 = s2962
    assert vec("3") not in boundaries(S,128,10,2)
    assert cycle_bound(128,10,7) == boundaries(S,128,10,3) == span([{2},{3}])
    print("Section 8: h1^2 relations on Z3(126,8), Z9, Z8 and Z7 bounds in stem 128 checked.")

    def image(a,b,k,f,i,omit_bottom=False):
        # A module monomial is a sphere monomial followed by its generator id.
        *factors, ind = mon(a,k,f,i).split(",")
        terms = data["maps_cw210"][a+"_to_"+b][ind].split(";")
        out = set()
        for term in terms:
            if omit_bottom and term.split(",")[-1]=="0":
                continue
            target = ",".join(factors+[term])
            for rel in RELS.get(b, []):
                left, *right = rel.split(";")
                if target == left:
                    pieces = right
                    break
            else:
                pieces = [target]
            for piece in pieces:
                out.symmetric_difference_update([B[key(b,k,f)].index(piece)])
        return out

    assert row(S,127,7,"0,1") == ("[NULL]",9997)  # no result imported for the desired d3
    assert vec("0,1") in d2cycles(S,127,7) - boundaries(S,127,7,2)
    assert row(S,128,5,"0")==("3",9998)
    assert [mon(S,127,7,i) for i in (0,1)]==["397,1","396,1"]
    B2 = boundaries(S,126,10,2)
    assert d2cycles(S,126,10) == span([*B2, {2}]) and vec("2") not in B2
    assert mon(S,126,10,2)=="0,2,394,1"
    print("cw49: x has unknown d3 and its only nonzero E3 target is h0^2 x126,8,3.")

    assert B[key(J,7,1)]==["4","3,1,0"] and B[key(K,7,1)]==["3,1,0"]
    assert row(H,134,8,"1")==("1,6,7,8",9996)
    assert row(F,134,8,"0")==("5",9997)
    assert row(E,134,9,"0")==("2",9998)
    assert image(F,K,133,11,5)==image(E,K,133,11,2)=={7}
    assert image(F,K,134,8,0)=={1}
    u, w = image(H,J,134,8,1), image(K,J,134,8,1)
    assert u=={2,6} and w=={3,6} and u^w=={2,3}
    assert all(mon(J,134,8,i+2)==mon(S,127,7,i)+",4" for i in (0,1))
    assert image(H,J,133,12,1,omit_bottom=True)=={5}
    assert all(mon(H,133,12,i).split(",")[-1] in ("0","1") for i in (6,7,8))
    assert data["maps_cw210"][H+"_to_"+J]["1"]=="1"
    assert image(K,J,134,9,1)=={3}
    assert mon(J,133,12,5)==mon(S,126,11,0)+",4"=="427,1,4"
    print("H and K: the two sources sum to vx and q sends the H target to h1 x126,11.")

    assert len(B[key(J,134,9)])==6
    assert image(H,J,134,9,0)=={0} and image(H,J,134,9,2)=={5}
    assert row(H,134,9,"0")[1]<=9996 and row(H,134,9,"2")[1]==2
    for a,b in [(0,1),(1,3)]:
        assert row(F,134,9,str(a))[1]<=9996
        assert image(F,K,134,9,a)=={a} and image(K,J,134,9,a)=={b}
    assert image(H,J,134,9,1)=={4} and row(H,134,9,"1")==("3",9998)
    assert image(H,J,133,11,3)=={9}
    assert mon(J,134,9,2)==mon(S,127,8,0)+",4" and row(S,127,8,"0")==("1",9998)
    assert mon(S,126,10,1)+",4;"+mon(J,133,11,8) in RELS[J]
    print("J(134,9): four d3 cycles and two independent d2 outputs; B3=B2 at (133,12).")

    assert mon(S,127,12,0)=="1,1,427,1"
    assert vec("0") in d2cycles(S,127,12) - boundaries(S,127,12,2)
    assert vec("0") in boundaries(S,127,12,3)
    assert d2cycles(S,126,11)==span([{1},{2},{4},{5}])
    assert [mon(S,126,11,i) for i in (1,2,4,5)]==["1,1,413,1","1,1,412,1","0,2,414,1","0,9,69,2"]
    print("h1 kills every d2 cycle at S(126,11), while h1 x126,11 is nonzero modulo B2.")
    print("Coordinate checks passed. Naturality, the Leibniz rule and the q comparison are in Appendix B.")



if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv49', type=Path)
    parser.add_argument('db49', type=Path)
    parser.add_argument('db210', type=Path)
    opt = parser.parse_args()
    check(extract(opt.csv49, opt.db210, opt.db49))
