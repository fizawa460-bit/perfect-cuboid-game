exec(open('/home/user/work/decay2/chain_c3.py').read().split("rows=[")[0])
rows=[("C' (24), 19x",11,155.17)]
Pdd=(0.0,r1,c_new)
for c in [0.4471,0.483,0.5,0.543,0.6]:
    out=[]
    for lp,r0 in [(0.0,r1),(math.log(1.3),0.6)]:
        g['log_untransportable']=make_lu([Pdd,(lp,r0,c)])
        out.append("%.2f"%bound(11,155.17,seedless=1,c=c_new)[0])
    print(c,out)
