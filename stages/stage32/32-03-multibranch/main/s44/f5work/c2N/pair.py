from numA import ev, walls
import sys
def run(c,step=2):
    W=sorted(set(h for h in walls(c) if h>=4))
    pts=[];meta=[]
    for h in W:
        for x in range(2,h-1,step):
            y=h-x
            if y<2 or x%2 or y%2: continue
            pts+= [(x,y),(x,y+2),(x+2,y)]; meta.append((h,x,y))
    res=ev(pts,c)
    out=[]
    for i,(h,x,y) in enumerate(meta):
        e=res[3*i].get('Enf2',0); a=res[3*i+1].get('Snf2',0); b=res[3*i+2].get('Snf2',0)
        if e>0: out.append((h,x,y,e,a,b))
    return out
if __name__=='__main__':
    import itertools
    worst_a=(9,None); worst_b=(9,None); worst_ab=(9,None); worst_max=(9,None)
    for c in [(1,1,5),(1,2,5),(2,3,7),(1,4,9),(3,5,8),(2,2,9),(1,1,18),(3,3,54),(1,5,30),(4,5,6),(2,7,11),(5,5,5),(1,2,3)]:
        for h,x,y,e,a,b in run(c):
            for nm,val in (('a',a),('b',b),('ab',(a+b)/2),('max',max(a,b))):
                w={'a':worst_a,'b':worst_b,'ab':worst_ab,'max':worst_max}[nm]
                if val/e<w[0]:
                    w=(val/e,(c,h,x,y,e,a,b))
                    if nm=='a': worst_a=w
                    elif nm=='b': worst_b=w
                    elif nm=='ab': worst_ab=w
                    else: worst_max=w
    print('P+(0,2):',worst_a); print('P+(2,0):',worst_b); print('avg:',worst_ab); print('max:',worst_max)
