"""Independent finite row checks for sections 6, 9 and 12-19. Python >= 3.11.
No code from project checkers is imported. Reads only. See README.md.
"""
from pathlib import Path
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import product
import argparse, sqlite3, csv, json, hashlib, zipfile
if not __debug__: raise SystemExit("Assertions must be enabled")
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument("csv49",type=Path)
ap.add_argument("db210",type=Path)
ap.add_argument("charts",type=Path)
ap.add_argument("--compare-rev4",action="store_true",
                help="Also check the earlier Sections 14, 18 and 19.")
arg=ap.parse_args()
arg.dchart=arg.charts/"DC2h5.js"
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(arg.db210)=="3992dbc36af96f8a6d63456b5c4a0014ba7e5b76987ed0debbc0f8b7d7f03647"
z=zipfile.ZipFile(arg.db210)
S,M,K,D,A="S0","C2","C2h5","DC2h5","Ctheta4"
def read(prefix):
 db=sqlite3.connect(":memory:")
 db.deserialize(z.read("kervaire/"+prefix+".db"))
 db.execute("pragma trusted_schema=off")
 db.execute("pragma query_only=on")
 return db
dbs={n:read(n+"_AdamsSS_t"+("261" if n==S else "200")) for n in (S,M,K,D,A)}
def maps(src,tgt):
 f=src+"_to_"+tgt
 d=read("map_AdamsSS_"+f+"_t200")
 m=dict(d.execute("select id,map from map_AdamsE2_"+f))
 d.close()
 return m
for src,tgt,ev in [(M,S,{0:'',1:'1,1'}),(K,S,{0:'',1:'',13:'0,1',68:'8,2',204:'69,1',448:'163,1'}),
                   (M,K,{0:'0',1:'1'}),(D,M,{0:'',1:'0',13:'15',17:'8,2,1',192:'163,1,1'}),(A,S,{0:'',1:';'})]:
 m=maps(src,tgt)
 assert all(m[i]==v for i,v in ev.items()),(src,tgt,ev)
print("Checked five cell maps from CW210")
G=defaultdict(list); rows=defaultdict(list); rows49=defaultdict(list); chart={}; ind={}
def bit(t):return sum(1<<int(i) for i in t.split(',')) if t else 0
def span(v):
 a={0}
 for j in v: a |= {x^j for x in a}
 return a
def addrow(lst,k,a,b,l):
 lst[k].append((a,None if b in ('[NULL]',None) else b,int(l)))
for n,d in dbs.items():
 for k,s,i,mon in d.execute(f"select t-s,s,id,mon from {n}_AdamsE2_basis order by id"):
  G[n,k,s].append((i,mon))
 for k,s,a,b,l in d.execute(f"select t-s,s,base,diff,level from {n}_AdamsE2_ss order by id"):
  addrow(rows,(n,k,s),a,b,l)
 if n==A:continue
 base=arg.csv49/(n+"_AdamsE2_basis.csv")
 ss=arg.csv49/(n+"_AdamsE2_ss.csv")
 js=arg.dchart if n==D else arg.charts/(("LWX" if n==S else n)+".js")
 if n==S and not js.exists():js=arg.charts/"S0.js"
 print(n,'SHA256 basis/ss/chart',sha(base),sha(ss),sha(js))
 chart[n]=q=json.JSONDecoder().raw_decode(js.read_text(encoding='utf8').split(' = ',1)[1])[0]
 starts={}
 for b in q['bullets']:
  key=(n,round(b['x']),round(b['y']))
  assert starts.setdefault(key,b['i0'])==b['i0']
 with ss.open(encoding='utf16') as f:
  for r in csv.DictReader(f):
   key=n,int(r['stem']),int(r['s'])
   addrow(rows49,key,r['base'],r['diff'],r['level'])
 seen=set()
 with base.open(encoding='utf16') as f:
  for r in csv.DictReader(f):
   key=n,int(r['stem']),int(r['s'])
   j=int(r['index']); b=starts[key]+j
   assert r['mon']==G[key][j][1]==','.join(map(str,q['basis'][b])),(key,j)
   ind[n,b]=key,j,G[key][j][0],r['mon'],r['d2']
   assert b not in seen
   seen.add(b)
 assert len(seen)==len(q['basis'])==sum(len(v) for key,v in G.items() if key[0]==n)
 print(n,'ordered basis comparisons',len(seen),'bidegrees',len(starts))
