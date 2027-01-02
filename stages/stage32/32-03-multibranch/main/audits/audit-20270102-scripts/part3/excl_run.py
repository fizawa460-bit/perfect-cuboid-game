import pickle,subprocess,sys,random,cmath
def run(m,covers):
    lines=[f'{m} {len(covers)}']
    for cs,rs in covers:
        for c,r in zip(cs,rs): lines.append(f'{float(c.real)!r} {float(c.imag)!r} {float(r)!r}')
    return subprocess.run(['./excl'],input='\n'.join(lines)+'\n',capture_output=True,text=True).stdout.strip()
def control(m,perturb=0.0,seed=0):
    random.seed(seed); mu=complex(random.uniform(0.6,1.4),random.uniform(0.3,0.9))
    pts=[None,2,-2]+[mu**k+mu**-k for k in range(1,4*m+2,2)]
    a,b,c,d=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(4)]
    f=lambda z: a/c if z is None else (a*z+b)/(c*z+d)
    w=[f(z) for z in pts]; random.shuffle(w)
    if perturb: w[3]+=perturb
    return run(m,[(w,[1e-13]*len(w))])
if sys.argv[1]=='control':
    for m in (3,4,5): print('m',m,'true config:',control(m),' | perturbed 1e-6:',control(m,1e-6))
else:
    m=int(sys.argv[1]); D=pickle.load(open(f'/tmp/gg2/fork_cert/simple{m}.pkl','rb'))
    print('m',m,'covers',len(D),run(m,[(c,r) for _,_,c,r in D]))
