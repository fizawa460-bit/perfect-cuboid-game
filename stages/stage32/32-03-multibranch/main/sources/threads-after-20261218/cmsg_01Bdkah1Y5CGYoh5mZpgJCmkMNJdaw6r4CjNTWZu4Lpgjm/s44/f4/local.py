import sys,itertools
from anti import grid
sk=sys.argv[1];S=int(sys.argv[2]);k=int(sys.argv[3]);cmax=int(sys.argv[4])
worst={1:0,2:0,3:0,'seg':0}
for c in itertools.combinations_with_replacement(range(1,cmax+1),k):
    M=grid(sk,S,c);g=lambda s,t:M.get((s,t),0)
    H=lambda s,t:g(s,t)-g(s-1,t-1) if s>=1 and t>=1 else 0
    for w in range(-(S-2),S-1,2):
        s,t=(max(0,w)+1,max(0,-w)+1); seg=0
        while s<=S-1 and t<=S-1:
            h=H(s,t)
            if h<0:
                for m in (1,2,3):
                    pre=sum(H(s-2*i,t-2*i) for i in range(1,m+1))
                    r=-h/pre if pre>0 else 99
                    worst[m]=max(worst[m],r)
                r=-h/seg if seg>0 else 99
                worst['seg']=max(worst['seg'],r); seg=0
            else: seg+=h
            s+=2;t+=2
print(sk,S,cmax,'worst |dip|/(sum of previous m odd H):',{k:round(v,3) for k,v in worst.items()})
