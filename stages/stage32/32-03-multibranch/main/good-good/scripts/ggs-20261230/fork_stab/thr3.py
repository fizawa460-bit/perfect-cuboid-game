exec(open('thr2.py').read().split('rows=')[0])
cov={4,8,12,16}
for name,(a,c) in {'row34':(1,5),'row56':(2,6)}.items():
    for k in range(1,13):
        bad=[n for n in range(4,2000,4) if ok(2*n+c,a,k) is None and n not in cov]
        mx=max([n for n in range(4,2000) if ok(2*n+c,a,k) is None],default=None)
        print(name,'k=%2d'%k,'open (4|n, not 4,8,12,16):',bad,' max open n:',mx)
