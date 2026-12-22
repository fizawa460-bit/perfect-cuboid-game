// Independent double-lift enumeration for p=13, k1=4 (c10-style, self-implemented
// from the method description in RESULTS.md sec.23).
// Leg f = x N(x)^2 / D(x)^2, N,D monic degree 6.
// Q_z(u) = u N(z u^2) - D(z u^2);  x N^2 - z D^2 = -z Q_z(u) Q_z(-u) (x = z u^2).
// k_z = deg gcd factor: Q_z = H_z B_z^2, deg B_z = k_z.
// Fix A = B_1 (monic deg 4) and B = B_{z2} (monic deg b, z2 in {-1,i,-i}).
// Then H_1 has 4 free coefficients h0..h3 (h4 = -1-2a3 from D monic, h5=1),
// G = H_1 A^2 gives N[t]=G[2t+1], D[t]=-G[2t], and Q_{z2} is affine in h.
// Condition B^2 | Q_{z2}  <=>  Q mod B = 0 and Q' mod B = 0 (B squarefree):
// 2b linear equations in h0..h3. Solve; enumerate solution space if singular;
// full type check on every solution. Count labels with k1=4, k_{z2}=b exactly.
// Usage: c10lift ell zeta_index b bshard_begin bshard_end
//   zeta_index: 0=-1, 1=i, 2=-i ; shard over B index in [0, ell^b)
//
// FAST b=3 variant (2026-12-19): same mathematics, same output format.
// For b=3 the inner (A,B) loop is specialized:
//  - aug build: 36 dot products (6 rows x 6 slots) accumulated together
//    over m=0..8 with weights laid out [m][36]; mod via lookup table.
//  - elimination: forward elimination only, rows 0..4 first, row 5 deferred
//    (row 4 inconsistency, ~36/37 of pairs, exits before touching row 5);
//    back-substitution only for the consistent pairs.
//  - if any diagonal pivot is 0 (rank-deficient / permuted case, ~10%),
//    falls back to the original generic RREF code on the unmodified aug,
//    so singular-case statistics and solution enumeration are unchanged.
// b != 3 uses the original generic path unchanged.
// Requires ELLC <= 41 for the mod table range (covers ell 17/29/37).
// Build: g++ -O3 -DELLC=37 -o c10_37.new c10lift_fast_b3.cpp
// (-march=native optional; AVX2 inner loop is dispatched at runtime.
//  Deploy by atomic rename over c10_37, never in-place copy.)
#include <bits/stdc++.h>
using namespace std;
#ifndef ELLC
#define ELLC 17
#endif
const int ELL_ = ELLC;
static_assert(ELLC <= 41, "mod table range assumes ELLC <= 41");
int INV_[128];
// MODTAB_[x + 16384] = x mod ELL_ for x in [-16384, 16383]; filled in main.
uint8_t MODTAB_[32768];
inline int mod_tab(int x) { return MODTAB_[x + 16384]; }
int mod_norm(int x) { x %= ELL_; if (x < 0) x += ELL_; return x; }

