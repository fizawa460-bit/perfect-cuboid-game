// Independent single-lift enumeration of F_ell legs (odd-function lift).
// Leg f = x N(x)^2 / D(x)^2, N,D monic degree m=(p-1)/2.
// Fix k = k_1 (ramification over 1). Then y N(y^2) - D(y^2) = H(y) A(y)^2
// with H monic degree d=p-2k, A monic degree k, and a_{k-1}=(-1-h_{d-1})/2
// (D monic). Free coefficients: h_{d-1}..h_0, a_{k-2}..a_0 : ell^(p-k-1)
// candidates. Each candidate is tested directly: N,D squarefree, coprime,
// N(0)D(0)!=0, and for each zeta in {1,-1,i,-i}, P_zeta=xN^2-zeta D^2 has
// type (2^k_zeta,1^(p-2k_zeta)) exactly (gcd(P,P') degree k_zeta, squarefree,
// and P/gcd squarefree), with sum k_zeta = p-1 and k_1 = k.
// Usage: p13lift_fast5 p ell k shard_begin shard_end [a0_begin a0_end]
// Shard = first two free digits, nshards=ell^2. Single thread.
// Optional a0 range (specialized path only, default full) restricts the
// a_0 digit, for small verification windows at large ell; the production
// runner passes only 5 arguments and gets the full shard.
//
// fast5 = fast2/fast4 semantics, faster implementation. The mathematical
// filter (including the USE_RHO rho^4=1 condition, same formula as fast2)
// is unchanged. For (p,k)=(13,5) with USE_RHO and 13<=ell<=47 a specialized
// path is used; everything else falls back to the fast4 generic code below.
// Specialized-path exactness notes (all are identities / logical
// redundancies, no new mathematical filter):
//  * N,D are always monic degree 6 (N_6=1, D_6=-(2a_4+h_2)=1), and
//    D(0) = -h_0 a_0^2, so h_0=0 or a_0=0 candidates are rejected by the
//    D(0)!=0 check and are skipped (still counted in `tested`).
//  * With A (hence A^2) and h_2,h_1 fixed, N_j and D_j are affine in h_0.
//    Res(N,N') and Res(D,D') are therefore polynomials in h_0 of degree
//    <= 2*6-2 = 10 (discriminant of a monic sextic is weighted-homogeneous
//    of degree 10 in the coefficients). They are evaluated at h_0=0..10 by
//    a Euclidean resultant and extended to all h_0 by a forward-difference
//    table over F_ell (ell>10). The resultant must be the true Res: fast2's
//    poly_resultant omits the sign (-1)^(deg A * deg B) at each Euclidean
//    step Res(A,B) = (-1)^(deg A * deg B) lc(B)^(deg A - deg R) Res(B,R),
//    so its values differ from Res by a sign whenever a remainder degree
//    drops non-generically to a both-odd degree pair. That sign is squared
//    in rho, so fast2's acceptance is unaffected, but sign-flipped values
//    do not lie on the degree<=10 polynomial and poison the difference
//    table (this dropped the ell=37 shard209 hit 5304: at h_0=5 Res(N,N')
//    and at h_0=10 Res(D,D') were sign-flipped inside the evaluation
//    window, and the extrapolated rn at the hit's h_0=11 came out 0).
//    resultant6/poly_resultant below include the sign; rn,rd then equal
//    the true resultants, and rho (which uses rn^2, rd^2) is unchanged.
//  * Res(N,N')!=0 and Res(D,D')!=0 already imply N,D squarefree, so the
//    separate squarefree gcds of fast2 are omitted in the rho path.
//  * For zeta != 1: if G=gcd(P_zeta,P_zeta') is squarefree then every root
//    multiplicity of P_zeta is <=2 (ell=13 multiplicity-13 case gives
//    G=P_zeta, not squarefree), hence P_zeta/G is automatically squarefree;
//    fast2's quotient-squarefree gcd (which for deg G=0 recomputes
//    gcd(P,P')) is omitted. Acceptance is a conjunction plus
//    sum k_zeta=12 and k_1=5, so the zeta checks are reordered
//    (-1,i,-i, then 1) with partial-sum early rejection:
//    k_{-1}+k_i+k_{-i} must equal 7 exactly.
//  * zeta=1: P_1(x) = S(x) T(x)^2 exactly, where
//    S = H(y)H(-y) (deg 3, lead -1), T = A(y)A(-y) (deg 5, lead -1), x=y^2.
//    Type (2^5,1^3) for P_1 is equivalent to S,T squarefree and coprime
//    (multiplicity of a prime in P_1 is s+2t with deg S=3, deg T=5).
//    T depends only on A and S only on (h_2,h_1,h_0); both squarefree
//    checks are hoisted out of the inner loop.
//  * gcd(N,D) is checked last (only for candidates passing everything
//    else); reordering a conjunction does not change the accepted set.
#include <bits/stdc++.h>
using namespace std;
int P_, K_, M_, D_;
#ifndef ELLC
#define ELLC 17
#endif
const int ELL_ = ELLC;
int INV_[128];
struct Poly {
    int c[16]; int deg; // low to high, deg=-1 for zero
    Poly(int v = 0) { memset(c, 0, sizeof(c)); c[0] = v; deg = v ? 0 : -1; }
};
int MODTAB_[65536];
inline int mod_norm(int x) {
    if ((unsigned)x < (unsigned)ELL_) return x;
    if (x >= -32768 && x < 32768) return MODTAB_[x + 32768];
    x %= ELL_; if (x < 0) x += ELL_; return x;
}
struct ModTabInit { ModTabInit() { for (int i = 0; i < 65536; i++) { int x = (i - 32768) % ELL_; if (x < 0) x += ELL_; MODTAB_[i] = x; } } } modtab_init_;
void trim(Poly& a) { while (a.deg >= 0 && a.c[a.deg] == 0) a.deg--; }
Poly poly_mod(Poly a, const Poly& b) {
    if (b.deg < 0) return a;
    int inv_lead = INV_[b.c[b.deg]];
    while (a.deg >= b.deg && a.deg >= 0) {
        int lead = mod_norm(a.c[a.deg]);
        if (lead == 0) { a.c[a.deg] = 0; a.deg--; continue; }
        int coef = lead * inv_lead % ELL_;
        int shift = a.deg - b.deg;
        for (int i = 0; i < b.deg; i++) a.c[i + shift] -= coef * b.c[i];
        a.c[a.deg] = 0;
        a.deg--;
        while (a.deg >= 0 && mod_norm(a.c[a.deg]) == 0) { a.c[a.deg] = 0; a.deg--; }
    }
    for (int i = 0; i <= a.deg; i++) a.c[i] = mod_norm(a.c[i]);
    return a;
}
Poly poly_div(Poly a, const Poly& b) {
    Poly q; q.deg = max(-1, a.deg - b.deg);
    memset(q.c, 0, sizeof(q.c));
    int inv_lead = INV_[b.c[b.deg]];
    while (a.deg >= b.deg && a.deg >= 0) {
        int lead = mod_norm(a.c[a.deg]);
        if (lead == 0) { a.c[a.deg] = 0; a.deg--; continue; }
        int coef = lead * inv_lead % ELL_;
        int shift = a.deg - b.deg;
        q.c[shift] = coef;
        for (int i = 0; i < b.deg; i++) a.c[i + shift] -= coef * b.c[i];
        a.c[a.deg] = 0;
        a.deg--;
        while (a.deg >= 0 && mod_norm(a.c[a.deg]) == 0) { a.c[a.deg] = 0; a.deg--; }
    }
    trim(q);
    return q;
}
Poly poly_gcd(Poly a, Poly b) {
    while (b.deg >= 0) {
        Poly r = poly_mod(a, b);
        a = b; b = r;
    }
    if (a.deg >= 0) {
        int inv_lead = INV_[a.c[a.deg]];
        for (int i = 0; i <= a.deg; i++) a.c[i] = a.c[i] * inv_lead % ELL_;
    }
    return a;
}
Poly poly_deriv(const Poly& a) {
    Poly r; memset(r.c, 0, sizeof(r.c)); r.deg = a.deg - 1;
    for (int i = 1; i <= a.deg; i++) r.c[i-1] = a.c[i] * (i % ELL_) % ELL_;
    trim(r);
    return r;
}
int poly_resultant(Poly A, Poly B) {
    // True Res(A,B). (fast2 omits the (-1)^(deg A * deg B) factor in the
    // Euclidean step below; harmless there since rho uses rn^2, rd^2, but
    // the finite-difference table in the specialized path needs true Res.)
    long long result = 1;
    while (B.deg > 0) {
        if (A.deg < B.deg) {
            if ((A.deg & 1) && (B.deg & 1)) result = ELL_ - result;
            swap(A, B);
            if (B.deg == 0) break; // A was constant: Res = B.c[0]^A.deg below
        }
        Poly R = poly_mod(A, B);
        if (R.deg < 0) return 0;
        if ((A.deg & 1) && (B.deg & 1)) result = ELL_ - result;
        int lc = B.c[B.deg];
        for (int i = 0; i < A.deg - R.deg; i++) result = result * lc % ELL_;
        A = B; B = R;
    }
    if (B.deg < 0) return 0;
    for (int i = 0; i < A.deg; i++) result = result * B.c[0] % ELL_;
    return (int)result;
}
bool squarefree_poly(const Poly& a) {
    if (a.deg <= 0) return true;
    return poly_gcd(a, poly_deriv(a)).deg == 0;
}