assert len(ind)==66807
def cells(n,k,s):return [v for i,v in G[n,k,s]]
def check(n,b,k,f,j=0):
 key,index,sqlid,mon,v=ind[n,b]
 assert (key,index)==((n,k,f),j),(n,b,k,f,j,key,index)
 return sqlid
for a in [(K,3252,124,4),(K,3602,123,9),(K,3604,123,9,2),(K,451,60,8),
          (K,6364,144,10),(K,6636,143,13,1),(D,563,61,9),(D,564,61,9,1),
          (D,3385,125,5),(D,3479,125,6,2),(D,3794,124,10),(D,3801,124,10,7),
          (S,3964,142,8,2),(S,4161,141,11,4),(M,1076,94,5),(M,1059,94,4)]:
 print(a[0],a[1],'-> SQL',check(*a))
assert ind[K,6364][-1]=='5'
def ranked(q,n,k,f):
 a=q[n,k,f]
 assert len(a)==len(G[n,k,f]) and len(span(bit(x) for x,y,l in a))==2**len(a),(n,k,f)
 return a
def row(n,k,f,a,b,l,which=rows):
 assert (a,b,l) in ranked(which,n,k,f), (n,k,f,a,b,l,which[n,k,f])
def empty(n,k,fs):
 assert not any(cells(n,k,s) for s in fs),(n,k,fs)
def arrows(n,k,f,r,which=rows):
 # Assigned and potential inputs to (k,f) up to d_r. Earlier-hit rows have no outgoing image.
 out=[]
 for j in range(2,min(r,f)+1):
  for a,b,l in ranked(which,n,k+1,f-j):
   if l==10000-j and b: out.append((j,a,b))
   elif l>=10000-j and b is None:out.append((j,a,None))
 return sorted(out)
def survivor(n,k,f,denom):
 return [a for a,b,l in ranked(rows,n,k,f) if l>denom and not (l>9000 and b)]
# Sections 12 and 13. Changing the square homotopy and comparing attachments.
empty(S,33,[1])
empty(M,31,[0,2,4])
assert cells(M,31,1)==['18,1,0'] and cells(M,31,3)==['1,1,7,2,0']
assert not arrows(M,31,3,3)
empty(M,32,[0,1])
assert cells(M,63,1)==['69,1,0'] and not cells(M,63,2)
assert cells(M,2,1)==['1']
print("Sections 12 and 13 checked for S(33,1) vanishing, low Moore dimensions and no incoming arrow at (31,3)")
# Section 14
row(S,92,4,'0',None,9995)
assert cells(S,92,4)==['163,1'] and cells(S,91,9)[0]=='8,2,69,1'
assert not arrows(S,92,4,4) and not arrows(S,91,9,4)
row(S,91,10,'0','0',2)
assert len(cells(S,91,10))==1 and len(cells(S,91,11))==2
row(S,91,11,'1','1',2); row(S,91,11,'0','0',9998)
empty(M,123,[5,6,7]); empty(M,124,[4]);empty(M,60,[8])
row(M,123,8,'0,1','1',9996);row(M,123,8,'1','0,1',9997)
assert not arrows(M,122,12,3) and not arrows(M,122,11,2)
assert cells(K,124,4)==['448'] and cells(K,60,8)==['68']
assert cells(K,123,9)==['69,1,68','174,1,13','366,1,0']
row(K,124,4,'0',None,9996);row(K,123,9,'0',None,9992);row(K,123,9,'1','0',9998);row(K,123,9,'2',None,9987)
assert not arrows(K,123,9,4)
empty(K,125,range(3))
row(K,144,10,'0',None,9998);row(K,144,10,'0','5',9998,rows49)
assert arrows(K,143,13,4,rows49)==[(2,'1','0'),(4,'2',None)],arrows(K,143,13,4,rows49)
assert arrows(K,143,13,4)==[(2,'1','0'),(3,'0',None),(4,'2',None)],arrows(K,143,13,4)
row(K,144,9,'1,2',None,9992);row(K,143,13,'1',None,9000)
# The length-four test by the Moore extension of m9. Compare the two
# cell maps in both releases, including the bottom generators of N.
for target,expected in [(S,{2:'2,2'}),(K,{0:'0',1:'1'})]:
 projection=maps(M,target)
 with (arg.csv49/f'map_C2_to_{target}.csv').open(encoding='utf16') as f:
  assert projection=={int(r['id']):r['map'] for r in csv.DictReader(f)}
 assert all(projection[j]==w for j,w in expected.items())
