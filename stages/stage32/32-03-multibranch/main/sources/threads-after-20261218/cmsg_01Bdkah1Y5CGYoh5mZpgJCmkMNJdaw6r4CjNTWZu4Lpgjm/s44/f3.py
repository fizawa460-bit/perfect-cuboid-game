import pickle
def C3(s,t,c):
    if s<1 or t<1 or (s-t)%2: return 0
    v=0
    if s+t<=2*c-2: v+=c
    if s+t>=2*c+2 and abs(s-t)<=2*c-2: v+=2*c
    if abs(s-t)==2*c: v+=c*(min(s,t)-1)
    if abs(s-t)>=2*c+2: v+=2*c
    return v
if __name__=="__main__":
    C,data=pickle.load(open('grid13.pkl','rb'))
    n=bad=0
    for (r,s,t),v in C.items():
        if len(r)==1:
            n+=1
            if C3(s,t,r[0])!=v: bad+=1; print('mismatch',r,s,t,v,C3(s,t,r[0]))
    print('f=3 grid points',n,'mismatch',bad)
