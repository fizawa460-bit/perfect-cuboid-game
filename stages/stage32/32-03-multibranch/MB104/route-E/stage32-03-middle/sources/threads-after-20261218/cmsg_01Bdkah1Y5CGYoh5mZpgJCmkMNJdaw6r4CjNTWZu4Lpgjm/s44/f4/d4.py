import sys,subprocess
S=int(sys.argv[1]);c=sys.argv[2:]
out=subprocess.run(['./latc','sk3.txt',str(S)]+c,capture_output=True,text=True).stdout
M={}
for l in out.split('\n'):
    if l: s,t,v=map(int,l.split()); M[(s,t)]=v
g=lambda s,t:M.get((s,t),0)
for t in range(0,S-2,2):
    print(t,' '.join('%5d'%(g(s+1,t+1)-g(s,t)) for s in range(0,S-2,2)))
