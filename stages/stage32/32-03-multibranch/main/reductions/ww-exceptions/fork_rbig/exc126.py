# thresholds from mmgen.py output (need p >= th) for r=1..13
th={'6':[4.5,10,14,19,23,28,32,37,41,46,50,55,59],'34':[5.5,11,15,20,24,29,33,38,42,47,51,56,60],'2':[0.5,7,11,16,20,25,29,34,38,43,47,52,56]}
side={'6':lambda r:4*r+3,'34':lambda r:4*r+4,'2':lambda r:4*r+4}
def isp(n): return n>1 and all(n%i for i in range(2,int(n**.5)+1))
for n in range(4,127):
    if isp(n): continue
    p=n-1
    while not isp(p): p-=1
    r=n-p; bad=[]
    for row in th:
        mm=p<th[row][r-1]; so=not(p>side[row](r))
        if mm or so: bad.append(row+(':MM' if mm else '')+(':side' if so else ''))
    if bad: print(n,p,r,bad)
