# rows 3/4 MM shapes where N in V4 is not available: N-free check.
# (H''): shared side P with e1!=e2 needs >= FP=|c1-c2| Omega labels inside its disk, c_j=2e_j+4-[m_j=1], minimized over m_j in 1..e_j.
# Unshared leaf side (hull deg 1) of leg j carries all 3 failures {u or w, h1, h2} of leg j (deficit 4-1=3); then only the other leg's single
# non-h failure is available elsewhere (h1,h2 are common points sitting at that leaf).
import pickle,sys,itertools
exec(open('filled2.py').read().split("if __name__")[0])
sh,ex=pickle.load(open(sys.argv[1]+'.shapes.pkl','rb'))
for k in sorted(sh):
    if not k.startswith('sh:Z:Z'): continue
    c=ex[k]; S,z,order,parent,dirs=build(c)
    if len(dirs[z])<3: continue
    nonlp=sum(1 for g in dirs[z] if not any(S[q][0]=='sh' and S[q][2]==(1,1) and S[q][3]<=2 for q in g))
    if nonlp<=2: continue
    leafu=[P for P in range(len(S)) if S[P][0] in ('u1','u2') and S[P][3]==1]
    fp=0
    for P in range(len(S)):
        t,nm,e,d=S[P]
        if t!='sh' or 'Z' in nm or e[0]==e[1]: continue
        fp+=max(0,2*abs(e[0]-e[1])-1)
    avail = 1 if leafu else 6
    print('CLOSED' if fp>avail else 'OPEN', 'FPsum=%d avail=%d leafu=%d'%(fp,avail,len(leafu)), k[:170])