// ---------- specialized (p=13,k=5,USE_RHO) raw-array helpers ----------
// Polynomials are int[14], coefficients reduced mod ELL_ unless noted.
// rem_inplace: a (deg da, coefficients may be unreduced but bounded by
// ELL_ + 14*(ELL_-1)^2 < 32768 for ELL_<=47) is overwritten by a mod b
// (b reduced, lead nonzero); returns remainder degree (-1 for zero),
// coefficients 0..deg reduced.
inline int rem_inplace(int* __restrict__ a, int da, const int* __restrict__ b, int db) {
    int inv_lead = INV_[b[db]];
    for (int shift = da - db; shift >= 0; shift--) {
        int lead = mod_norm(a[db + shift]);
        if (lead) {
            int coef = lead * inv_lead % ELL_;
            for (int i = 0; i < db; i++) a[i + shift] -= coef * b[i];
        }
        a[db + shift] = 0;
    }
    int dr = min(da, db - 1);
    while (dr >= 0 && mod_norm(a[dr]) == 0) dr--;
    for (int i = 0; i <= dr; i++) a[i] = mod_norm(a[i]);
    return dr;
}
// gcd degree; if Gout != nullptr, also writes a gcd (not normalized).
inline int gcd_raw(const int* A0, int da0, const int* B0, int db0, int* Gout) {
    int buf[3][14];
    int* A = buf[0]; int* B = buf[1]; int* R = buf[2];
    memcpy(A, A0, sizeof(int) * 14);
    memcpy(B, B0, sizeof(int) * 14);
    int da = da0, db = db0;
    while (db >= 0) {
        memcpy(R, A, sizeof(int) * 14);
        int dr = rem_inplace(R, da, B, db);
        int* spare = A; A = B; B = R; R = spare;
        da = db; db = dr;
    }
    if (Gout) memcpy(Gout, A, sizeof(int) * 14);
    return da;
}
inline bool squarefree_raw(const int* G, int dg) {
    if (dg <= 1) return true;
    int Gp[14] = {};
    for (int i = 0; i < dg; i++) Gp[i] = G[i + 1] * (i + 1) % ELL_;
    int dp = dg - 1;
    while (dp >= 0 && Gp[dp] == 0) dp--;
    if (dp < 0) return false; // derivative zero: not squarefree (deg>=2)
    return gcd_raw(G, dg, Gp, dp, nullptr) == 0;
}
// Res(f, f') for monic sextic f (coefficients reduced), true resultant
// (sign-corrected Euclidean algorithm, as poly_resultant above). The sign
// correction is essential: these values seed the h_0 finite-difference
// tables, and fast2's sign-flipped values are not polynomial in h_0.
inline int resultant6(const int* f) {
    int buf[3][14] = {};
    int* A = buf[0]; int* B = buf[1]; int* R = buf[2];
    for (int i = 0; i <= 6; i++) A[i] = f[i];
    for (int i = 0; i <= 4; i++) B[i] = f[i + 1] * (i + 1) % ELL_;
    B[5] = 6;
    int da = 6, db = 5;
    long long result = 1;
    while (db > 0) {
        if (da < db) {
            if ((da & 1) && (db & 1)) result = ELL_ - result;
            swap(A, B); swap(da, db);
        }
        memcpy(R, A, sizeof(int) * 14);
        int dr = rem_inplace(R, da, B, db);
        if (dr < 0) return 0;
        if ((da & 1) && (db & 1)) result = ELL_ - result;
        int lc = B[db];
        for (int i = 0; i < da - dr; i++) result = result * lc % ELL_;
        int* spare = A; A = B; B = R; R = spare;
        da = db; db = dr;
    }
    if (db < 0) return 0;
    for (int i = 0; i < da; i++) result = result * B[0] % ELL_;
    return (int)result;
}

