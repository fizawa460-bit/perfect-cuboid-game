from mychain import *
import sys
for r in (0.78,0.79,0.80):
    print("rfh",r,run("C''",FH=True,FD=True,Ct=True,rfh=r))
print("h=.001",run("C''",FH=True,FD=True,Ct=True,h=0.001))
for m in ({'fw':0},{'LF':0},{'b1':0},{'b2':0},{'Nlow':0}):
    print(m,run("C''",FH=True,FD=True,Ct=True,mul=m))
# FD coefficient per row
for row,(cst,tc,wC,wE,rg) in ROWS.items():
    wf=max(0.5,wE); print(row,"wf/a_s(0.80)=%.4f  3/2pi=%.4f"%(wf/A_s(0.80),1.5/pi))
print("a_s(0.80)=%.6f a_s(0.8029)=%.6f"%(A_s(0.80),A_s(0.8029)))
