# .err を分類し、失敗点を実際の座標 (s,t,c1,c2,c3) に直して一覧にする
import sys,glob,re,os,collections
from fractions import Fraction as Fr
OUT=sys.argv[1]
rows=[]; cls=collections.Counter(); per=collections.defaultdict(collections.Counter)
for f in sorted(glob.glob(OUT+'/c_g*.err')):
    n=os.path.basename(f)[2:-4]; g=n[1:5]; t=open(f).read(); r=[int(c) for c in n[-5:]]
    if 'too deep' in t:
        c='toodeep'; rows.append((n,c,'','','','')); 
    else:
        m=re.search(r'st (\d+) mv (\S+) X ([^\n]*)',t); st=m.group(1); X=[Fr(x) for x in m.group(3).split()]
        d=int(re.search(r'BAD leaf depth (\d+)',t).group(1))
        integ=all(x.denominator==1 for x in X)
        c=('int' if integ else 'frac')+('_unb' if st=='2' else '')+('_deep' if d>=150 else '_shallow')
        sig=2*X[0]+r[0]; tau=2*X[1]+r[1]; cc=[2*X[2+i]+r[2+i] for i in range(3)]
        p=[2*sig,2*tau]+cc
        rows.append((n,c,str(d),m.group(2),' '.join(map(str,X)),' '.join(map(str,p))))
    cls[c]+=1; per[g][c]+=1
with open('failpoints.tsv','w') as fo:
    fo.write('name\tclass\tdepth\tmv\tX(格子変数)\t点(s t c1 c2 c3)\n')
    for r in rows: fo.write('\t'.join(r)+'\n')
print(dict(cls))
for g in sorted(per): print(g,dict(per[g]))