empty(S,6,range(3,7));empty(M,7,range(3,7))
assert cells(M,7,2)==['2'] and cells(S,6,2)==['2,2']
assert cells(M,9,3)==['4','1,2,3,1,0']
for n,b,k,f,j in [(M,9,7,2,0),(M,13,9,3,0),(M,14,9,3,1),
                  (S,3963,142,8,1),(M,4395,144,9,2),(K,6200,144,9,2),
                  (M,5477,151,12,0),(M,5703,150,15,1),(M,5705,150,15,3)]:
 check(n,b,k,f,j)
assert len(cells(M,143,13))==4 and len(cells(K,143,13))==5
for j in range(4):
 check(M,4727+j,143,13,j)
 check(K,6636+j,143,13,j+1)
 assert cells(M,143,13)[j].endswith(',0')
assert ind[S,3963][3]=='566,1' and ind[M,4395][3]=='566,1,1'
for data in (rows49,rows):
 row(M,7,2,'0',None,9000,data)
 row(M,144,9,'2',None,9996,data)
 assert not arrows(M,143,13,3,data)
 assert not arrows(M,150,15,2,data)
 assert arrows(M,150,15,3,data)==[(3,'0','1')]
 row(M,151,12,'0','1',9997,data)
 row(M,150,15,'1','0',3,data)
print('Section 14: m9, the two cell maps, zero B3 in N(143,13) and B3=<[1]> in N(150,15) checked.')
if arg.compare_rev4:
 row(S,142,8,'2',None,9997,rows49);row(S,142,8,'2','4',9997)
 # Additional cross-check on the assigned sphere differential, still over CW210.
 cs=read("Csigma_AdamsSS_t200")
 for k,s in [(142,8),(141,11),(142,9)]:
  for i,mon in cs.execute("select id,mon from Csigma_AdamsE2_basis where t=? and s=? order by id",(k+s,s)):
   G['Csigma',k,s].append((i,mon))
  for a,b,l in cs.execute("select base,diff,level from Csigma_AdamsE2_ss where t=? and s=? order by id",(k+s,s)):
   addrow(rows,('Csigma',k,s),a,b,l)
 cs.close()
 assert cells('Csigma',142,8)[4]==cells(S,142,8)[2]+',0'
 for j in (0,2,4):
  assert cells('Csigma',141,11)[j+2]==cells(S,141,11)[j]+',0'
 assert arrows('Csigma',141,11,2)==[(2,'2','5')]
 row('Csigma',142,8,'4','6',9997)
 print("Csigma detects the assigned sphere d3 at (142,8) by naturality")
 row(S,142,8,'1',None,9997);row(S,141,11,'1','3',9998)
 assert arrows(S,141,11,2)==[(2,'1','3')]
 assert arrows(M,141,11,2)==[(2,'1','2,3')],arrows(M,141,11,2)
 row(M,142,8,'1','3',9997)
 row(S,78,10,'1',None,9000);row(S,78,12,'0','1',9998)
 row(S,141,12,'0','1',9998)
 row(M,81,11,'0',None,9000)
 assert cells(M,81,11) and len(cells(M,81,11))==len(cells(M,80,12))==1
 print("Optional earlier Section 14 checks for the sphere d3 and two-layer inputs.")

# Sections 15 and 16
assert cells(M,30,9)==['8,2,1'] and not arrows(M,30,9,3)
row(M,31,5,'0','0',9996)
assert cells(M,31,5)[0]=='15'
row(D,62,5,'0',None,9997);row(D,62,5,'3','0',9997)
assert len(cells(D,61,8))==1
assert cells(D,61,9)==['17','81,1,0']
row(D,61,9,'0,1',None,9994);row(D,61,9,'1','0,1',9998)
for s in (6,7):
 assert cells(D,62,s)==[f'0,{s-2},18,2,0'] and rows[D,62,s][0][2]==2
