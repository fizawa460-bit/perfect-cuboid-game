# Homology check: braid words -> Sp4(Z) via chain transvections (Birman-Hilden).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from veech import build_words, build_Q
J=[[0,1,0,0],[-1,0,1,0],[0,-1,0,1],[0,0,-1,0]]
def form(x,y): return sum(x[i]*J[i][j]*y[j] for i in range(4) for j in range(4))
def T(k,e):
    c=[1 if i==k else 0 for i in range(4)]
    cols=[]
    for i in range(4):
        x=[1 if j==i else 0 for j in range(4)]
        f=form(x,c)*e
        cols.append([x[j]+f*c[j] for j in range(4)])
    return [[cols[j][i] for j in range(4)] for i in range(4)]
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
I=[[int(i==j) for j in range(4)] for i in range(4)]
def M(word):
    R=I
    for (k,e) in word:
        if k>3: raise Exception('pos 4-5 arc not in chain basis')
        R=mm(T(k,e),R)
    return R
def inv(w): return [(k,-e) for (k,e) in reversed(w)]
def charpoly(A):
    # Faddeev-LeVerrier
    n=4; from fractions import Fraction as F
    Mk=[[F(0)]*n for _ in range(n)]; c=[F(1)]
    Af=[[F(x) for x in r] for r in A]
    for k in range(1,n+1):
        Mk=[[sum(Af[i][l]*Mk[l][j] for l in range(n)) + (c[-1] if i==j else 0) for j in range(n)] for i in range(n)]
        AM=[[sum(Af[i][l]*Mk[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
        c.append(-sum(AM[i][i] for i in range(n))/k)
    return [int(x) for x in c]
wr,wp,_=build_words(); wq,_=build_Q()
for nm,w in [('r',wr),('P',wp),('Q',wq),('r^4',wr*4),('rP',wr+wp),('rP^-1',wr+inv(wp)),('Pr',wp+wr),('P^-1 r',inv(wp)+wr),('r^-1 P',inv(wr)+wp),('rPr^-1',wr+wp+inv(wr))]:
    try: print(nm, 'charpoly x^4..:',charpoly(M(w)))
    except Exception as ex: print(nm,'skip',ex)