static long long counts_[8][8][8][8];

#ifdef USE_RHO
// One zeta != 1 type check. partial = sum of previous k_zeta (zeta!=1).
// Returns false if the candidate is rejected; sets kz otherwise.
inline bool zeta_check(const int* xn2, const int* d2, int zeta, int partial, int& kz) {
    int Pp[14] = {}, Pd[14] = {}, G[14] = {};
    for (int t = 0; t <= 13; t++) Pp[t] = mod_norm(xn2[t] - zeta * d2[t]);
    // Pp is monic degree 13 (xn2[13]=1, d2[13]=0).
    for (int t = 0; t <= 12; t++) Pd[t] = Pp[t + 1] * (t + 1) % ELL_;
    int dp = 12;
    while (dp >= 0 && Pd[dp] == 0) dp--; // Pd[12]=13 vanishes at ell=13
    int dg = gcd_raw(Pp, 13, Pd, dp, G);
    kz = dg < 0 ? 0 : dg;
    if (partial + kz > 7) return false; // k_{-1}+k_i+k_{-i} must be 7
    if (kz >= 2 && !squarefree_raw(G, dg)) return false;
    // P/G squarefree is automatic given G squarefree (see header).
    return true;
}

static void run_specialized(long long shard_begin, long long shard_end,
                            int a0_begin, int a0_end, int ivalue,
                            long long& tested) {
    int pow4[128];
    for (int i = 0; i < ELL_; i++) { int s = i * i % ELL_; pow4[i] = s * s % ELL_; }
    int zetas_other[3] = {ELL_ - 1, ivalue, ELL_ - ivalue}; // -1, i, -i
    long long per_shard = (long long)(a0_end - a0_begin) * ELL_ * ELL_ * ELL_ * ELL_;
    for (long long shard = shard_begin; shard < shard_end; shard++) {
        tested += per_shard;
        int h2 = (int)(shard % ELL_);
        int h1 = (int)(shard / ELL_);
        int a4 = mod_norm((-1 - h2) * INV_[2]);
        // S(x) = (h2 x + h0)^2 - x (x + h1)^2, per h0; squarefree hoisted.
        int Scoef[128][4];
        bool s_ok[128];
        for (int h0 = 0; h0 < ELL_; h0++) {
            Scoef[h0][3] = ELL_ - 1;
            Scoef[h0][2] = mod_norm(h2 * h2 - 2 * h1);
            Scoef[h0][1] = mod_norm(2 * h2 * h0 - h1 * h1);
            Scoef[h0][0] = h0 * h0 % ELL_;
            int Sarr[14] = {};
            for (int i = 0; i < 4; i++) Sarr[i] = Scoef[h0][i];
            s_ok[h0] = squarefree_raw(Sarr, 3);
        }
        for (int a0 = max(a0_begin, 1); a0 < a0_end; a0++)
        for (int a1 = 0; a1 < ELL_; a1++)
        for (int a2 = 0; a2 < ELL_; a2++)
        for (int a3 = 0; a3 < ELL_; a3++) {
            int acoef[6] = {a0, a1, a2, a3, a4, 1};
            // T(x) = (a4 x^2 + a2 x + a0)^2 - x (x^2 + a3 x + a1)^2 (deg 5)
            int Tarr[14] = {};
            Tarr[5] = ELL_ - 1;
            Tarr[4] = mod_norm(a4 * a4 - 2 * a3);
            Tarr[3] = mod_norm(2 * a4 * a2 - (2 * a1 + a3 * a3));
            Tarr[2] = mod_norm(2 * a4 * a0 + a2 * a2 - 2 * a3 * a1);
            Tarr[1] = mod_norm(2 * a2 * a0 - a1 * a1);
            Tarr[0] = a0 * a0 % ELL_;
            if (!squarefree_raw(Tarr, 5)) continue; // zeta=1 type impossible
            // asq = A^2 coefficients (deg 10), reduced.
            int asq[11] = {};
            for (int i = 0; i <= 5; i++)
                for (int j = 0; j <= 5; j++)
                    asq[i + j] += acoef[i] * acoef[j];
            for (int t = 0; t <= 10; t++) asq[t] %= ELL_;
            auto get = [&](int t) { return (t >= 0 && t <= 10) ? asq[t] : 0; };
            // N_j = alphaN[j] + h0*betaN[j], D_j = alphaD[j] + h0*betaD[j]
            int alphaN[7], betaN[7], alphaD[7], betaD[7];
            for (int j = 0; j <= 6; j++) {
                alphaN[j] = mod_norm(get(2*j-2) + h2 * get(2*j-1) + h1 * get(2*j));
                betaN[j] = get(2*j+1);
                alphaD[j] = mod_norm(-(get(2*j-3) + h2 * get(2*j-2) + h1 * get(2*j-1)));
                betaD[j] = mod_norm(-get(2*j));
            }
            // Forward-difference tables for rn(h0)=Res(N,N'), rd(h0)=Res(D,D'),
            // polynomials in h0 of degree <=10 (see header).
            int diffN[11], diffD[11];
            for (int x = 0; x <= 10; x++) {
                int Nv[7], Dv[7];
                for (int j = 0; j <= 6; j++) {
                    Nv[j] = mod_norm(alphaN[j] + x * betaN[j]);
                    Dv[j] = mod_norm(alphaD[j] + x * betaD[j]);
                }
                diffN[x] = resultant6(Nv);
                diffD[x] = resultant6(Dv);
            }
            for (int k = 1; k <= 10; k++)
                for (int i = 10; i >= k; i--) {
                    diffN[i] = mod_norm(diffN[i] - diffN[i-1]);
                    diffD[i] = mod_norm(diffD[i] - diffD[i-1]);
                }
            // diffN[k] = Delta^k rn(0); stepping h0 -> h0+1 adds diff[k+1].
            for (int h0 = 0; h0 < ELL_; h0++) {
                if (h0 >= 1 && s_ok[h0]) {
                    int rn = diffN[0], rd = diffD[0];
                    int N0 = mod_norm(alphaN[0] + h0 * betaN[0]);
                    int D0 = mod_norm(h0 * betaD[0]); // alphaD[0]=0, D0=-h0*a0^2 != 0
                    if (rn != 0 && rd != 0 && N0 != 0) {
                        long long rho = (long long)N0 * N0 % ELL_ * N0 % ELL_ * rn % ELL_ * rn % ELL_;
                        long long den = (long long)D0 * rd % ELL_ * rd % ELL_;
                        rho = rho * INV_[den] % ELL_;
                        if (pow4[rho] == 1) {
                            // Full candidate: build N, D, xN^2, D^2.
                            int Nv[14] = {}, Dv[14] = {};
                            for (int j = 0; j <= 6; j++) {
                                Nv[j] = mod_norm(alphaN[j] + h0 * betaN[j]);
                                Dv[j] = mod_norm(alphaD[j] + h0 * betaD[j]);
                            }
                            int xn2[14] = {}, d2[14] = {};
                            for (int i = 0; i <= 6; i++)
                                for (int j = 0; j <= 6; j++) {
                                    xn2[i + j + 1] += Nv[i] * Nv[j];
                                    d2[i + j] += Dv[i] * Dv[j];
                                }
                            for (int t = 0; t <= 13; t++) { xn2[t] %= ELL_; d2[t] %= ELL_; }
                            int kz[3], partial = 0;
                            bool ok = true;
                            for (int zi = 0; zi < 3 && ok; zi++) {
                                ok = zeta_check(xn2, d2, zetas_other[zi], partial, kz[zi]);
                                if (ok) {
                                    partial += kz[zi];
                                    if (zi == 1 && partial == 0) ok = false; // max total < 12
                                }
                            }
                            if (ok && partial != 7) ok = false;
                            if (ok) { // zeta=1 via S,T coprime (squarefree hoisted)
                                int Sarr[14] = {};
                                for (int i = 0; i < 4; i++) Sarr[i] = Scoef[h0][i];
                                if (gcd_raw(Sarr, 3, Tarr, 5, nullptr) != 0) ok = false;
                            }
                            if (ok && gcd_raw(Nv, 6, Dv, 6, nullptr) != 0) ok = false;
                            if (ok) counts_[5][kz[0]][kz[1]][kz[2]]++;
                        }
                    }
                }
                if (h0 + 1 < ELL_)
                    for (int k = 0; k < 10; k++) {
                        diffN[k] += diffN[k+1]; if (diffN[k] >= ELL_) diffN[k] -= ELL_;
                        diffD[k] += diffD[k+1]; if (diffD[k] >= ELL_) diffD[k] -= ELL_;
                    }
            }
        }
    }
}
#endif // USE_RHO

