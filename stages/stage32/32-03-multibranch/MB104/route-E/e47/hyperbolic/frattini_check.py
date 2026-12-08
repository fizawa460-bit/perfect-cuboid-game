# Check in U_3 (image of Gamma0 mod 8, i.e. mod lam^12): squares of N1 := ker(U_3->U_1) generate N2 := ker(U_3->U_2).
import pickle
d = pickle.load(open("two_m3.pkl", "rb")); K = d['K']
M = 8
def rmul(u, v):
    r = [0]*7
    for i in range(4):
        for j in range(4): r[i+j] += u[i]*v[j]
    for dd in range(6, 3, -1):
        c = r[dd]; r[dd] = 0; r[dd-2] += 4*c; r[dd-4] -= 2*c
    return tuple(x % M for x in r[:4])
def radd(u, v): return tuple((x+y) % M for x,y in zip(u, v))
def rneg(u): return tuple((-x) % M for x in u)
def canon(A):
    B = tuple(rneg(x) for x in A); return min(A, B)
def mm(A, B):
    return canon((radd(rmul(A[0],B[0]), rmul(A[1],B[2])), radd(rmul(A[0],B[1]), rmul(A[1],B[3])),
            radd(rmul(A[2],B[0]), rmul(A[3],B[2])), radd(rmul(A[2],B[1]), rmul(A[3],B[3]))))
def red(A, k):  # reduce mod 2^k, canon up to sign
    B = tuple(tuple(x % 2**k for x in e) for e in A)
    C = tuple(tuple((-x) % 2**k for x in e) for e in A)
    return min(B, C)
Id1 = red(((1,0,0,0),(0,0,0,0),(0,0,0,0),(1,0,0,0)), 1); Id2 = red(((1,0,0,0),(0,0,0,0),(0,0,0,0),(1,0,0,0)), 2)
N1 = [A for A in K if red(A, 1) == Id1]
N2 = [A for A in K if red(A, 2) == Id2]
sq = {mm(A, A) for A in N1}
S = set(sq); fr = list(sq)
while fr:
    nf = []
    for x in fr:
        for g in sq:
            y = mm(x, g)
            if y not in S: S.add(y); nf.append(y)
    fr = nf
print("|U3|", len(K), "|N1|", len(N1), "|N2|", len(N2), "|<squares of N1>|", len(S), "equal N2:", S == set(N2))
