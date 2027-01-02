# m=2: every degree-2 F with both critical values in B is F = phi(y^2) (phi Mobius, phi(0)=b1, phi(inf)=b2),
# unique up to source Mobius (monodromy forced). Pairs {b1,b2} ⊂ B form two orbits under OCT: antipodal, adjacent.
import numpy as np, pickle
two=(2,); one=(1,1)
covers={}
# antipodal: critical values 0 (pos0), inf (pos1): F=y^2
tt=(two,two,one,one,one,one); covers[tt]=[(np.array([1,0,0],complex),np.array([0,0,1],complex),None)]
# adjacent: critical values 0 (pos0), 1 (pos2): F=y^2/(y^2+1)
tt=(two,one,two,one,one,one); covers[tt]=[(np.array([1,0,0],complex),np.array([1,0,1],complex),None)]
pickle.dump({'reps':None,'covers':covers},open('covers2.pkl','wb'))
h=pickle.load(open('hurdp.pkl','rb'))
hc={2:{tt:1 for tt in covers}}
pickle.dump(hc,open('hurcls.pkl','wb'))
