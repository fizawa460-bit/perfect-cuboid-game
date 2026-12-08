# build full G-closed (octahedral) cover sets F_n, n=2..5; cache to all_n.pkl
import sys,os,pickle,time
D=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../slack0'))
NUM=D+'/numeric-upto5-20261118'; sys.path.insert(0,NUM)
n=int(sys.argv[1])
os.chdir(D+f'/rigorous-upto5-20261118/inputs/data{n}' if n>2 else NUM)
import allcovers
t=time.time()
reps,allc=allcovers.full(n)
out=os.path.dirname(os.path.abspath(__file__))+f'/all_{n}.pkl'
pickle.dump([(c[0],c[1],c[2]) for c in allc],open(out,'wb'))
print(n,len(reps),len(allc),time.time()-t)
