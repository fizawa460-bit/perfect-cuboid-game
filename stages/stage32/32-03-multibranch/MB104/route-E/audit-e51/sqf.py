import sys,re,subprocess
t=open(sys.argv[1]).read()
p=int(re.search(r'\[0, \[(\d+),',t).group(1))
m=re.search(r'\[1,\s*\[\[(\d+),\s*\[([^\]]*)\]',t,re.S)
d=int(m.group(1)); co=[c.strip() for c in m.group(2).split(',')]
pol="+".join(f"({c})*x^{i}" for i,c in enumerate(co))
gp=f"f=Mod(1,{p})*({pol}); print([poldegree(f),poldegree(gcd(f,deriv(f)))]);"
print(sys.argv[1],"p",p,"dim",d,subprocess.run(['gp','-q'],input=gp,capture_output=True,text=True).stdout.strip())