assert cells(D,62,8)==['8,1,9,1,1','83,1,0','82,1,0','0,6,18,2,0']
assert all(l<9998 for a,b,l in ranked(rows,D,62,8))
assert cells(D,125,5)==['192','340,1,0']
row(D,125,5,'0',None,9995);row(D,125,5,'1','4',9998)
assert cells(D,125,6)[:3]==['69,1,13','24,1,69,1,1','1,2,163,1,1']
assert cells(M,94,6)==['69,1,15','24,1,69,1,0','1,2,163,1,0']
assert [cells(D,124,10)[i] for i in (0,5,7)]==['69,1,17','1,1,366,1,0','0,2,367,1,0']
assert len(cells(D,125,6))==5
row(D,125,6,'2',None,9993)
assert not arrows(D,125,5,4)
expect=[(2,'0','2,5,6'),(2,'3','5,7'),(4,'0',None),(4,'1',None),(4,'3','3,6'),(4,'4','3,4,6,7')]
for q in [rows,rows49]:
 assert arrows(D,124,10,4,q)==expect,arrows(D,124,10,4,q)
b0=span(bit(y) for _,_,y in expect if y)
assert len(b0)==16 and not({1,128,129}&b0)
# Conditional step: geometrically proved [0,5,7] and two independent Z4 sources.
b1=span(list(b0)+[bit('0,5,7')])
assert len(b1)==32 and bit('0') in b1 and bit('7') not in b1
assert all(not ((x&bit('2,4,5,7')).bit_count()%2) for x in b1)
row(S,125,8,'1','2,4',9998)
assert cells(S,124,10)[2]=='1,1,366,1'
row(S,31,5,'0',None,9000)
print('Sections 15 and 16 give assigned rank 4 and rank 5 after adding [0,5,7]')
# Sections 17 and 18
empty(S,62,[0,1]); empty(M,62,[0,1])
assert cells(S,62,2)==['18,2'] and cells(M,62,2)==['18,2,0']
empty(M,49,[0,1,2,3,6]);empty(M,53,range(5));empty(M,109,range(5))
row(M,49,4,'0','0',9998);row(M,49,5,'0',None,9000)
assert len(cells(M,49,4))==len(cells(M,49,5))==1
assert cells(M,15,1)==['7,1,0']
assert cells(S,69,4)==['96,1'];row(S,69,4,'0',None,9000)
assert cells(S,70,6)==['2,1,92,1'] and not arrows(S,70,7,7)
assert cells(S,92,5)==['0,1,163,1'] and not arrows(S,92,6,6)
row(K,32,1,'0','0',9998);empty(K,31,[4])
assert cells(K,31,3)==['1,1,7,2,0']
row(K,101,5,'0',None,9997);row(K,101,5,'1','4',9997)
assert cells(K,101,5)[0]=='96,1,13' and len(cells(K,101,5))==2
assert arrows(K,100,8,2)==[(2,'0','1')]
assert cells(K,102,2)==['3,1,204'] and cells(K,109,3)==['3,2,204']
row(K,102,2,'0',None,9997);row(K,109,3,'0',None,9997)
# The same C2h5 and bottom map j_K as in Sections 12-14. The comparison
# over changes of T through d4 is proved geometrically in Section 13.
# These are raw chart basis indices, not plotted points or SS row numbers.
for b,k,s,j in [(76,32,1,0),(1676,102,2,0),(1797,101,5,0),(1798,101,5,1),
                (1914,100,8,4),(2154,110,2,0),(2155,109,3,0),(2224,109,4,0)]:
 check(K,b,k,s,j)
assert check(M,1613,108,6,1)==1660
assert check(K,2276,108,6,2)==2337
assert cells(M,108,6)[1]==cells(K,108,6)[2]=='1,1,7,1,163,1,0'
assert not arrows(K,101,5,2) and not arrows(K,109,3,2)
empty(K,109,range(3))
assert cells(K,109,4)==['3,2,69,1,13']
for data in (rows49,rows):
 row(K,110,2,'0','0',9998,data)
 row(K,109,4,'0','0',2,data)
 # The possible d3 is deliberately left open here. Section 18 proves
 # it zero, using d3^2 and the products checked below.
 assert arrows(K,108,6,6,data)==[(3,'0',None)]
