#!/usr/bin/env python3
"""Shared series arithmetic for the K08 gates (saved 2026-12-21).

Extracted verbatim from /tmp/k08_lead3.py: everything before its
exploratory ``print('gate' ...)`` block (the merged-ratio exploration
that followed is superseded by k08_merged_ratio_gate.py).  The only
change is this header; the code below is unchanged.

``detp(p, a_fin, pts)`` computes, for the dual eigenspace basis
P0*x^j (j=0..r-4), the entrywise Frobenius M^p of the Cartier matrix
and det(M^p) = (det M)^p, as series in the last point coordinate t
truncated at N=30 terms (coefficients below degree N are exact).
Points are series in t: const_pt(c) is a fixed F_p point, t_pt is t.
Importing this module sets random.seed(2) (verbatim from the source);
both gates set their own seed after importing.
"""
import itertools, random, math, numpy as np
random.seed(2); N=30
def trimx(A):
    while A.shape[0]>1 and not A[-1].any(): A=A[:-1]
    return A
def xmul(A,B,p):
    # A,B arrays [deg+1,N]
    shape=(A.shape[0]+B.shape[0]-1, N)
    FA=np.fft.rfft2(A, s=(shape[0]+shape[1], 2*N))
    FB=np.fft.rfft2(B, s=(shape[0]+shape[1], 2*N))
    C=np.fft.irfft2(FA*FB, s=(shape[0]+shape[1],2*N))
    C=np.rint(C[:shape[0],:N]).astype(np.int64)%p
    return trimx(C)
def xpow(A,n,p):
    R=np.zeros((1,N),dtype=np.int64); R[0,0]=1
    for _ in range(n): R=xmul(R,A,p)
    return R
def series_mul(a,b,p):
    c=np.convolve(a,b)[:N]%p
    return np.pad(c,(0,N-len(c)))
def xdivmod(A,B,p):
    A=A.copy()%p; B=B.copy()%p
    A=trimx(A); B=trimx(B)
    q=np.zeros((max(1,A.shape[0]-B.shape[0]+1),N),dtype=np.int64)
    while A.shape[0]>=B.shape[0] and A.any():
        k=A.shape[0]-B.shape[0]; coeff=A[-1].copy(); q[k]=coeff
        for j in range(B.shape[0]):
            A[k+j]=(A[k+j]-series_mul(coeff,B[j],p))%p
        A=trimx(A)
    return trimx(q),A
def det_series(M,p):
    n=len(M); total=np.zeros(N,dtype=np.int64)
    for perm in itertools.permutations(range(n)):
        inv=sum(1 for i in range(n) for j in range(i+1,n) if perm[i]>perm[j])
        term=np.zeros(N,dtype=np.int64); term[0]=1
        for i in range(n): term=series_mul(term,M[i][perm[i]],p)
        total=(total+(-term if inv%2 else term))%p
    return total
def lin(pt,p):
    A=np.zeros((2,N),dtype=np.int64); A[0]=(-pt)%p; A[1,0]=1; return A
def detp(p,a_fin,pts):
    r=len(a_fin)+1
    f=np.array([[1]+[0]*(N-1)],dtype=np.int64); P0=f.copy()
    for pt,a in zip(pts,a_fin):
        f=xmul(f,xpow(lin(pt,p),a,p),p)
        if a>1: P0=xmul(P0,xpow(lin(pt,p),a-1,p),p)
    def frob(pt):
        out=np.zeros(N,dtype=np.int64)
        for i,c in enumerate(pt):
            if i*p<N: out[i*p]=pow(int(c),p,p)
        return out
    fp=np.array([[1]+[0]*(N-1)],dtype=np.int64); P0p=fp.copy()
    for pt,a in zip(pts,a_fin):
        fp=xmul(fp,xpow(lin(frob(pt),p),a,p),p)
        if a>1: P0p=xmul(P0p,xpow(lin(frob(pt),p),a-1,p),p)
    cols=[]
    f2=xmul(f,f,p)
    H=xpow(f2,p-1,p)
    for j in range(r-3):
        P=P0.copy()
        if j: P=np.vstack([np.zeros((j,N),dtype=np.int64),P])
        G=xmul(P,H,p)
        idx=[p*k+p-1 for k in range((G.shape[0]-1)//p+1)]
        E=G[idx] if max(idx)<G.shape[0] else np.vstack([G[[i for i in idx if i<G.shape[0]]],np.zeros((len([i for i in idx if i>=G.shape[0]]),N),dtype=np.int64)])
        Q,rem=xdivmod(E,fp,p); assert not rem.any(),('f',rem)
        q,rem2=xdivmod(Q,P0p,p); assert not rem2.any(),('P0',rem2)
        col=[q[i] if i<q.shape[0] else np.zeros(N,dtype=np.int64) for i in range(r-3)]
        cols.append(col)
    M=[[cols[c][row] for c in range(r-3)] for row in range(r-3)]
    return det_series(M,p),M

def const_pt(c):
    a=np.zeros(N,dtype=np.int64); a[0]=c; return a
t_pt=np.zeros(N,dtype=np.int64); t_pt[1]=1
