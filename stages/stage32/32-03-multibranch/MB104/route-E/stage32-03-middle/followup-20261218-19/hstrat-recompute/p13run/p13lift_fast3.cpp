// Independent single-lift enumeration of F_ell legs (odd-function lift).
// Leg f = x N(x)^2 / D(x)^2, N,D monic degree m=(p-1)/2.
// Fix k = k_1 (ramification over 1). Then y N(y^2) - D(y^2) = H(y) A(y)^2
// with H monic degree d=p-2k, A monic degree k, and a_{k-1}=(-1-h_{d-1})/2
// (D monic). Free coefficients: h_{d-1}..h_0, a_{k-2}..a_0 : ell^(p-k-1)
// candidates. Each candidate is tested directly: N,D squarefree, coprime,
// N(0)D(0)!=0, and for each zeta in {1,-1,i,-i}, P_zeta=xN^2-zeta D^2 has
// type (2^k_zeta,1^(p-2k_zeta)) exactly (gcd(P,P') degree k_zeta, squarefree,
// and P/gcd squarefree), with sum k_zeta = p-1 and k_1 = k.
// Usage: p13lift_shard p ell k shard_begin shard_end
// Shard = first two free digits, nshards=ell^2. Single thread.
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
int mod_norm(int x) { x %= ELL_; if (x < 0) x += ELL_; return x; }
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
    long long result = 1;
    while (B.deg > 0) {
        if (A.deg < B.deg) {
            if ((A.deg & 1) && (B.deg & 1)) result = ELL_ - result;
            swap(A, B);
        }
        Poly R = poly_mod(A, B);
        if (R.deg < 0) return 0;
        int lc = B.c[B.deg];
        for (int i = 0; i < A.deg - R.deg; i++) result = result * lc % ELL_;
        A = B; B = R;
    }
    if (B.deg < 0) return 0;
    for (int i = 0; i < A.deg; i++) result = result * B.c[0] % ELL_;
    return (int)result;
}
// Fast resultant for small degrees, raw arrays, no Poly copies.
// Same Euclidean algorithm / sign convention as poly_resultant.
int fast_resultant(const Poly& A0, const Poly& B0) {
    int A[16], B[16];
    int da = A0.deg, db = B0.deg;
    for (int i = 0; i <= da; i++) A[i] = A0.c[i];
    for (int i = 0; i <= db; i++) B[i] = B0.c[i];
    long long result = 1;
    while (db > 0) {
        if (da < db) {
            if ((da & 1) && (db & 1)) result = ELL_ - result;
            int tmp[16]; memcpy(tmp, A, sizeof(tmp)); memcpy(A, B, sizeof(tmp)); memcpy(B, tmp, sizeof(tmp));
            swap(da, db);
        }
        // R = A mod B in place in A
        int inv_lead = INV_[mod_norm(B[db])];
        int dr = da;
        while (dr >= db && dr >= 0) {
            int lead = mod_norm(A[dr]);
            if (lead == 0) { A[dr] = 0; dr--; continue; }
            int coef = lead * inv_lead % ELL_;
            int shift = dr - db;
            for (int i = 0; i < db; i++) A[i + shift] -= coef * B[i];
            A[dr] = 0; dr--;
            while (dr >= 0 && mod_norm(A[dr]) == 0) { A[dr] = 0; dr--; }
        }
        if (dr < 0) return 0;
        int lc = mod_norm(B[db]);
        for (int i = 0; i < da - dr; i++) result = result * lc % ELL_;
        // A,B = B,R
        int R[16]; for (int i = 0; i <= dr; i++) R[i] = mod_norm(A[i]);
        memcpy(A, B, sizeof(A)); da = db;
        memcpy(B, R, sizeof(B)); db = dr;
    }
    if (db < 0) return 0;
    int b0 = mod_norm(B[0]);
    for (int i = 0; i < da; i++) result = result * b0 % ELL_;
    return (int)result;
}
bool squarefree_poly(const Poly& a) {
    if (a.deg <= 0) return true;
    return poly_gcd(a, poly_deriv(a)).deg == 0;
}

int main(int argc, char** argv) {
    if (argc < 6) { cerr << "usage: p13lift_shard p ell k shard_begin shard_end\n"; return 1; }
    P_ = atoi(argv[1]); (void)argv[2]; K_ = atoi(argv[3]);
    long long shard_begin = atoll(argv[4]);
    long long shard_end = atoll(argv[5]);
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
    // counts by label digits (k1,k-1,ki,k-i), each 0..6
    static long long counts[8][8][8][8];
    long long tested = 0;
    int nthreads = 1;
    int shard_digits = min(e, 2);
    long long nshards = 1;
    for (int i = 0; i < shard_digits; i++) nshards *= ELL_;
    if (shard_begin < 0 || shard_end > nshards || shard_begin >= shard_end) {
        cerr << "bad shard range, nshards=" << nshards << "\n"; return 1;
    }
    {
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
                    int rn = fast_resultant(N, poly_deriv(N));
                    int rd = fast_resultant(Dd, poly_deriv(Dd));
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
                counts[a][b][c][d] += local[a][b][c][d];
    }
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    cout << "tested=" << tested << " time=" << sec << "s threads=" << nthreads
         << " rate_per_core=" << (sec > 0 ? tested / sec / nthreads : 0) << "/s\n";
    for (int a = 0; a < 8; a++) for (int b = 0; b < 8; b++)
        for (int c = 0; c < 8; c++) for (int d = 0; d < 8; d++)
            if (counts[a][b][c][d])
                cout << a << b << c << d << ": " << counts[a][b][c][d] << "\n";
    return 0;
}
