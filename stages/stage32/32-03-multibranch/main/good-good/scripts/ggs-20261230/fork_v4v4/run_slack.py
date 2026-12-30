import sys,pickle
exec(open('invfilter.py').read().split("\nif __name__=='__main__'")[0])
m=int(sys.argv[1]); s=int(sys.argv[2])
L,res=run(m,slack=s)
pickle.dump(res,open('inv_m%d_s%d.pkl'%(m,s),'wb'))
exec(open('classify.py').read().split("m=int(sys.argv[1])")[0].split("\n",2)[2])
tot=0;out=0
for idx,desc,found in res:
    for M in found:
        tot+=1
        if not any(same(M,X) for X in G): out+=1
print('m',m,'slack',s,'legs with extra',len(res),'involutions',tot,'outside octahedral',out)
