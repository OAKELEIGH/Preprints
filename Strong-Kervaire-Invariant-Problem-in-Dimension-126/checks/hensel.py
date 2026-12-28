"""Rank checks for Sections 5-7, Python 3.11+, standard library.
Use differential data from CW49. Charts give basis coordinates and products.
The extra d4 is an input from LWX.
"""
import argparse
import csv
from pathlib import Path
from collections import defaultdict
import hashlib
import json

if not __debug__:
    raise SystemExit("Run without -O")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("csv49", type=Path)
parser.add_argument("charts", type=Path)
args = parser.parse_args()
folder = args.charts
def chart(name, sha):
    raw = (folder / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == sha
    return json.JSONDecoder().raw_decode(raw.decode('utf8').split(' = ', 1)[1])[0]

L = chart('LWX.js' if (folder/'LWX.js').exists() else 'S0.js','94156989f3161314c728c08e2e4aed1a10cbd5375e128a356475fa55d5023293')
M = chart('C2.js','cce5ed28c96eb7d92c38afebc0273f6038bd7c62b8aaecd88dfee5711d889f42')
def ids(b):
    return tuple(b['i0'] + j for j in b['b'])

def address(b):
    return round(b['x']), round(b['y'])

cells = defaultdict(list)
base = {address(b): b["i0"] for b in L["bullets"]}
def parse(x):
    return [int(i) for i in x.split(',') if i]
source = args.csv49 / "S0_AdamsE2_ss.csv"
assert hashlib.sha256(source.read_bytes()).hexdigest() == "1bda3eb3509a1741ef9d87e6e90210c75b5b3be483c5c6f7d0e17c456f1fc062"
with source.open(encoding='utf16') as fd:
    for row in csv.DictReader(fd):
        key = int(row['stem']), int(row['s'])
        if not 123 <= key[0] <= 129 or key[1] > 42:
            continue
        src = tuple(base[key] + i for i in parse(row['base']))
        dst = None if row['diff'] == '[NULL]' else parse(row['diff'])
        cells[key].append((src, int(row['level']), dst))

def known(v, lev, dst, eps):
    if v == (3741,):
        assert lev == 9996 and not dst
        return 4, [0, 1, 2] + [3]*eps    # LWX, p. 55
    if lev > 9000 and dst:
        return 10000-lev, dst

def incoming(k,s,r,eps):
    rows, pending = [], []
    for j in range(2,r+1):
        for v,lev,dst in cells[k+1,s-j]:
            a = known(v,lev,dst,eps)
            if a and a[0] == j:
                rows.append(a[1])
            elif not a and lev > 9000 and 10000-lev <= j:
                pending.append((j,v))
    return rows,pending

def rank(rows):
    pivots = {}
    for row in rows:
        t = sum(1 << i for i in row)
        while t:
            bit = t.bit_length()-1
            if bit not in pivots:
                pivots[bit] = t
                break
            t ^= pivots[bit]
    return len(pivots)

def piece(k,s,eps,lower=None,cap=None):
    if lower is None:
        lower, cap = (18,4) if k == 125 else (16,min(4,31-s))
    n = len(cells[k,s])
    b = 0
    for r in range(2,min(s-lower+1,5)+1):
        earlier,pending = incoming(k,s,r-1,eps)
        now,_ = incoming(k,s,r,eps)
        if len(now) > len(earlier):
            assert not pending
        b += rank(now)-rank(earlier)
    blocks = defaultdict(list)
    for v,lev,dst in cells[k,s]:
        a = known(v,lev,dst,eps)
        if a and a[0] <= cap:
            blocks[a[0]].append(a[1])
    o = 0
    for r,rows in blocks.items():
        earlier,pending = incoming(k-1,s+r,r-1,eps)
        assert not pending
        delta = rank(earlier+rows)-rank(earlier)
        assert delta == len(rows)
        o += delta
    return n,b,o,n-b-o

for eps in (0,1):
    for k,answer in [(125,[31,10,20,1]),(126,[34,26,8,0])]:
        table = [piece(k,s,eps) for s in range(19,31)]
        assert [row[-1] for row in table] == [int(k==125 and s==25) for s in range(19,31)]
        totals = list(map(sum,zip(*table)))
        assert totals == answer
        for s, counts in enumerate(table,19):
            print('  stem, grade, dimension, incoming, outgoing, remainder:', k,s,*counts)
        print('epsilon, stem, totals:', eps,k,totals)
    rows,_ = incoming(125,25,8,eps)
    assert rank(rows) == 2 and rank(rows+[[2]]) == 3

assert len(cells[126,18]) == 4 and len(cells[125,18]) == 2
assert sum(address(b)==(126,18) for b in M['bullets']) == 5
p, = [j for j,b in enumerate(L['bullets']) if ids(b)==(3407,)]
h0 = set()
for rec in L['prods'][str(p)]:
    if rec['p'] and address(L['bullets'][rec['p'][0]]) == (125,19):
        for pt in rec['p']:
            h0.symmetric_difference_update(ids(L['bullets'][pt]))
assert h0 == {3487}
print('Moore dimensions and h0 checked')


assert cells[127,1] == [((2259,),9998,[0])]
assert cells[126,3] == [((2317,),2,[0])]
assert L['basis'][2317] == [0,1] + L['basis'][2260]
assert L['gen_names'][324] == 'h_7' and L['gen_names'][69] == 'h_6'
assert not cells[127,0]
print("d2(h7) and its target checked")

for eps in (0,1):
    pieces = [piece(125,s,eps,13,4) for s in range(17,25)]
    print("projection",pieces)
    assert all(n==b+o for n,b,o,_ in pieces)
# The CW210 value is supplied separately. Check the CW49 quotient.
assert ((2646,2647),9997,None) in cells[127,7]
assert ((2818,),9000,None) in cells[126,10]
assert len(cells[126,10])==5
hits,pending = incoming(126,10,2,0)
assert not pending and rank(hits)==3 and rank(hits+[[2]])==4
assert ((2816,),9998,[2]) in cells[126,10]
print("CW49 E3(126,10) has dimension one, generated by local [2].")
