import sys,realenum as R
store=[];orig=R.canon
def c2(g):
    k=orig(g)
    if k is not None: store.append(k)
    return k
R.canon=c2
n,a=int(sys.argv[1]),int(sys.argv[2]);R.enum(n,a)
import pickle;pickle.dump(sorted(set(store)),open('real_%d_%d.pkl'%(n,a),'wb'))
print(len(set(store)))
