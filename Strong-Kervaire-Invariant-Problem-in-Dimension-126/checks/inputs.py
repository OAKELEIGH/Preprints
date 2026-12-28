"""Check finite Adams inputs with Python 3.11+. See README.md.
The TSV includes unused neighbors within the search regions.
"""
from collections import Counter,defaultdict
from pathlib import Path
import csv, argparse, io, re, sqlite3, hashlib, zipfile
if not __debug__: raise RuntimeError("Do not disable assertions")
p=argparse.ArgumentParser()
p.add_argument('db49',type=Path)
p.add_argument('db210',type=Path)
p.add_argument('--proofs49',type=Path)
p.add_argument('--proofs210',type=Path)
p.add_argument('--output',type=Path,default=Path('input-rows.tsv'))
p.add_argument('--compare-rev4',action='store_true',
               help='Also verify the earlier records for Sections 11, 14 and 19.')
opt=p.parse_args()
assert bool(opt.proofs49)==bool(opt.proofs210)
def win(i,j,s):return [(k,0,s) for k in range(i,j+1)]
regions={
'S0':win(0,8,7)+win(30,32,6)+win(60,65,10)+win(69,71,8)+win(74,75,20)
     +win(77,79,12)+win(91,97,14)+win(108,109,7)+win(122,128,30)
     +win(129,131,20)+win(136,137,21)+win(141,142,13)
     +[(9,5,5),(14,4,4),(20,4,4),(37,5,5),(44,4,4),(45,5,7),(48,6,6)],
'C2':win(0,3,5)+win(6,9,6)+win(30,32,9)+win(38,38,3)+win(46,46,5)+win(49,49,6)+win(52,53,6)
     +win(62,63,4)+win(80,81,12)+win(93,95,10)+win(108,109,6)
     +win(123,124,17)+win(125,128,20)+win(141,144,13)+win(150,151,15),
'Ceta':[(5,1,1),(6,2,2),(7,1,1)]+win(128,129,12)+[(133,11,11),(134,9,9)],
'Cnu':[(127,22,22),(128,19,19),(129,13,13),(128,15,15),(133,11,11),(134,8,9)],
'CW_eta_nu':[(133,11,12),(134,8,9)],
'C2h5':[(32,1,1),(31,3,4),(60,8,8),(101,5,5),(102,2,2),(109,3,3),
         (109,6,6),(123,9,9),(124,4,7),(125,0,2),(143,13,13),(144,9,11)],
'DC2h5':[(61,8,9),(62,5,8),(124,10,10),(125,5,8),(126,0,4)],
'Ctheta4':[(61,0,2),(125,4,4),(126,0,2)]}
def bits(x):
    if x in (None,'[NULL]'):return None
    return sum(1<<int(j) for j in x.split(',') if j)
def pivots(rows):
    piv={}
    for x in rows:
        while x:
            j=x.bit_length()
            if j not in piv:
                piv[j]=x
                break
            x^=piv[j]
    return piv
def contains(piv,x):
    while x:
        j=x.bit_length()
        if j not in piv:return False
        x^=piv[j]
    return True
def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def proof_rows(files,op):
    for file in files:
        part=int(re.search(r'part(\d+)',str(file))[1])
        with op(file) as g:
            code='utf16' if g.read(2)==b'\xff\xfe' else 'utf-8-sig'
            g.seek(0)
            for row in csv.reader(io.TextIOWrapper(g,encoding=code,errors='replace',newline='')):
                if len(row)<11 or row[1]!='0':continue
                n=row[3].split(' ')[-1]
                if n in regions:yield [part,row[0],row[2],n,*row[4:11]]
locators = {
 '49':{
     49418:'Cnu 129 13 2 1 5', 66719:'C2h5 144 10 2 0 5',
     67331:'DC2h5 125 8 2 0 2,5,6', 154545:'S0 126 21 4 1 3',
     202830:'C2 31 5 4 0 0', 2055867:'C2 151 12 3 0 1', 2088070:'S0 128 11 6 1 -',
     2151289:'DC2h5 125 6 6 2 -', 2346599:'S0 125 6 4 1 0,1,3,4',
     2346601:'S0 124 7 5 1 2', 2351712:'Cnu 134 8 3 0 5',
     2416974:'S0 128 11 6 0 -',
     2421922:'S0 125 6 4 0 0,3', 2603883:'S0 124 6 5 0 2',
     2608597:'Ceta 129 10 5 0,2,3,5 2', 2667663:'Cnu 128 15 6 2,5 -'},
 '210':{501473:'S0 137 15 5 1 -', 527337:'S0 137 15 6 1 -',
        8320721:'S0 137 13 8 0 -', 11537969:'Ceta 129 10 5 0,2,3,5 2',
        19041529:'S0 127 7 3 0,1 2', 19041537:'S0 142 8 3 2 4'}}
