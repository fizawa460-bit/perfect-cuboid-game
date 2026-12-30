import pickle,sys,os
exec(open('filled2.py').read().split("if __name__")[0])
f,row,idx=sys.argv[1],sys.argv[2],sys.argv[3]
sh,ex=pickle.load(open(f+'.shapes.pkl','rb'))
for k in sh:
    if k.startswith('sh:Z:Z#%s '%idx):
        b=analyze(ex[k],row,detail=True); print(-b[0],b[1:4]); print(b[4]); print(b[5])
