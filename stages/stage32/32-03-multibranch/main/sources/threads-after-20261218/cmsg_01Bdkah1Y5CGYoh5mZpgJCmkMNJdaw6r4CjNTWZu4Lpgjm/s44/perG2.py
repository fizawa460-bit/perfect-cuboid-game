import random,sys
exec(open('perG.py').read().split("rng=random.Random")[0])
rng=random.Random(int(sys.argv[1])); T=int(sys.argv[2]); want=int(sys.argv[3]); Lmax=int(sys.argv[4])
bad=0;tested=0;cases=0;nz=0;minratio=9
while tested<want:
    G=gen(T,rng)
    if G is None or G['face_of'][G['L1']]==G['face_of'][G['L2']]: continue
    tested+=1; F=len(G['faces'])
    for _ in range(10):
        Ls=[rng.randint(1,Lmax) for _ in range(F)]
        if sum(Ls)%2==0: Ls[0]+=1
        A,D=counts(G,Ls); cases+=1
        if A: nz+=1; minratio=min(minratio,D/A)
        if A>D: bad+=1; print("FAIL",Ls,A,D,G['alpha'])
print("T",T,"skeletons",tested,"cases",cases,"A>0",nz,"min D/A",minratio,"bad",bad)
