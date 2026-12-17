import sys,subprocess
def orb(lab):
    k=dict(zip(['1','-1','i','-i'],lab))
    out=set();cur=[k]
    def rot(k): return {'i':k['1'],'-1':k['i'],'-i':k['-1'],'1':k['-i']}
    def ref(k): return {'1':k['1'],'-1':k['-1'],'i':k['-i'],'-i':k['i']}
    seen=[];stack=[k]
    while stack:
        x=stack.pop();t=''.join(x[a] for a in ['1','-1','i','-i'])
        if t in out: continue
        out.add(t);stack+= [rot(x),ref(x)]
    return out
if __name__=='__main__':
    p=int(sys.argv[1]);ls=sys.argv[2:]
    m=str((p-1)//2)
    res={}
    for l in ls:
        o=subprocess.run(['./c6',str(p),l],capture_output=True,text=True).stdout.split()
        d=dict(zip(o[::2],map(int,o[1::2])))
        res[l]=d
    import itertools
    labs=set()
    for a in itertools.product(range(int(m)+1),repeat=3):
        if sum(a)==int(m): labs.add(m+''.join(map(str,a)))
    cl={}
    for lab in sorted(labs):
        rep=min(orb(lab)); cl.setdefault(rep,[]).append(lab)
    for rep,L in sorted(cl.items()):
        print(rep, ' '.join(f"{lab}:"+'/'.join(str(res[l].get(lab,0)) for l in ls) for lab in L))
