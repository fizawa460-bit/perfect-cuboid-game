import subprocess,random,sys
random.seed(int(sys.argv[1])); NC=int(sys.argv[2])
def walls(c):
    a,b,d=c; return sorted(set(2*(x*a+y*b+z*d)-2 for x in (1,-1) for y in (1,-1) for z in (1,-1)))
worst=None; fails=0; tot=0
for _ in range(NC):
    c=tuple(sorted(random.randint(1,int(sys.argv[3])) for _ in range(3)))
    W=[h for h in walls(c) if h>=4]
    S=max(W)+4
    pts=set()
    for s in range(0,S+1,2):
        pts.add((s,0)); pts.add((0,s))
        for h in W:
            t=h-s
            if t>=2 and s>=2: pts.add((s,t))
    inp='\n'.join(f"{s} {t} {c[0]} {c[1]} {c[2]}" for s,t in pts)
    out=subprocess.run(['/home/user/s44/fast/fev','/home/user/s44/fast/ev.txt'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
    V={}
    for l in out:
        a,b=l.split(' :'); x=tuple(map(int,a.split())); V[(x[0],x[1])]=sum(int(t.split(':')[1]) for t in b.split())
    acc={}
    for (x,y),v in V.items():
        if x==0 or y==0: acc[(x,y)]=acc.get((x,y),0)+v
    for (x,y),v in V.items():
        if x>=2 and y>=2:
            q=(x,0) if y<=x else (0,y)
            acc[q]=acc.get(q,0)+min(0,v)
    for q,a in acc.items():
        tot+=1
        if a<0: fails+=1; print('FAIL',c,q,a,V[q])
print('checked',tot,'fails',fails)