# Shared archive conclusions appear under different ids. The
# crossing flag describes the input Adams differential alone (LWX 6.1(4)).
syn_pairs = [
    (2608607,11603446,'S0 127 10 6 2,3,4 0','Ceta__S0',True),
    (2412337,11230808,'C2 128 5 4 0 2,3','RP3_4__RP1_2',False),
    (2411723,11230017,'S0 124 10 5 3,4 1','S0__S0_by_2',False),
    (2411648,11229864,'CW_eta_nu 134 8 4 1 1,6,7,8','S0__CW_eta_nu_by_sigma',False)]
if not opt.compare_rev4:
    del locators['210'][19041537]
    for uid in (2346601, 2603883):
        del locators['49'][uid]
    syn_pairs = [pair for pair in syn_pairs if pair[0] not in (2412337, 2411723)]
syn_info = {}
for a,b,entry,f,crossing in syn_pairs:
    for release,uid in [('49',a),('210',b)]:
        locators[release][uid]=entry
        syn_info[release,uid]=(f,crossing)
def index(rows,release):
    pending=locators[release].copy()
    log=defaultdict(list)
    for part,i,why,n,k,s,t,r,x,y,info in rows:
        if int(i) in pending:
            assert int(part)==(int(i)-1)//1000000+1
            assert pending.pop(int(i))==' '.join((n,k,s,r,x,y or '-')), (release,i)
            assert int(t)==int(k)+int(s)
            if (release,int(i)) in syn_info:
                f,crossing=syn_info[release,int(i)]
                flag='has crossing' if crossing else 'has no crossing'
                assert why=='Syn' and f'`{f}`' in info, (release,i,info)
                assert 'Adams differential '+flag in info, (release,i,info)
                print(release, f'{part}/{i}', why, f, flag)
            else:
                assert why in ('d2','N','D','G')
        if why not in ('d2','N','D','G','XY','XX','Syn','M') or not 2<=int(r)<=100:continue
        if not all(re.fullmatch(r'\d+(,\d+)*',v) for v in (x,y)):continue
        log[n,int(k),int(s),int(r)].append((bits(x),bits(y),f'{part}/{i}/{why}'))
    assert not pending,pending
    print(release, len(locators[release]), 'depth-zero records verified')
    return log
logs={'49':{},'210':{}}
if opt.proofs49:
    files=list(opt.proofs49.rglob('proofs-part*.csv'))
    assert len(files)==3
    assert [digest(path) for path in sorted(files)]==[
        'c1ff2f0f922e29e5aa1c98d5c9cf79931038637d8c0e4f6ba88fa31aafc6b8cf',
        '4e1afa9c66e6ce2ab98b48f15635ca84b9f599f74ae946888d8c40a0ce147bd0',
        '149d84c149c4f88046a5409bfdb99d85d7980f5cb077a2a432295d68feecdee4']
    logs['49']=index(proof_rows(sorted(files),lambda v:v.open('rb')),'49')
    assert digest(opt.proofs210)=='ac7f97ca724dbb6d504cdeb80c61168bf4293dafee3c84551c677b37425b7a90'
    with zipfile.ZipFile(opt.proofs210) as z:
        files=[f for f in z.namelist() if f.endswith('.csv')]
        assert len(files)==22
        logs['210']=index(proof_rows(files,z.open),'210')
