import pickle,sys
exec(open('fork_mm_deg2/filled.py').read().split("if __name__")[0])
f,row,key=sys.argv[1],sys.argv[2],sys.argv[3]
sh,ex=pickle.load(open(f+'.shapes.pkl','rb'))
for k in sh:
    if k.startswith(key):
        b=analyze(ex[k],row); print(-b[0],b[1:],k)
