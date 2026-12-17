import pickle,sys
exec(open('shift.py').read().split("d=asc(P['d'])")[0])
d=asc(P['d']); s=asc(P['s'])
for q in (3,5):
    polygon(d,q,'d at %d'%q); polygon(graeffe(d),q,'d^2 at %d'%q); polygon(s,q,'s at %d'%q)
