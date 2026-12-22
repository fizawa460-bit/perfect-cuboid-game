import json
mats=json.load(open('/tmp/q21/mats.json'))
P=998244353
with open('/tmp/q21/charpoly2.gp','w') as f:
    f.write('default(parisize,500000000);\n')
    f.write('p=%d;\n'%P)
    for name,key in [('matA','a0'),('matB','b0')]:
        cols=mats[key]; n=len(cols)
        f.write('%s=matrix(%d,%d);\n'%(name,n,n))
        entries=[]
        for j,col in enumerate(cols):
            for i,v in enumerate(col):
                if v: entries.append((i+1,j+1,v))
        print(name,'nonzero',len(entries))
        # assign in chunks via vector of triples
        for k in range(0,len(entries),200):
            chunk=entries[k:k+200]
            f.write('v=['+';'.join('%d,%d,%d'%e for e in chunk)+'];\n')
            f.write('for(i=1,matsize(v)[1], %s[v[i,1],v[i,2]]=Mod(v[i,3],p));\n'%name)
    f.write('print("det matA !=0: ",matdet(matA)!=0);\n')
    f.write('matR=matB*matA^-1;\n')
    f.write('cp=charpoly(matR);\n')
    f.write('print("charpoly r deg=",poldegree(cp));\n')
    f.write('fc=factor(cp);\n')
    f.write('print("factor charpoly r degrees: ",apply(x->poldegree(x),fc[,1]));\n')
    f.write('print("factor charpoly r exps: ",fc[,2]);\n')
    f.write('cpa=charpoly(matA);\n')
    f.write('print("charpoly a0 deg=",poldegree(cpa));\n')
    f.write('fca=factor(cpa);\n')
    f.write('print("factor charpoly a0 degrees: ",apply(x->poldegree(x),fca[,1]));\n')
    f.write('print("factor charpoly a0 exps: ",fca[,2]);\n')
    f.write('quit;\n')
print('written')
