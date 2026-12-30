exec(open('gap.py').read().split("m=int(sys.argv[1])")[0])
L=legs(2)
for idx in range(0,len(L),2):
    desc,O,lab=L[idx]; N=len(O); hits=[]
    for xi,xj in itertools.combinations(range(3),2):
        for yi in range(N):
            if yi==xi: continue
            for yj in range(N):
                if yj==xj or yj==yi: continue
                M=invol(O[xi],O[yi],O[xj],O[yj])
                if M is None or any(same(M,X) for X in G): continue
                if overlap(M,O)==N and not any(same(M,H) for H in hits): hits.append(M)
    if hits:
        print(idx,desc,len(hits)); 
        for H in hits: 
            Hn=normM(H); print(np.round(Hn,4).tolist(), 'fixed pts', np.round(np.roots([Hn[1,0],Hn[1,1]-Hn[0,0],-Hn[0,1]]),4))
        print('O sample', [np.round(toc(v),4) for v in O[:8]])
        break
