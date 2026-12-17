import pickle
from fractions import Fraction as Fr
M=200; X=4*M+3
c3=pickle.load(open('theirs/pred_(3,)_%d.pkl'%M,'rb')); c2=pickle.load(open('theirs/pred_(2,)_%d.pkl'%M,'rb'))
def chi(n): return 0 if n%2==0 else (1 if n%4==1 else -1)
def s(d): return sum(chi(d//e)*e*e for e in range(1,d+1) if d%e==0)
def sig(n): return sum(e for e in range(1,n+1) if n%e==0)
ok3=all(c3[j]==Fr((4*j+3)*s(4*j+3),8) for j in range(M+1))
ok2=all(c2[j]==Fr((2*j+1)*sig(2*j+1)) for j in range(M+1))
print("Engel7.14 eta=(3): pred = d s(d)/8 for d<=%d:"%X,ok3)
print("Engel7.14 eta=(2): pred = n sigma1(n), n=2j+1<=%d:"%(2*M+1),ok2)
