import subprocess
def grid(c,S):
    out=subprocess.run(['./latc','sk3.txt',str(S)]+[str(x) for x in c],capture_output=True,text=True).stdout
    M={}
    for l in out.split('\n'):
        if l: s,t,v=map(int,l.split()); M[(s,t)]=v
    return M
S=50
worst_off=0; wall={}
for c1 in range(1,11):
  for c2 in range(c1,11):
    M=grid((c1,c2),S+2); g=lambda s,t:M.get((s,t),0)
    for s in range(0,S,2):
      for t in range(0,S,2):
        d=(g(s+1,t+1)-g(s,t))
        if d<0:
          K=s+t+2
          if K in (2*(c2-c1),2*(c1+c2)): wall.setdefault((c1,c2,K),[]).append((s,t,d//384))
          else: print("OFFWALL",c1,c2,s,t,d)
for k,v in sorted(wall.items()): print(k,v)
