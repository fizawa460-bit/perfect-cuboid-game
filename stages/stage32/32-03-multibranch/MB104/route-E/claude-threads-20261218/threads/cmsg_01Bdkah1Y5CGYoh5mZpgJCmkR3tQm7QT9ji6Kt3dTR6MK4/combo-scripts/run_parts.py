# breakdown of (c) inside the full (a)+(b) combination, fine-step check, Y' D-grid, Y0 split
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import combo as C
from multiprocessing import Pool
jobs=[]
for row,rg in (("C''",1.2),("K_near",1.02),("C'",1.2),("cone6",1.2)):
    for lab,kw in (("a+b",{}),("a+b+Y0",dict(Y0=True)),("a+b+ode",dict(ode=True)),("a+b+W",dict(Wk=True)),
                   ("a+b+Y0+ode",dict(Y0=True,ode=True)),("a+b+c",dict(Y0=True,ode=True,Wk=True))):
        d=dict(floor='FG',rg=rg); d.update(kw); jobs.append((lab,row,d))
jobs.append(("full h=.001","C''",dict(floor='FG',rg=1.2,Y0=True,ode=True,Wk=True,h=0.001)))
jobs.append(("full no-diamond","C''",dict(floor='FG',rg=1.2,Y0=True,ode=True,Wk=True,starts=(C.DISK,C.S))))
jobs.append(("full no-disk-start","C''",dict(floor='FG',rg=1.2,Y0=True,ode=True,Wk=True,starts=(C.S,C.DIA))))
for D in (4.0,6.0,8.0,10.0,12.0):
    jobs.append(("Y-floor b+c D=%g"%D,"C''",dict(floor='Y',rg=1.2,D=D,Y0=True,ode=True,Wk=True)))
def f(j): lab,row,kw=j; return lab,row,C.bound(row,**kw)
if __name__=='__main__':
    with Pool(4) as p:
        for lab,row,(b,i) in p.imap(f,jobs): print("%-22s %-7s %.4f %s"%(lab,row,b,i),flush=True)
