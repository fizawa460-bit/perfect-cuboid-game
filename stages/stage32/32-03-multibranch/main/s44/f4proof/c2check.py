import subprocess
def grid(c,S):
    out=subprocess.run(['./latc','sk3.txt',str(S)]+[str(x) for x in c],capture_output=True,text=True).stdout
    M={}
    for l in out.split('\n'):
        if l: s,t,v=map(int,l.split()); M[(s,t)]=v
    return M
S=70; worst=0; fails=0; offwall=0; asym=0
for c1 in range(1,16):
  for c2 in range(c1,16):
    M=grid((c1,c2),S+2); g=lambda s,t:M.get((s,t),0)
    D=lambda s,t:g(s+1,t+1)-g(s,t)
    K=[2*(c2-c1)-2,2*(c1+c2)-2]
    for s in range(0,S-1,2):
      for t in range(0,S-1,2):
        if D(s,t)!=D(t,s): asym+=1
        if D(s,t)<0 and (s+t not in K or s==0 or t==0): offwall+=1
    for s in range(0,S-1,2):
        need=sum(max(0,-D(s,k-s)) for k in K if 0<k-s<=s)
        if need>0:
            r=need/D(s,0); worst=max(worst,r)
            if need>D(s,0): fails+=1; print("FAIL",c1,c2,s,need,D(s,0))
print("offwall",offwall,"asym",asym,"fails",fails,"worst ratio",round(worst,3))