print("Section 18: K2224 is a d2 boundary. Only d3 from K2155 can hit K2276.")
if arg.compare_rev4:
 empty(S,77,[0,1,2])
 assert cells(S,77,3)==['3,2,69,1'] and cells(S,77,5)==['8,1,69,1']
 assert not survivor(S,77,4,2)
 check(K,2272,109,5)
 assert cells(K,109,5)[0]=='8,1,204'
 print("Optional stem-77 check: three grades and the top-cell monomial of K2272.")
empty(M,46,range(4));assert len(cells(M,46,4))==1
empty(S,92,range(4)); empty(S,93,range(3))
assert all(not survivor(S,93,s,1) for s in [3,4]) and survivor(S,93,5,1)==['0']
assert cells(S,93,5)[0]=='1,1,163,1'
empty(M,94,range(4));empty(M,95,range(3))
assert cells(M,94,4)==['1,1,7,2,69,1,0'] and cells(M,94,5)==['163,1,1']
assert G[A,125,4]==[(3563,'1,1,7,2,69,1,1')] and not arrows(A,125,4,4)
row(A,125,4,'0',None,9000)
print('Checked Ext windows and optional C(theta4) calculation for Sections 17 and 18')
# Section 19
empty(S,125,range(5))
assert cells(S,124,10)[4]=='0,2,367,1'
assert not any(survivor(S,62,s,100) for s in (3,4,5))
assert arrows(S,124,10,5)==[(2,'1','2,4'),(4,'0','0,3'),(4,'1','0,1,3,4')]
if arg.compare_rev4:
 for s in range(6,10):
  assert not survivor(S,124,s,s-5)
 assert survivor(S,124,10,5)==['4']
 row(S,124,6,'0','2',9995)
 row(S,124,7,'1','2',9995)
 row(S,124,10,'3','1',9995)
 print('Revision 4: three outgoing sphere d5 rows in grades 6, 7 and 10 checked.')

# Check products by reducing a monomial against CW210 relations, independently
# of chart product edges. A term is (module generator, sorted sphere factors).
def mon(code):
 a=[int(i) for i in code.split(',') if i]
 g=a[-1] if len(a)%2 else None
 return g,tuple(u for u,v in zip(a[::2],a[1::2]) for _ in range(v))
rule={}
for n in [S,M,K,D]:
 dd=defaultdict(dict)
 for rel, in dbs[n].execute(f"select rel from {n}_AdamsE2_relations where t<=165"):
  if not rel: continue
  (u,x),*tail=[mon(v) for v in rel.split(';')]
  dd[u].setdefault(x,tail)
 rule[n]=dd
@lru_cache(None)
def norm(n,u,x):
 counts=list(Counter(x).items())
 for y in product(*(range(k+1) for _,k in counts)):
  sub=tuple(i for (i,k),r in zip(counts,y) for _ in range(r))
  tail=rule[n][u].get(sub)
  if tail is None:tail=rule[S][None].get(sub)
  if tail is None:continue
  rest=[i for (i,k),r in zip(counts,y) for _ in range(k-r)]
  answer=set()
  for v,p in tail:
   answer ^= norm(n,v if v is not None else u,tuple(sorted(rest+list(p))))
  return frozenset(answer)
 return frozenset({(u,x)})
count=0
def test(n,u,x,*expected):
 global count
 m=norm(n,u,tuple(sorted(x)))
 want={mon(ind[n,i][3]) for i in expected}
 assert m==want,(n,u,x,expected,m,want)
 count+=1
def mul(n,b,x,*expected):
 u,w=mon(ind[n,b][3])
 test(n,u,w+tuple(x),*expected)
def bottom(n,b,u,*expected):
 test(n,u,mon(ind[S,b][3])[1],*expected)
# Section 6. Recover the sphere target using the cofiber of eta.
# Only use the Ceta d5 and earlier sphere differentials in this calculation.
eta=read("Ceta_AdamsSS_t200")
def eta_basis(k,s):
 return [mon(x) for x, in eta.execute(
     "select mon from Ceta_AdamsE2_basis where t=? and s=? order by id",(k+s,s))]
source=eta_basis(129,10)
for j in (2,3,4):
 check(S,2880+j,127,10,j)