int main(int argc, char** argv) {
    if (argc < 6) { cerr << "usage: p13lift_fast5 p ell k shard_begin shard_end [a0_begin a0_end]\n"; return 1; }
    P_ = atoi(argv[1]); (void)argv[2]; K_ = atoi(argv[3]);
    long long shard_begin = atoll(argv[4]);
    long long shard_end = atoll(argv[5]);
    int a0_begin = argc > 6 ? atoi(argv[6]) : 0;
    int a0_end = argc > 7 ? atoi(argv[7]) : ELL_;
    M_ = (P_ - 1) / 2; D_ = P_ - 2 * K_;
    for (int i = 1; i < ELL_; i++)
        for (int j = 1; j < ELL_; j++) if (i * j % ELL_ == 1) INV_[i] = j;
    int ivalue = -1;
    for (int i = 0; i < ELL_; i++) if (i * i % ELL_ == ELL_ - 1) { ivalue = i; break; }
    if (ivalue < 0) { cerr << "i not in F_ell\n"; return 1; }
    int zetas[4] = {1, ELL_ - 1, ivalue, ELL_ - ivalue};
    int e = P_ - K_ - 1; // free coefficients
    long long total = 1;
    for (int i = 0; i < e; i++) total *= ELL_;
    cerr << "p=" << P_ << " ell=" << ELL_ << " k=" << K_ << " d=" << D_
         << " candidates=" << total << " shards=" << shard_begin << ".." << shard_end
         << " i=" << ivalue << "\n";
    auto t0 = chrono::steady_clock::now();
    long long tested = 0;
    int nthreads = 1;
    int shard_digits = min(e, 2);
    long long nshards = 1;
    for (int i = 0; i < shard_digits; i++) nshards *= ELL_;
    if (shard_begin < 0 || shard_end > nshards || shard_begin >= shard_end) {
        cerr << "bad shard range, nshards=" << nshards << "\n"; return 1;
    }
    bool specialized = false;
#ifdef USE_RHO
    specialized = (P_ == 13 && K_ == 5 && ELL_ >= 13 && ELL_ <= 47);
#endif
    if ((a0_begin != 0 || a0_end != ELL_) && !specialized) {
        cerr << "a0 range only supported on specialized path\n"; return 1;
    }
    if (a0_begin < 0 || a0_end > ELL_ || a0_begin >= a0_end) {
        cerr << "bad a0 range\n"; return 1;
    }
    if (specialized) {
#ifdef USE_RHO
        run_specialized(shard_begin, shard_end, a0_begin, a0_end, ivalue, tested);
#endif
    } else {
        long long local[8][8][8][8] = {};
        for (long long shard = shard_begin; shard < shard_end; shard++) {
            // digits: [0..D_-1] = h_{D_-1}..h_0 ; [D_..e-1] = a_{K_-2}..a_0
            int digits[16] = {};
            long long s = shard;
            for (int i = 0; i < shard_digits; i++) { digits[i] = s % ELL_; s /= ELL_; }
            long long shard_size = total / nshards;
            long long this_run = shard_size;
            for (long long cand = 0; cand < this_run; cand++) {
                tested++;
                // build H, A
                int hcoef[16] = {}, acoef[16] = {};
                hcoef[D_] = 1;
                for (int j = 0; j < D_; j++) hcoef[D_ - 1 - j] = digits[j];
                acoef[K_] = 1;
                if (K_ >= 1) acoef[K_ - 1] = mod_norm((-1 - hcoef[D_ - 1]) * INV_[2]);
                for (int j = 0; j + 1 < K_; j++) acoef[K_ - 2 - j] = digits[D_ + j];
                // Q = H * A^2
                int asq[32] = {}, q[32] = {};
                for (int i = 0; i <= K_; i++) if (acoef[i])
                    for (int j = 0; j <= K_; j++) if (acoef[j])
                        asq[i+j] += acoef[i] * acoef[j];
                for (int i = 0; i <= D_; i++) if (hcoef[i])
                    for (int j = 0; j <= 2 * K_; j++) if (asq[j])
                        q[i+j] += hcoef[i] * asq[j];
                Poly N, Dd;
                memset(N.c, 0, sizeof(N.c)); memset(Dd.c, 0, sizeof(Dd.c));
                N.deg = M_; Dd.deg = M_;
                for (int j = 0; j <= M_; j++) {
                    N.c[j] = q[2*j + 1] % ELL_;
                    Dd.c[j] = mod_norm(-(q[2*j] % ELL_));
                }
                trim(N); trim(Dd);
                bool ok = (N.deg == M_ && Dd.deg == M_ && N.c[0] != 0 && Dd.c[0] != 0);
                int label[4] = {-1,-1,-1,-1};

                #ifdef USE_RHO
                if (ok) {
                    int rn = poly_resultant(N, poly_deriv(N));
                    int rd = poly_resultant(Dd, poly_deriv(Dd));
                    if (rn == 0 || rd == 0) ok = false;
                    else {
                        long long rho = (long long)N.c[0]*N.c[0]%ELL_*N.c[0]%ELL_*rn%ELL_*rn%ELL_;
                        long long den = (long long)Dd.c[0]*rd%ELL_*rd%ELL_;
                        rho = rho * INV_[den] % ELL_;
                        long long rho2 = rho*rho%ELL_;
                        if (rho2*rho2%ELL_ != 1) ok = false;
                    }
                }
                #endif
                if (ok && poly_gcd(N, Dd).deg > 0) ok = false;
                if (ok && !squarefree_poly(N)) ok = false;
                if (ok && !squarefree_poly(Dd)) ok = false;
                if (ok) {
                    // x N^2 and D^2
                    int xn2[32] = {}, d2[32] = {};
                    for (int i = 0; i <= M_; i++) if (N.c[i])
                        for (int j = 0; j <= M_; j++) if (N.c[j])
                            xn2[i+j+1] = (xn2[i+j+1] + N.c[i] * N.c[j]) % ELL_;
                    for (int i = 0; i <= M_; i++) if (Dd.c[i])
                        for (int j = 0; j <= M_; j++) if (Dd.c[j])
                            d2[i+j] = (d2[i+j] + Dd.c[i] * Dd.c[j]) % ELL_;
                    int sum = 0;
                    for (int zi = 0; zi < 4 && ok; zi++) {
                        Poly Pp; memset(Pp.c, 0, sizeof(Pp.c)); Pp.deg = P_;
                        for (int i = 0; i <= P_; i++)
                            Pp.c[i] = mod_norm(xn2[i] - zetas[zi] * d2[i]);
                        trim(Pp);
                        if (Pp.deg != P_) { ok = false; break; }
                        Poly G = poly_gcd(Pp, poly_deriv(Pp));
                        int kz = G.deg;
                        if (kz < 0) kz = 0;
                        if (!squarefree_poly(G)) { ok = false; break; }
                        Poly quot = poly_div(Pp, G);
                        if (!squarefree_poly(quot)) { ok = false; break; }
                        label[zi] = kz; sum += kz;
                    }
                    if (ok && (sum != P_ - 1 || label[0] != K_)) ok = false;
                }
                if (ok) local[label[0]][label[1]][label[2]][label[3]]++;
                // odometer increment on digits[shard_digits..e-1]
                int pos = shard_digits;
                while (pos < e) {
                    if (++digits[pos] < ELL_) break;
                    digits[pos] = 0; pos++;
                }
            }
        }
        for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++)
            for (int c = 0; c < 8; c++) for (int d = 0; d < 8; d++)
                counts_[a][b][c][d] += local[a][b][c][d];
    }
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    cout << "tested=" << tested << " time=" << sec << "s threads=" << nthreads
         << " rate_per_core=" << (sec > 0 ? tested / sec / nthreads : 0) << "/s\n";
    for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++)
        for (int c = 0; c < 8; c++) for (int d = 0; d < 8; d++)
            if (counts_[a][b][c][d])
                cout << a << b << c << d << ": " << counts_[a][b][c][d] << "\n";
    return 0;
}
