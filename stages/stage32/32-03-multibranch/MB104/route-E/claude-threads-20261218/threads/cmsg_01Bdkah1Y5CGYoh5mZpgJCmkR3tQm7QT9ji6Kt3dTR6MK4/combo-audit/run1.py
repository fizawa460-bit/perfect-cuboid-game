import sys; sys.path.insert(0,'.')
from mine import *
from multiprocessing import Pool
print("W(Rc-0.015)=%.10f  RC=%.12f rmax(pi/8)=%.12f"%(W(0.015),RC,rmax(pi/8)))
for rg in (1.0,1.02,1.2): print("rg",rg,"face %.5f lens %.5f edge %.5f"%(2*asinh(sin(pi/3)*sinh(rg-RC)),asinh(sin(pi/8)*sinh(rg)),2*(rg-ELL/2)))
J=[("base Y",dict(row="C''",floor='Y',rg=None,Y0=False,ode=False,Wk=False)),
   ("c only",dict(row="C''",floor='Y',rg=None,Y0=True,ode=True,Wk=True)),
   ("a FG",dict(row="C''",floor='FG',rg=None,Y0=False,ode=False,Wk=False)),
   ("b G(no Y')",dict(row="C''",floor='Y',rg=1.2,Y0=False,ode=False,Wk=False)),
   ("a+b",dict(row="C''",floor='FG',rg=1.2,Y0=False,ode=False,Wk=False)),
   ("a+c",dict(row="C''",floor='FG',rg=None,Y0=True,ode=True,Wk=True)),
   ("a+b+c C''",dict(row="C''",floor='FG',rg=1.2,Y0=True,ode=True,Wk=True)),
   ("a+b+c Knear rg1.02",dict(row="K_near",floor='FG',rg=1.02,Y0=True,ode=True,Wk=True)),
   ("a+b+c Knear rg1.00",dict(row="K_near",floor='FG',rg=1.00,Y0=True,ode=True,Wk=True)),
   ("a+c Knear rg=None",dict(row="K_near",floor='FG',rg=None,Y0=True,ode=True,Wk=True)),
   ("a+b+c C'",dict(row="C'",floor='FG',rg=1.2,Y0=True,ode=True,Wk=True)),
   ("a+b+c cone6",dict(row="cone6",floor='FG',rg=1.2,Y0=True,ode=True,Wk=True)),
   ("a+b+c C'' h=.001",dict(row="C''",floor='FG',rg=1.2,Y0=True,ode=True,Wk=True,T1=15.5,T2=17.5,h=0.001)),
   ("a+b+c C'' no Y0",dict(row="C''",floor='FG',rg=1.2,Y0=False,ode=True,Wk=True)),
   ("a+b+c C'' F2 only",dict(row="C''",floor='F2',rg=1.2,Y0=True,ode=True,Wk=True)),
]
def f(j): return j[0],scan(**j[1])
with Pool(4) as p:
    for name,(v,i) in p.imap(f,J): print("%-22s %.4f %s"%(name,v,i),flush=True)
