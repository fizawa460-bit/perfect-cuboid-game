import random

# Toy model for the h_cov=2 identities.
# Points of Y over the u1-fiber above B (resp. u2) are encoded as:
#  - M-points: both coords in B, parities of (e1,e2) agree (forced by O1=O2)
#  - type-A points: u1 in B, u2 not in B -> e1 must be EVEN (else y in O1\O2)
#  - type-B points: u2 in B, u1 not in B -> e2 must be EVEN
# Fiber totals: sum_{u1 in B} e1 = 8*a1, sum_{u2 in B} e2 = 8*a2.
# Quantities: J = #odd M-points (=|O|), P_i = sum floor(e_i/2) over the i-fiber,
# M_B = sum_M min(e1,e2), D_M = sum_M |alpha1-alpha2| (alpha_i = floor(e_i/2) on M),
# esc_e = (sum of e1 over type-A) + (sum of e2 over type-B).
# Claims: (i) 4(a1+a2) == M_B + D_M + esc_e/2
#         (ii) D_M <= 4*A - J
#         (iii) D_M <= 4*(b-a) + 2*P_a   (a=min leg, P_a its P)
#         (iv) ChatGPT (7) core: M_B == 4*A - (R1+R2) - D_M, R_i = sum floor(e_i/2) off-grid

def gen_instance(rng):
    # M-points: pairs of odd points to keep J even (J = 8a_i - 2P_i is even in reality)
    mpts = []
    n_pairs = rng.randint(0, 6)
    for _ in range(n_pairs):
        for _ in range(2):
            a1_ = rng.randint(0, 4); a2_ = rng.randint(0, 4)
            mpts.append((2*a1_+1, 2*a2_+1))  # both odd
    for _ in range(rng.randint(0, 8)):
        a1_ = rng.randint(1, 4); a2_ = rng.randint(1, 4)
        mpts.append((2*a1_, 2*a2_))          # both even
    S1 = sum(e1 for e1, _ in mpts); S2 = sum(e2 for _, e2 in mpts)
    # type-A total T1: even, >=0, with S1 + T1 divisible by 8
    def pick_T(S, rng):
        base = (-S) % 8
        if base % 2 == 1:
            return None  # S odd -> impossible; cannot happen since J even => S even
        extra = 8 * rng.randint(0, 3)
        return base + extra
    T1 = pick_T(S1, rng); T2 = pick_T(S2, rng)
    if T1 is None or T2 is None:
        return None
    a1 = (S1 + T1)//8; a2 = (S2 + T2)//8
    if a1 == 0 or a2 == 0:
        return None
    # split T1 into even parts >= 2 (type-A e1 values), likewise T2
    def split_even(T, rng):
        parts = []
        while T >= 4:
            p = 2 * rng.randint(1, max(1, (T-2)//2))
            parts.append(p); T -= p
        if T == 2: parts.append(2)
        elif T != 0: return None
        return parts
    A_parts = split_even(T1, rng); B_parts = split_even(T2, rng)
    if A_parts is None or B_parts is None:
        return None
    return mpts, A_parts, B_parts, a1, a2

def check(inst):
    mpts, A_parts, B_parts, a1, a2 = inst
    A = a1 + a2
    J = sum(1 for e1, e2 in mpts if e1 % 2 == 1)
    M_B = sum(min(e1, e2) for e1, e2 in mpts)
    D_M = sum(abs(e1//2 - e2//2) for e1, e2 in mpts)
    esc_e = sum(A_parts) + sum(B_parts)
    P1 = sum(e1//2 for e1, _ in mpts) + sum(p//2 for p in A_parts)
    P2 = sum(e2//2 for _, e2 in mpts) + sum(p//2 for p in B_parts)
    R1 = sum(p//2 for p in A_parts); R2 = sum(p//2 for p in B_parts)
    a, b = min(a1, a2), max(a1, a2)
    Pa = P1 if a1 <= a2 else P2
    assert 8*a1 == J + 2*P1 and 8*a2 == J + 2*P2, "record eq (6) fails"
    assert 4*A == M_B + D_M + esc_e//2 and esc_e % 2 == 0, "(i) fiber identity fails"
    assert D_M <= 4*A - J, "(ii) fails"
    assert D_M <= 4*(b-a) + 2*Pa, "(iii) main bound fails"
    assert M_B == 4*A - (R1+R2) - D_M, "(iv) ChatGPT (7) core fails"
    # equivalent gamma-form ingredients: eta_a = (2g-2) - P_a needs gamma; skip.
    return True

rng = random.Random(20261201)
ok = 0; tries = 0
while ok < 3000 and tries < 60000:
    tries += 1
    inst = gen_instance(rng)
    if inst is None: continue
    check(inst); ok += 1
print(f"PASS: {ok} random h2 toy instances, all identities and the bound hold")
