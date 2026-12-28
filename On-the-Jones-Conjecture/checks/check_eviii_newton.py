"""Mod-128 ABBV check for EVIII. Coordinates of roots are doubled.
Python >= 3.10, no dependencies. Run python -B check_eviii_newton.py.
"""
from itertools import product, combinations
from functools import lru_cache

def dot(x, y):
    return sum(a*b for a,b in zip(x,y,strict=True))

def D(i,j,sign=1):
    return tuple(2*((k==i)+sign*(k==j)) for k in range(8))

half = {s for s in product((-1,1), repeat=8) if s.count(-1)%2==0}
rootsD = {tuple(c*x for x in D(i,j,t)) for i,j in combinations(range(8),2)
          for t in (-1,1) for c in (-1,1)}
baseD = [D(0,1)]+[D(i+1,i,-1) for i in range(7)]
simple = [(1,-1,-1,-1,-1,-1,-1,1)]+baseD[:-1]
assert len(half)==128 and len(rootsD)==112

def coeff(v):
    # v is twice a vector of the E8 lattice. Compute simple root coordinates.
    b=v[7]
    x=[(t-b*s)//2 for t,s in zip(v,simple[0])]
    assert sum(x)%2==0
    ans=(b,sum(x)//2)+tuple(sum(x[i:]) - (sum(x)//2 if i==1 else 0) for i in range(1,7))
    assert tuple(sum(c*z for c,z in zip(ans,col)) for col in zip(*simple))==v
    return ans

def residue(v):
    return sum((c%2)<<i for i,c in enumerate(coeff(v)))

def reflect(v,r):
    t,rem=divmod(dot(v,r),4)
    assert not rem
    return tuple(x-t*y for x,y in zip(v,r))

def positive(v):
    return next(t for t in v if t)>0

def mat(r):
    return tuple(residue(reflect(v,r)) for v in simple)

def apply(m,x):
    y=0
    while x:
        low=x&-x
        y ^= m[low.bit_length()-1]
        x ^= low
    return y

def orbits():
    left=set(range(256))
    gens=list(map(mat,baseD))
    while left:
        work=[min(left)]
        left.remove(work[0])
        for x in work:
            for g in gens:
                y=apply(g,x)
                if y in left:
                    left.remove(y)
                    work.append(y)
        yield tuple(sorted(work))

def cosets():
    start=frozenset(x for x in half if positive(x))
    seen={start:1}
    todo=[(start,1,tuple(1<<i for i in range(8)))]
    gens=[(r,mat(r)) for r in simple]
    for tangent,sgn,M in todo:
        for r,g in gens:
            temp=[reflect(v,r) for v in tangent]
            newsgn=sgn*(-1)**sum(not positive(x) for x in temp)
            nxt=frozenset(x if positive(x) else tuple(-a for a in x) for x in temp)
            if nxt in seen:
                assert seen[nxt]==newsgn
            else:
                seen[nxt]=newsgn
                todo.append((nxt,newsgn,tuple(apply(g,x) for x in M)))
    assert len(todo)==135
    return todo

mod=128
one=(1,)+(0,)*7

def mul(x,y):
    a=[0]*15
    for i,u in enumerate(x):
        for j,v in enumerate(y):
            a[i+j]+=u*v
    for i in range(14,7,-1):
        for e in (0,1,3,4):
            a[i-8+e]-=a[i]
    return tuple(t%mod for t in a[:8])

def powr(x,n):
    acc=one
    while n:
        if n%2:
            acc=mul(acc,x)
        x=mul(x,x)
        n//=2
    return acc

def evaluate(shift=0):
    # Independent values 1, t, ..., t^7 permuted cyclically.
    def ev(v):
        return v[shift:]+v[:shift]
    @lru_cache(None)
    def rootvalue(v):
        return ev(coeff(v))
    p64=[powr(ev(tuple((x>>i)&1 for i in range(8))),64) for x in range(256)]
    O=list(orbits())
    entries=[[0]*8 for _ in O]
    for tangent,sgn,M in cosets():
        den=one
        for v in tangent:
            den=mul(den,rootvalue(v))
        inv=powr(den,255*64-1)
        assert mul(den,inv)==one
        for i,orbit in enumerate(O):
            numer=tuple(sum(col) for col in zip(*(p64[apply(M,x)] for x in orbit)))
            for l,val in enumerate(mul(numer,inv)):
                entries[i][l]+=sgn*val
    return [(o[0],len(o),tuple(a%mod for a in w)) for o,w in zip(O,entries)]

# (twice a lift, minimum guaranteed divisor of m, size, formal answer)
tests=[
    ((0,)*8, 1, 1, 0),
    ((4,)+(0,)*7, 16, 1, 88),
    ((2,2)+(0,)*6, 2, 56, 0),
    ((2,)*4+(0,)*4, 16, 70, 104),
    ((1,)*8, 2, 64, 0),
    ((3,-1)+(1,)*6, 16, 64, 64),
]

def orbit(v,gens):
    seen={v}
    todo=[v]
    for x in todo:
        for r in gens:
            y=reflect(x,r)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return todo

def rational(z):
    """Second implementation: exact rational localization for six actual
    integral orbits. Generate 135 points by cosets of the stabilizer of
    [2e_1] mod 2. Use w^{-1}z directly, without reorienting root sets.
    """
    from fractions import Fraction
    from math import prod
    # v in 2 times the lattice.  Calculate the inverse action on z
    # by carrying the full matrix of the current Weyl word.
    start=tuple(tuple(4*(i==k) for i in range(8)) for k in range(8))
    # Row i is 4 times w(e_i).
    todo=[start]
    seen={residue(start[0])}
    for rows in todo:
        for r in simple:
            new=tuple(reflect(row,r) for row in rows)
            x=residue(new[0])
            if x not in seen:
                seen.add(x)
                todo.append(new)
    assert len(todo)==135
    pts=[]
    for rows in todo:
        v=tuple(dot(row,z) for row in rows)
        # Using the same scale for numerator weights and denominator roots.
        den=prod(dot(r,v) for r in half if r[0]==1)
        assert den
        pts.append((v,den))
    data=[]
    for lift,divisor,size,value in tests:
        weights=orbit(lift,baseD)
        m,rem=divmod(len(weights),size)
        assert not rem and m%divisor==0
        ans=sum(Fraction(sum(dot(w,v)**64 for w in weights),den) for v,den in pts)
        assert ans.denominator==1 and ans.numerator%128==value*m%128==0
        data.append(ans.numerator)
    return data

def check():
    from math import factorial, comb
    assert len({residue(r) for r in half|rootsD})==120
    assert 0 not in {residue(r) for r in half|rootsD}
    O=list(orbits())
    expected={}
    for lift,divisor,size,value in tests:
        o,= [o for o in O if residue(lift) in o]
        assert len(o)==size and value*divisor%128==0
        expected[o[0]]=(size,(value,)+(0,)*7)
    assert len(expected)==len(O)==6
    for shift in (0,1,5):
        result={key:(size,v) for key,size,v in evaluate(shift)}
        assert result==expected
    # Bounding orbit multiplicities for all possible numbers of nonzero
    # coordinates in the singleton and 70-element residue orbits.
    assert all((2**k*comb(8,k))%16==0 for k in range(1,8))
    assert all((2**min(7,k))%16==0 for k in range(4,9))
    assert all((2**j*comb(64,j))%128==0 for j in range(1,65))
    assert (3**64-1)%512==256 and factorial(64)%2**64==2**63
    print('135 cosets; 3 evaluations modulo 128 agree.')
    print('Orbit sizes and residues:', [(s,v) for _,_,s,v in tests])
    exact=rational((0,1,2,3,4,5,6,8))
    assert exact==rational((1,2,4,8,16,32,64,128))
    assert exact==[82186551873986483997821479536000*n for n in (0,1,0,7,0,-8)]
    print('Two exact rational checks, s_64 for the chosen lifts:',exact)
    print('All finite checks passed.')

if __name__=='__main__':
    check()
