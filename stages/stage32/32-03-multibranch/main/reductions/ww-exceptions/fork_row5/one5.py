import pickle,sys,os
exec(open('filled5.py').read().split("if __name__=='__main__':")[0])
f=sys.argv[1]; key=sys.argv[2]
sh,ex=pickle.load(open(f+'.shapes.pkl','rb'))
for k in sh:
    if key in k:
        c=ex[k]; print(k); print(c)
        b=analyze(c,'row5',detail=True); print(b)
