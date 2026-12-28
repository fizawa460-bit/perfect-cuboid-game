import subprocess,itertools,sys
from collections import defaultdict
pre,K,CM,SM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
res={'loop':[0,0],'noloop':[0,0]}; ex=[]
for c in itertools.combinations_with_replacement(range(1,CM+1),K):
    Ps={}
    for cls in ('loop','noloop'):
        o=subprocess.run(['./ccount2',f'{pre}_{cls}.txt',str(K),str(SM)]+list(map(str,c)),capture_output=True,text=True).stdout.split()
        C=defaultdict(int)
        for i in range(0,len(o),3): C[(int(o[i]),int(o[i+1]))]=int(o[i+2])
        for s in range(1,SM+1,2):
            for t in range(1,SM+1,2):
                P=sum((-1)**j*C[(s-j,t-j)] for j in range(min(s,t)+1)); Ps[(cls,s,t)]=P
                res[cls][0]+=1; res[cls][1]+=P<0
    for s in range(1,SM+1,2):
        for t in range(1,SM+1,2):
            if Ps[("loop",s,t)]<0: ex.append((c,s,t,Ps[('loop',s,t)],Ps[('noloop',s,t)]))
print(res); print(ex)