assert digest(opt.db210)=='3992dbc36af96f8a6d63456b5c4a0014ba7e5b76987ed0debbc0f8b7d7f03647'
data=zipfile.ZipFile(opt.db210)
report, totals = [], Counter()
allss, allbasis = {}, {}
hash49 = {
    "C2": "87976dfa0101429e65d4064525176f3f755a969617f1366e6d6571aa79625b8e",
    "C2h5": "09ce104df05722024614b4909c84d35790f1d36fec8abc18576717608a6091b3",
    "Ceta": "ca0f379210e07d2908576c6e0ddb8889db9b17c8ef426a68b0831bb3f606b477",
    "Cnu": "e1274528151c3391f5e5f4de72f8428a68b5e145a07bb3cc946781efd9bfdbbe",
    "Ctheta4": "06dd759b3d36ed099ea66c54c89a10b0b6f0da2e838e625a6e85283cb1384cbe",
    "CW_eta_nu": "90348cf74380b68dca4c6bcac1ff372289ab1a2c5dd58ebd2ea3c0751f0497ae",
    "DC2h5": "293f98b1f559d8ef5b7dea5a757aeb28f2e64c85a8bbb43e98f424ea4bab91f2",
    "S0": "518a2ed86af6d4f7bcdc5db135ab6252bd50df34492ae208663aa1c140a820ed"
}
for n,windows in regions.items():
    f = n+'_AdamsSS_t'+('261' if n=='S0' else '200')+'.db'
    keys = sorted(set((k,s) for k,a,b in windows for s in range(a,b+1)))
    basis,d2 = defaultdict(list),defaultdict(list)
    for tag, raw in [('49',(opt.db49/f).read_bytes()), ('210',data.read('kervaire/'+f))]:
        if tag=='49':
            assert hashlib.sha256(raw).hexdigest()==hash49[n], f
        db = sqlite3.connect(':memory:')
        db.deserialize(raw)
        db.execute('pragma trusted_schema=off')
        db.execute('pragma query_only=on')
        rows = db.execute(f'select id,s,t,mon,repr from {n}_AdamsE2_basis order by id').fetchall()
        if tag=='49':
            first = rows
            for i,s,t,m,u in rows:
                basis[t-s,s].append((i,m))
            col='d2' if 'd2' in [a[1] for a in db.execute(f'pragma table_info({n}_AdamsE2_basis)')] else 'null'
            for s,t,y in db.execute(f'select s,t,{col} from {n}_AdamsE2_basis order by id'):
                d2[t-s,s].append(bits(y))
        else:
            assert first==rows, n
            print(n, len(rows),'matching basis records')
            totals['basis'] += len(rows)
        ss = defaultdict(list)
        for i,s,t,x,y,l in db.execute(f'select id,s,t,base,diff,level from {n}_AdamsE2_ss order by id'):
            ss[t-s,s].append((i,x,y,l))
        db.close()
        allss[tag,n] = ss
        allbasis[n] = basis
        def incoming(k,s,r):
            return pivots(bits(x) for _,x,y,l in ss[k,s] if l<=r)
        def cycles(k,s,r):
            return pivots(bits(x) for _,x,y,l in ss[k,s] if l<10000-r)
        for k,s in keys:
            coords = ss[k,s]
            dim = len(basis[k,s])
            assert dim==len(coords)==len(pivots(bits(x) for _,x,y,l in coords)), (tag,n,k,s)
            totals['spaces'] += 1
            if not coords:
                report.append((tag,n,k,s,0,'','','','','empty','',''))
                continue
            for i,x,y,l in coords:
                a,b = bits(x), bits(y)
                assert 0 < a < (1<<dim)
                ids=','.join(str(basis[k,s][int(j)][0]) for j in x.split(','))
                ref, detail = '', ''
                if l==9000:
                    kind='cycle'
                elif l<5000:
                    kind='in' if b else 'in-bound'
                elif not b:
                    kind='open'
                else:
                    kind='out'
                    r=10000-l
                    assert 2<=r and b < (1<<len(basis[k-1,s+r]))
                    prev=incoming(k-1,s+r,r-1)
                    assert contains(incoming(k-1,s+r,r),b) and not contains(prev,b), (tag,n,k,s,x,y,l)
                    kept=cycles(k,s,r)
                    for a1,b1,where in logs[tag].get((n,k,s,r),[]):
                        if a==a1 and contains(prev,b^b1):
                            ref=where
                            break
                        if not ref and contains(kept,a^a1) and contains(prev,b^b1):
                            ref='mod/'+where
                    if r==2:
                        values = [d2[k,s][int(j)] for j in x.split(',')]
                        if None not in values:
                            image=0
                            for v in values:
                                image ^= v
                            assert image==b,(n,k,s,x,y,'secondary')
                            detail='CW49 basis.d2'
                report.append((tag,n,k,s,dim,i,ids,x,l,kind,y if y is not None else '?',ref or detail))
                totals[kind]+=1
                if kind=='out':
                    totals['log' if ref else ('basis.d2' if detail else 'table')]+=1
data.close()
assert totals['basis']==128679

