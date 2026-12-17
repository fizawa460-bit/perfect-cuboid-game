import sys
exec(open('/home/user/k2/chk1111.py').read().split('Dd=')[0])
S=[s for k,S in cls.items() if len(S)==84 for s in S]
z=[complex(float(s.r),float(s.i)) for s in S]
def closed(fn):
    return sum(1 for a in z if min(abs(fn(a)-b) for b in z)<1e-20*(1+abs(a)))
for name,fn in [('neg',lambda a:-a),('conj',lambda a:a.conjugate()),('negconj',lambda a:-a.conjugate()),('i',lambda a:1j*a),('ic',lambda a:1j*a.conjugate())]:
    print(name,closed(fn))
print('real',sum(1 for a in z if abs(a.imag)<1e-30*(1+abs(a))))