assert eta_basis(128,15)[2]==(0,mon(ind[S,3391][3])[1])
projection=maps("Ceta",S)
image=set()
for j in (0,2,3,5):
 u,factors=source[j]
 for code in filter(None,projection[u].split(';')):
  v,powers=mon(code)
  assert v is None
  image ^= norm(S,None,tuple(sorted(powers+factors)))
assert image=={mon(ind[S,b][3]) for b in (2882,2883,2884)}
eta.close()
check(S,3391,128,15,0)
check(S,3479,127,17,3)
row(S,128,15,'0','3',9998)
row(S,127,10,'3',None,9000)
assert len(cells(S,126,16))==3
for j,targets in enumerate([(3479,),(),()]):
 check(S,3323+j,126,16,j)
 mul(S,3323+j,[1],*targets)
assert arrows(S,126,16,5)==[(2,'2','2'),(3,'0','1')]
print("Section 6: Ceta projection, h1 action and sphere B5 checked")
# Section 9. The module generator 1 represents the permanent Moore class
# over eta. Its product kills the source and detects the proposed target.
assert ind[M,2][3]=='1'
check(S,4173,137,15,1)
check(S,4627,136,21,1)
check(M,4649,139,16,2)
check(M,5195,138,22,1)
bottom(M,4173,1,4649)
bottom(M,4627,1,5195)
row(M,140,14,'0','2',9998)
assert arrows(M,138,22,5)==[(2,'1','2')]
# Section 14. Phi(m2) is in the span of m13,m14. Both products by
# s3963 vanish, while multiplying the four bottom factors by m9
# picks out the first coordinate modulo B3.
bottom(M,3963,1,4395)
check(M,124,38,3)
mul(M,9,[18],124)  # h5 u obstructs extending Phi over K.
for b in (13,14):
 mul(M,b,[566])
for j in range(4):
 u,x=mon(ind[M,4727+j][3])
 assert u==0
 test(M,2,x,*([5705] if j==0 else []))
for i,result in [(4395,6200),(4727,6636),(4728,6637),(4729,6638),(4730,6639)]:
 u,x=mon(ind[M,i][3])
 assert u in (0,1)
 test(K,u,x,result)
print("Section 14: Phi kills m4395 on E2 and sends m4727,...,m4730 to m5705,0,0,0.")
if arg.compare_rev4:
 for i,result in [(3963,[4079]),(4157,[4325]),(4159,[4327]),(4160,[]),(4161,[])]:
  bottom(M,i,0,*result)
 for i,result in [(3964,[]),(4244,[4727]),(4245,[4729]),(4246,[]),(4247,[]),(919,[])]:
  bottom(M,i,1,*result)
 mul(S,919,[0]);mul(S,919,[69],4157)
 mul(M,912,[18,18]);mul(M,913,[69],4730)
mul(K,3252,[13]);mul(K,3602,[13],6635,6636);mul(K,3604,[13],6636)
mul(K,451,[69],3602)
test(S,None,[8,8,69],1221)
for u,w in [(1,[8,9]),(0,[82]),(0,[83]),(0,[0,0,0,0,0,0,18,18])]:
 test(D,u,w+[18,18])
test(D,17,[69],3794)
test(D,0,[69,81],3799,3801)
test(M,1,[8,8],114)
test(M,1,[163],1076)
test(S,None,[1,24])
test(S,None,[7,34])
test(S,None,[3,96])
test(S,None,[1,96],607)
test(S,None,[4,18,18],607)
test(S,None,[7,18])
test(S,None,[0,2,92],650)
test(S,None,[0,0,163],1164)
mul(M,226,[2],269)
mul(M,195,[18,18])
test(M,0,[1,69,43],1613)
test(M,0,[1,7,163],1613)
# Section 18: p' H_0, the two h_3 products and the image under j_K.
mul(K,76,[96],1797)
mul(K,1797,[3])
mul(K,1676,[3],2155)
u,x=mon(ind[M,1613][3])
assert u==0 and maps(M,K)[u]=='0'
test(K,0,x,2276)
print("Section 18: j_K sends m1613 to K2276, local basis [2] at (108,6).")
test(M,0,[1,7,7,69],1059)
test(S,None,[1,163],1162)
test(S,None,[1,366],2664)
test(S,None,[0,0,367],2666)
print(count,"products checked by CW210 relation reduction")
z.close()
for db in dbs.values():db.close()