# Match local coordinates in the SS table, with no use of chart indices.
def row(n,k,s,x,level,y=None,version='49'):
    got=[(l,b) for _,a,b,l in allss[version,n][k,s] if a==x]
    assert got==[(level,y)], (n,k,s,x,got)
def dims(n,k,b,expected):
    assert [len(allbasis[n][k,s]) for s in range(b,b+len(expected))]==expected
def boundary(n,k,s,r):
    return pivots(bits(x) for _,x,y,l in allss['49',n][k,s] if l<=r)

dims('C2',31,0,[0,1,0,1,0])
dims('C2',32,0,[0,0])
dims('S0',125,0,[0]*5)
row('Cnu',128,15,'2',9000)
row('Cnu',129,13,'5',9998,'5')
row('Cnu',128,19,'0',9997,'0')
row('Cnu',127,22,'1',9998,'3')
row('Cnu',127,22,'2',9997,'2')
dims('Cnu',127,22,[3])
if opt.compare_rev4:
    row('C2',128,5,'0',9996,'2,3')
assert allbasis['Cnu'][128,15][2][0]==4906
row('S0',126,21,'0',9996)  # The extra d4 is taken from the paper.
row('S0',126,21,'1',9996,'3')
for e in (0,1):
    assert len(pivots([8,7+8*e]))==2
for tag in ('49','210'):
    row('Ceta',129,10,'0,2,3,5',9995,'2',tag)
    # The extra coordinate in the archived d6 source is a cycle.
    row('S0',127,10,'3',9000,None,tag)
    row('S0',127,10,'2,4',9994,'0',tag)
    if opt.compare_rev4:
        row('S0',124,10,'4',9000,None,tag)
        row('S0',124,10,'3',9995,'1',tag)
for j in '01':
    row('S0',128,11,j,9993)
row('Ceta',134,9,'0',9998,'2')
row('Cnu',134,8,'0',9997,'5')
row('CW_eta_nu',134,8,'1',9996,'1,6,7,8')
row('S0',127,7,'0,1',9997)
row('S0',127,7,'0,1',9997,'2','210')  # Comparison only
row('Ceta',128,11,'6',3,'0')
for j,r in [('1,5',2),('8',2),('3',2),('5',3),('6',5)]:
    assert contains(boundary('Ceta',128,12,r),bits(j))
assert len(boundary('Ceta',128,12,5))==5
row('C2h5',144,10,'0',9998,'5')
row('C2h5',144,10,'0',9998,None,'210')
if opt.compare_rev4:
    row('S0',142,8,'2',9997)
    row('S0',142,8,'2',9997,'4','210')
for tag in ('49','210'):
    row('C2',151,12,'0',9997,'1',tag)
    row('C2',150,15,'1',3,'0',tag)
row('C2',31,5,'0',9996,'0')
for tag in ('49','210'):
    row('C2h5',124,4,'0',9996,None,tag)
    row('DC2h5',125,5,'0',9995,None,tag)
for k,s,offset in [(124,10,3),(125,6,3),(125,7,0),(125,8,2),(126,2,0),(126,3,0),(126,4,1)]:
    for j,(_,mon) in enumerate(allbasis['S0'][k,s]):
        assert allbasis['DC2h5'][k,s][j+offset][1]==mon+',0'
row('DC2h5',125,6,'2',9993)
row('DC2h5',125,8,'0',9998,'2,5,6')
row('S0',125,8,'1',9998,'2,4')
row('S0',125,6,'0',9996,'0,3')
row('S0',125,6,'1',9996,'0,1,3,4')
directions = [bits(v) for v in ('2,5,6','5,7','3,6','3,4,6,7')]
assert len(pivots(directions))==len(boundary('DC2h5',124,10,4))==4
assert all(contains(boundary('DC2h5',124,10,4),v) for v in directions)
# Add the geometric boundary proved in Section 15, separately.
directions.append(bits('0,5,7'))
assert len(pivots(directions))==5 and contains(pivots(directions),1)
assert all((v & bits('2,4,5,7')).bit_count()%2==0 for v in directions)
assert not contains(pivots(directions),bits('7'))
assert len(boundary('S0',124,10,5))==3
assert not contains(boundary('S0',124,10,5),bits('4'))
print("Named input checks passed")
print(totals)
with opt.output.open('w',encoding='utf8',newline='') as h:
    w=csv.writer(h,delimiter='\t',lineterminator='\n')
    w.writerow('release spectrum stem filtration dim ss_id basis_ids local_base level type diff locator'.split())
    w.writerows(report)