struct Poly {
    int c[16]; int deg;
    Poly(int v = 0) { memset(c, 0, sizeof(c)); c[0] = v; deg = v ? 0 : -1; }
};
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
        a.c[a.deg] = 0; a.deg--;
        while (a.deg >= 0 && mod_norm(a.c[a.deg]) == 0) { a.c[a.deg] = 0; a.deg--; }
    }
    for (int i = 0; i <= a.deg; i++) a.c[i] = mod_norm(a.c[i]);
    return a;
}
Poly poly_div(Poly a, const Poly& b) {
    Poly q; q.deg = max(-1, a.deg - b.deg); memset(q.c, 0, sizeof(q.c));
    int inv_lead = INV_[b.c[b.deg]];
    while (a.deg >= b.deg && a.deg >= 0) {
        int lead = mod_norm(a.c[a.deg]);
        if (lead == 0) { a.c[a.deg] = 0; a.deg--; continue; }
        int coef = lead * inv_lead % ELL_;
        int shift = a.deg - b.deg;
        q.c[shift] = coef;
        for (int i = 0; i < b.deg; i++) a.c[i + shift] -= coef * b.c[i];
        a.c[a.deg] = 0; a.deg--;
        while (a.deg >= 0 && mod_norm(a.c[a.deg]) == 0) { a.c[a.deg] = 0; a.deg--; }
    }
    trim(q);
    return q;
}
Poly poly_gcd(Poly a, Poly b) {
    while (b.deg >= 0) { Poly r = poly_mod(a, b); a = b; b = r; }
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
bool squarefree_poly(const Poly& a) {
    if (a.deg <= 0) return true;
    return poly_gcd(a, poly_deriv(a)).deg == 0;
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
// A valid as B_z factor of a genuine leg: monic, A(0)!=0, squarefree,
// no root pair c,-c (else N,D share root c^2 resp. z c^2).
bool valid_factor(const Poly& A) {
    if (A.c[0] == 0) return false;
    if (!squarefree_poly(A)) return false;
    Poly Am; memset(Am.c, 0, sizeof(Am.c)); Am.deg = A.deg;
    for (int i = 0; i <= A.deg; i++) Am.c[i] = (i % 2 == 0) ? A.c[i] : mod_norm(-A.c[i]);
    return poly_gcd(A, Am).deg == 0;
}

int ZETAS_[4];
long long counts_[8][8][8][8];
long long stat_pairs = 0, stat_singular = 0, stat_solutions = 0, stat_fullcheck = 0;
int stat_dim[5] = {0,0,0,0,0};

// Full leg check from H1 coeffs h[0..5] and A2 = A^2 coeffs a2[0..8].
// Returns label digits or false. Require k1=4 and k_{zidx}=b.
bool full_check(const int h[6], const int a2[9], int zidx, int b, int label[4]) {
    stat_fullcheck++;
    int g[14] = {};
    for (int i = 0; i <= 5; i++) if (h[i])
        for (int j = 0; j <= 8; j++) if (a2[j]) g[i+j] += h[i] * a2[j];
    Poly N, Dd; memset(N.c,0,sizeof(N.c)); memset(Dd.c,0,sizeof(Dd.c));
    N.deg = 6; Dd.deg = 6;
    for (int t = 0; t <= 6; t++) {
        N.c[t] = mod_norm(g[2*t+1]);
        Dd.c[t] = mod_norm(-g[2*t]);
    }
    trim(N); trim(Dd);
    if (N.deg != 6 || Dd.deg != 6 || N.c[0] == 0 || Dd.c[0] == 0) return false;
    {   // rho^4 = 1 necessary condition (critical values are 4th roots of 1)
        int rn = poly_resultant(N, poly_deriv(N));
        int rd = poly_resultant(Dd, poly_deriv(Dd));
        if (rn == 0 || rd == 0) return false;
        long long rho = (long long)N.c[0]*N.c[0]%ELL_*N.c[0]%ELL_*rn%ELL_*rn%ELL_;
        long long den = (long long)Dd.c[0]*rd%ELL_*rd%ELL_;
        rho = rho * INV_[den] % ELL_;
        long long rho2 = rho*rho%ELL_;
        if (rho2*rho2%ELL_ != 1) return false;
    }
    if (poly_gcd(N, Dd).deg > 0) return false;
    if (!squarefree_poly(N) || !squarefree_poly(Dd)) return false;
    int xn2[16] = {}, d2[16] = {};
    for (int i = 0; i <= 6; i++) if (N.c[i])
        for (int j = 0; j <= 6; j++) if (N.c[j]) xn2[i+j+1] += N.c[i] * N.c[j];
    for (int i = 0; i <= 6; i++) if (Dd.c[i])
        for (int j = 0; j <= 6; j++) if (Dd.c[j]) d2[i+j] += Dd.c[i] * Dd.c[j];
    int sum = 0;
    for (int zi = 0; zi < 4; zi++) {
        Poly Pp; memset(Pp.c,0,sizeof(Pp.c)); Pp.deg = 13;
        for (int i = 0; i <= 13; i++) Pp.c[i] = mod_norm(xn2[i] - ZETAS_[zi] * d2[i]);
        trim(Pp);
        if (Pp.deg != 13) return false;
        Poly G = poly_gcd(Pp, poly_deriv(Pp));
        int kz = max(0, G.deg);
        if (!squarefree_poly(G)) return false;
        Poly quot = poly_div(Pp, G);
        if (!squarefree_poly(quot)) return false;
        label[zi] = kz; sum += kz;
    }
    return sum == 12 && label[0] == 4 && label[zidx] == b;
}

struct Ainfo { uint8_t a2[9]; uint8_t h4; };
struct Binfo {
    // weights: for j=0..3 (Gj), base0 (u^5 A2), base1 (u^4 A2):
    //   R weights wr[6][9][b], S weights ws[6][9][b] flattened [6*9*3]
    uint8_t wr[6*9*3];
    uint8_t ws[6*9*3];
};

// b=3 weights: w[m][r*6+sl], m=0..8 (a2 index), r=0..5 rows
// (R0,R1,R2,S0,S1,S2), sl=0..3 columns h0..h3, sl=4 shift5 (coef 1),
// sl=5 shift4 (coef h4); rhs[r] = -(acc[r*6+4] + h4*acc[r*6+5]).
struct Binfo3 { uint8_t w[9][36]; };

// Original generic RREF path on a 6x5 aug (b=3), used as fallback when a
// diagonal pivot vanishes. Identical logic to the generic loop below.
void solve_generic_b3(int aug[6][5], const int a2[9], int h4, int zidx) {
    const int b = 3, nrows = 6;
    int pivot_col[6]; for (int r = 0; r < 6; r++) pivot_col[r] = -1;
    int rank = 0;
    for (int col = 0; col < 4 && rank < nrows; col++) {
        int sel = -1;
        for (int r = rank; r < nrows; r++) if (aug[r][col] % ELL_ != 0) { sel = r; break; }
        if (sel < 0) continue;
        for (int c = 0; c < 5; c++) swap(aug[sel][c], aug[rank][c]);
        int inv = INV_[mod_norm(aug[rank][col])];
        for (int c = col; c < 5; c++) aug[rank][c] = mod_norm(aug[rank][c]) * inv % ELL_;
        for (int r = 0; r < nrows; r++) if (r != rank && mod_norm(aug[r][col]) != 0) {
            int f = mod_norm(aug[r][col]);
            for (int c = col; c < 5; c++)
                aug[r][c] = mod_norm(aug[r][c] - f * aug[rank][c]);
        }
        pivot_col[rank] = col;
        rank++;
    }
    bool inconsistent = false;
    for (int r = rank; r < nrows; r++) if (mod_norm(aug[r][4]) != 0) inconsistent = true;
    if (inconsistent) return;
    int dim = 4 - rank;
    if (dim > 0) { stat_singular++; stat_dim[dim]++; }
    bool is_pivot[4] = {false,false,false,false};
    for (int r = 0; r < rank; r++) is_pivot[pivot_col[r]] = true;
    int free_cols[4], nfree = 0;
    for (int c = 0; c < 4; c++) if (!is_pivot[c]) free_cols[nfree++] = c;
    long long nsol = 1; for (int i = 0; i < dim; i++) nsol *= ELL_;
    for (long long sol = 0; sol < nsol; sol++) {
        int h[6] = {0,0,0,0,h4,1};
        long long s = sol;
        int tval[4] = {0,0,0,0};
        for (int i = 0; i < nfree; i++) { tval[free_cols[i]] = s % ELL_; s /= ELL_; }
        for (int c = 0; c < 4; c++) h[c] = tval[c];
        for (int r = 0; r < rank; r++) {
            int val = mod_norm(aug[r][4]);
            for (int i = 0; i < nfree; i++)
                val = mod_norm(val - mod_norm(aug[r][free_cols[i]]) * tval[free_cols[i]]);
            h[pivot_col[r]] = val;
        }
        stat_solutions++;
        int label[4];
        if (full_check(h, a2, zidx, b, label))
            counts_[label[0]][label[1]][label[2]][label[3]]++;
    }
}

inline void build_aug(const int acc[36], int h4, int aug[6][5]) {
    for (int r = 0; r < 6; r++) {
        const int* ac = &acc[r * 6];
        aug[r][0] = mod_tab(ac[0]);
        aug[r][1] = mod_tab(ac[1]);
        aug[r][2] = mod_tab(ac[2]);
        aug[r][3] = mod_tab(ac[3]);
        aug[r][4] = mod_tab(-(ac[4] + h4 * mod_tab(ac[5])));
    }
}

// Templated so an AVX2-target instantiation can coexist with a generic one;
// process_b3() below dispatches at runtime, so plain -O3 builds still get
// the vectorized inner loop on AVX2 machines.
template<int AVX>
void process_b3_t(const vector<Ainfo>& Alist, const vector<Binfo3>& Blist, int zidx) {
    for (const Ainfo& A : Alist) {
        int a2[9]; for (int i = 0; i < 9; i++) a2[i] = A.a2[i];
        const int h4 = A.h4;
        for (const Binfo3& B : Blist) {
            stat_pairs++;
            int acc[36] = {};
            for (int m = 0; m < 9; m++) {
                int am = a2[m];
                if (!am) continue;
                const uint8_t* w = B.w[m];
                for (int k = 0; k < 36; k++) acc[k] += am * w[k];
            }
            int aug[6][5];
            build_aug(acc, h4, aug);
            // Forward elimination, rows 0..4, diagonal pivots.
            bool ok = true;
            for (int p = 0; p < 4; p++) {
                int piv = aug[p][p];
                if (piv == 0) { ok = false; break; }
                int inv = INV_[piv];
                for (int c = p + 1; c < 5; c++) aug[p][c] = mod_tab(aug[p][c] * inv);
                aug[p][p] = 1;
                for (int r = p + 1; r < 5; r++) {
                    int f = aug[r][p];
                    if (!f) continue;
                    for (int c = p + 1; c < 5; c++)
                        aug[r][c] = mod_tab(aug[r][c] - f * aug[p][c]);
                    aug[r][p] = 0;
                }
            }
            if (!ok) {  // rebuild unmodified aug for the generic path
                int aug0[6][5];
                build_aug(acc, h4, aug0);
                solve_generic_b3(aug0, a2, h4, zidx);
                continue;
            }
            if (aug[4][4] != 0) continue;  // inconsistent (the common case)
            // Deferred row 5: reduce by pivot rows 0..3.
            for (int p = 0; p < 4; p++) {
                int f = aug[5][p];
                if (!f) continue;
                for (int c = p + 1; c < 5; c++)
                    aug[5][c] = mod_tab(aug[5][c] - f * aug[p][c]);
                aug[5][p] = 0;
            }
            if (aug[5][4] != 0) continue;  // inconsistent
            // Unique solution by back-substitution.
            int h[6] = {0, 0, 0, 0, h4, 1};
            h[3] = aug[3][4];
            h[2] = mod_tab(aug[2][4] - aug[2][3] * h[3]);
            h[1] = mod_tab(aug[1][4] - aug[1][2] * h[2] - aug[1][3] * h[3]);
            h[0] = mod_tab(aug[0][4] - aug[0][1] * h[1] - aug[0][2] * h[2]
                           - aug[0][3] * h[3]);
            stat_solutions++;
            int label[4];
            if (full_check(h, a2, zidx, 3, label))
                counts_[label[0]][label[1]][label[2]][label[3]]++;
        }
    }
}

template void process_b3_t<0>(const vector<Ainfo>&, const vector<Binfo3>&, int);
#if defined(__x86_64__) && defined(__GNUC__)
template __attribute__((target("avx2")))
void process_b3_t<1>(const vector<Ainfo>&, const vector<Binfo3>&, int);
#endif
void process_b3(const vector<Ainfo>& Alist, const vector<Binfo3>& Blist, int zidx) {
#if defined(__x86_64__) && defined(__GNUC__)
    if (__builtin_cpu_supports("avx2")) { process_b3_t<1>(Alist, Blist, zidx); return; }
#endif
    process_b3_t<0>(Alist, Blist, zidx);
}

void print_results(chrono::steady_clock::time_point t0) {
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    cout << "pairs=" << stat_pairs << " singular_consistent=" << stat_singular
         << " dim1=" << stat_dim[1] << " dim2=" << stat_dim[2]
         << " dim3=" << stat_dim[3] << " dim4=" << stat_dim[4]
         << " solutions=" << stat_solutions << " fullcheck=" << stat_fullcheck
         << " time=" << sec << "s pair_rate=" << (sec>0?stat_pairs/sec:0) << "/s\n";
    for (int a = 0; a < 8; a++) for (int bb = 0; bb < 8; bb++)
        for (int c = 0; c < 8; c++) for (int d = 0; d < 8; d++)
            if (counts_[a][bb][c][d])
                cout << a << bb << c << d << ": " << counts_[a][bb][c][d] << "\n";
}

int main(int argc, char** argv) {
    if (argc < 6) { cerr << "usage: c10lift ell zeta_index b bshard_begin bshard_end\n"; return 1; }
    int zeta_index = atoi(argv[2]);
    int b = atoi(argv[3]);
    long long bbegin = atoll(argv[4]), bend = atoll(argv[5]);
    for (int i = 1; i < ELL_; i++)
        for (int j = 1; j < ELL_; j++) if (i * j % ELL_ == 1) INV_[i] = j;
    for (int i = 0; i < 32768; i++) MODTAB_[i] = mod_norm(i - 16384);
    int ivalue = -1;
    for (int i = 0; i < ELL_; i++) if (i * i % ELL_ == ELL_ - 1) { ivalue = i; break; }
    if (ivalue < 0) { cerr << "i not in F_ell\n"; return 1; }
    ZETAS_[0] = 1; ZETAS_[1] = ELL_ - 1; ZETAS_[2] = ivalue; ZETAS_[3] = ELL_ - ivalue;
    int z2 = ZETAS_[zeta_index + 1];
    int zidx = zeta_index + 1;
    // scale[n]: Q coeff from G coeff: q[2t]=g[2t] z^t, q[2t+1]=g[2t+1] z^t
    int scale[14];
    { int zp = 1; for (int t = 0; t <= 6; t++) { scale[2*t] = zp; scale[2*t+1] = zp; zp = zp * z2 % ELL_; } }
    auto t0 = chrono::steady_clock::now();
    // valid A list
    vector<Ainfo> Alist;
    long long nA_total = 1; for (int i = 0; i < 4; i++) nA_total *= ELL_;
    for (long long idx = 0; idx < nA_total; idx++) {
        int a[5]; long long s = idx;
        for (int i = 0; i < 4; i++) { a[i] = s % ELL_; s /= ELL_; }
        a[4] = 1;
        Poly A; memset(A.c,0,sizeof(A.c)); A.deg = 4;
        for (int i = 0; i <= 4; i++) A.c[i] = a[i];
        if (!valid_factor(A)) continue;
        Ainfo info;
        int a2[9] = {};
        for (int i = 0; i <= 4; i++) if (a[i])
            for (int j = 0; j <= 4; j++) if (a[j]) a2[i+j] += a[i] * a[j];
        for (int i = 0; i < 9; i++) info.a2[i] = a2[i] % ELL_;
        info.h4 = mod_norm(-1 - 2 * a[3]);
        Alist.push_back(info);
    }
    if (b == 3) {
        long long nB_total = (long long)ELL_ * ELL_ * ELL_;
        if (bbegin < 0 || bend > nB_total || bbegin >= bend) { cerr << "bad B shard range\n"; return 1; }
        vector<Binfo3> Blist;
        for (long long idx = bbegin; idx < bend; idx++) {
            int bc[4]; long long s = idx;
            for (int i = 0; i < 3; i++) { bc[i] = s % ELL_; s /= ELL_; }
            bc[3] = 1;
            Poly B; memset(B.c,0,sizeof(B.c)); B.deg = 3;
            for (int i = 0; i <= 3; i++) B.c[i] = bc[i];
            if (!valid_factor(B)) continue;
            int w[14][3] = {};
            w[0][0] = 1;
            for (int n = 1; n < 14; n++) {
                int carry = w[n-1][2];
                w[n][2] = w[n-1][1];
                w[n][1] = w[n-1][0];
                w[n][0] = 0;
                if (carry) for (int i = 0; i < 3; i++)
                    w[n][i] = mod_norm(w[n][i] - carry * bc[i]);
            }
            Binfo3 info; memset(&info, 0, sizeof(info));
            int shifts[6] = {0, 1, 2, 3, 5, 4};
            for (int sl = 0; sl < 6; sl++) {
                int sh = shifts[sl];
                for (int m = 0; m < 9; m++) {
                    int n = m + sh;
                    for (int i = 0; i < 3; i++) {
                        info.w[m][i*6+sl]     = scale[n] * w[n][i] % ELL_;
                        info.w[m][(3+i)*6+sl] = (n == 0) ? 0
                            : (n % ELL_) * scale[n] % ELL_ * w[n-1][i] % ELL_;
                    }
                }
            }
            Blist.push_back(info);
        }
        cerr << "ell=" << ELL_ << " zeta_index=" << zeta_index << " b=" << b
             << " validA=" << Alist.size() << "/" << nA_total
             << " validB=" << Blist.size() << "/" << (bend-bbegin)
             << " pairs=" << (long long)Alist.size() * (long long)Blist.size() << "\n";
        process_b3(Alist, Blist, zidx);
        print_results(t0);
        return 0;
    }
    // valid B list in shard range
    long long nB_total = 1; for (int i = 0; i < b; i++) nB_total *= ELL_;
    if (bbegin < 0 || bend > nB_total || bbegin >= bend) { cerr << "bad B shard range\n"; return 1; }
    vector<Binfo> Blist;
    for (long long idx = bbegin; idx < bend; idx++) {
        int bc[4]; long long s = idx;
        for (int i = 0; i < b; i++) { bc[i] = s % ELL_; s /= ELL_; }
        bc[b] = 1;
        Poly B; memset(B.c,0,sizeof(B.c)); B.deg = b;
        for (int i = 0; i <= b; i++) B.c[i] = bc[i];
        if (!valid_factor(B)) continue;
        // w[n] = u^n mod B, n=0..13
        int w[14][3] = {};
        w[0][0] = 1;
        for (int n = 1; n < 14; n++) {
            int carry = (b > 0) ? w[n-1][b-1] : 0;
            for (int i = b - 1; i >= 1; i--) w[n][i] = w[n-1][i-1];
            w[n][0] = 0;
            if (carry) for (int i = 0; i < b; i++)
                w[n][i] = mod_norm(w[n][i] - carry * bc[i]);
        }
        Binfo info; memset(&info, 0, sizeof(info));
        // slot s=0..3: Gj (shift j); s=4: base0 shift5; s=5: base1 shift4
        int shifts[6] = {0, 1, 2, 3, 5, 4};
        for (int sl = 0; sl < 6; sl++) {
            int sh = shifts[sl];
            for (int m = 0; m < 9; m++) {
                int n = m + sh; // G index
                for (int i = 0; i < b; i++) {
                    info.wr[(sl*9+m)*3+i] = scale[n] * w[n][i] % ELL_;
                    info.ws[(sl*9+m)*3+i] = (n == 0) ? 0 : (n % ELL_) * scale[n] % ELL_ * w[n-1][i] % ELL_;
                }
            }
        }
        Blist.push_back(info);
    }
    cerr << "ell=" << ELL_ << " zeta_index=" << zeta_index << " b=" << b
         << " validA=" << Alist.size() << "/" << nA_total
         << " validB=" << Blist.size() << "/" << (bend-bbegin)
         << " pairs=" << (long long)Alist.size() * (long long)Blist.size() << "\n";
    int nrows = 2 * b;
    const int ABLOCK = 2048;
    for (size_t ab = 0; ab < Alist.size(); ab += ABLOCK) {
        size_t aend = min(Alist.size(), ab + ABLOCK);
        for (size_t ai = ab; ai < aend; ai++) {
            const Ainfo& A = Alist[ai];
            int a2[9]; for (int i = 0; i < 9; i++) a2[i] = A.a2[i];
            for (const Binfo& B : Blist) {
                stat_pairs++;
                // M rows: R eqs (b), S eqs (b); cols h0..h3; rhs
                int aug[6][5];
                for (int r = 0; r < nrows; r++) for (int c = 0; c < 5; c++) aug[r][c] = 0;
                for (int sl = 0; sl < 6; sl++) {
                    int coef = (sl < 4) ? 1 : (sl == 4 ? 1 : A.h4);
                    // contribution to R,S sums
                    int R[3] = {0,0,0}, S[3] = {0,0,0};
                    const uint8_t* wr = &B.wr[sl*9*3];
                    const uint8_t* ws = &B.ws[sl*9*3];
                    for (int m = 0; m < 9; m++) if (a2[m]) {
                        int am = a2[m];
                        for (int i = 0; i < b; i++) {
                            R[i] += am * wr[m*3+i];
                            S[i] += am * ws[m*3+i];
                        }
                    }
                    for (int i = 0; i < b; i++) {
                        int rv = mod_norm(R[i]) * coef % ELL_;
                        int sv = mod_norm(S[i]) * coef % ELL_;
                        if (sl < 4) { aug[i][sl] = rv; aug[b+i][sl] = sv; }
                        else {
                            aug[i][4] = mod_norm(aug[i][4] - rv);
                            aug[b+i][4] = mod_norm(aug[b+i][4] - sv);
                        }
                    }
                }
                // Gaussian elimination to reduced row echelon
                int pivot_col[6]; for (int r = 0; r < 6; r++) pivot_col[r] = -1;
                int rank = 0;
                for (int col = 0; col < 4 && rank < nrows; col++) {
                    int sel = -1;
                    for (int r = rank; r < nrows; r++) if (aug[r][col] % ELL_ != 0) { sel = r; break; }
                    if (sel < 0) continue;
                    for (int c = 0; c < 5; c++) swap(aug[sel][c], aug[rank][c]);
                    int inv = INV_[mod_norm(aug[rank][col])];
                    for (int c = col; c < 5; c++) aug[rank][c] = mod_norm(aug[rank][c]) * inv % ELL_;
                    for (int r = 0; r < nrows; r++) if (r != rank && mod_norm(aug[r][col]) != 0) {
                        int f = mod_norm(aug[r][col]);
                        for (int c = col; c < 5; c++)
                            aug[r][c] = mod_norm(aug[r][c] - f * aug[rank][c]);
                    }
                    pivot_col[rank] = col;
                    rank++;
                }
                bool inconsistent = false;
                for (int r = rank; r < nrows; r++) if (mod_norm(aug[r][4]) != 0) inconsistent = true;
                if (inconsistent) continue;
                int dim = 4 - rank;
                if (dim > 0) { stat_singular++; stat_dim[dim]++; }
                bool is_pivot[4] = {false,false,false,false};
                for (int r = 0; r < rank; r++) is_pivot[pivot_col[r]] = true;
                int free_cols[4], nfree = 0;
                for (int c = 0; c < 4; c++) if (!is_pivot[c]) free_cols[nfree++] = c;
                long long nsol = 1; for (int i = 0; i < dim; i++) nsol *= ELL_;
                for (long long sol = 0; sol < nsol; sol++) {
                    int h[6] = {0,0,0,0,A.h4,1};
                    long long s = sol;
                    int tval[4] = {0,0,0,0};
                    for (int i = 0; i < nfree; i++) { tval[free_cols[i]] = s % ELL_; s /= ELL_; }
                    for (int c = 0; c < 4; c++) h[c] = tval[c];
                    for (int r = 0; r < rank; r++) {
                        int val = mod_norm(aug[r][4]);
                        for (int i = 0; i < nfree; i++)
                            val = mod_norm(val - mod_norm(aug[r][free_cols[i]]) * tval[free_cols[i]]);
                        h[pivot_col[r]] = val;
                    }
                    stat_solutions++;
                    int label[4];
                    if (full_check(h, a2, zidx, b, label))
                        counts_[label[0]][label[1]][label[2]][label[3]]++;
                }
            }
        }
    }
    print_results(t0);
    return 0;
}
