import pickle,sys
exec(open('fork_mm_deg2/filled.py').read().split("if __name__")[0])
sh,ex=pickle.load(open('out_row34_4.log.shapes.pkl','rb'))
for k in sorted(sh):
    if 'sh:Z:Z' not in k: continue
    c=ex[k]; S,z,order,parent,dirs=build(c)
    if len(dirs[z])<3: continue
    nonlp=0
    for g in dirs[z]:
        if not any(S[q][0]=='sh' and S[q][2]==(1,1) and S[q][3]<=2 for q in g): nonlp+=1
    print('degz',len(dirs[z]),'dirs-not-reaching-LP',nonlp,'NinV4' if nonlp<=2 else 'NO-V4',sh[k],k)
