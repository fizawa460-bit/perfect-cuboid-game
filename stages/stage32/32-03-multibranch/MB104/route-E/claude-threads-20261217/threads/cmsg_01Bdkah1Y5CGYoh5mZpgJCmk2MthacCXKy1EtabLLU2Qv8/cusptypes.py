from hurw import *
import sys
p=int(sys.argv[1]); m=(p-1)//2; k=m//2
c0=cls([4]*k+[1])
# all c with ind = m that can be products g1*g3
for c in partitions(p):
    if sum(x-1 for x in c)!=m: continue
    t=T((c0,c0,c))
    if t: print(c, t//factorial(p))
