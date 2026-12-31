# Hole B: component of X whose escapes come only from the letters of one group (a1 = 2 per letter, 0 for the other).
# A geodesic word in H1 u H2 alternates between the groups, so it has at most ceil(l/2) letters of one group.
# Weighted count as in theorem G++ with a replaced by a1*ceil(l/2): check Q(r)(N - a1(r+1)/2) + (a1/2) sum_{j<r} Q(j) > k N^2.
Q=lambda j:(j+1)*(j+2)//2
def closes(N,k,a1):
    for r in range(0,4*N):
        if a1*(r+1)/2>N: break
        if Q(r)*(N-a1*(r+1)/2)+(a1/2)*sum(Q(j) for j in range(r))>k*N*N: return r
    return None
for k in (1,2,3,4):
    print('k',k,'open n in 20..196 (N=n+3):',[n for n in range(20,200,4) if closes(n+3,k,2) is None])
