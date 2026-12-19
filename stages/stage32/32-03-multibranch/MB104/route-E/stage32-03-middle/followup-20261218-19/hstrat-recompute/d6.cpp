// Independent recomputation of D-6 fixed counts.
// Layer: tuples (g0..g5) of involutions in S_p, gi has ks[i] transpositions,
// product g0 o g1 o ... o g5 = id, transitive, modulo simultaneous conjugation.
// g0 fixed to standard form; g2 reduced to orbit reps under centralizer of g0;
// classes within a sector canonicalised under stabilizer of the g2 rep.
// Actions: X1 = full twists on index pairs {0,1} and {3,4};
//          R2 = full twist on cluster {1,2,3} (conjugate g1,g2,g3 by g1 o g2 o g3).
#include <bits/stdc++.h>
using namespace std;
const int P = 11;
using Perm = array<uint8_t, P>;
Perm identity_perm() { Perm a; iota(a.begin(), a.end(), 0); return a; }
Perm compose(const Perm& a, const Perm& b) { // a after b
    Perm r; for (int i = 0; i < P; i++) r[i] = a[b[i]]; return r;
}
Perm inverse_perm(const Perm& a) { Perm r; for (int i = 0; i < P; i++) r[a[i]] = i; return r; }
Perm conj_perm(const Perm& h, const Perm& g) { // h g h^{-1}
    Perm hi = inverse_perm(h), r;
    for (int i = 0; i < P; i++) r[i] = h[g[hi[i]]];
    return r;
}
uint64_t pack_perm(const Perm& a) {
    uint64_t v = 0; for (int i = P - 1; i >= 0; i--) v = (v << 4) | a[i]; return v;
}
vector<Perm> involutions(int k) {
    vector<Perm> res;
    vector<int> rem(P); iota(rem.begin(), rem.end(), 0);
    vector<pair<int,int>> pairs;
    function<void(vector<int>)> rec = [&](vector<int> r) {
        if ((int)pairs.size() == k) {
            Perm perm = identity_perm();
            for (auto& pr : pairs) { perm[pr.first] = pr.second; perm[pr.second] = pr.first; }
            res.push_back(perm); return;
        }
        if ((int)r.size() < 2 * (k - (int)pairs.size())) return;
        int x = r[0];
        if ((int)r.size() - 1 >= 2 * (k - (int)pairs.size()))
            rec(vector<int>(r.begin() + 1, r.end()));
        for (size_t i = 1; i < r.size(); i++) {
            vector<int> nr;
            for (size_t j = 1; j < r.size(); j++) if (j != i) nr.push_back(r[j]);
            pairs.push_back({x, r[i]});
            rec(nr);
            pairs.pop_back();
        }
    };
    rec(rem);
    return res;
}
bool is_type(const Perm& g, int k) {
    int fixed = 0;
    for (int i = 0; i < P; i++) {
        if (g[g[i]] != i) return false;
        if (g[i] == i) fixed++;
    }
    return fixed == P - 2 * k;
}
bool transitive_tuple(const array<Perm,6>& t) {
    bool seen[P] = {}; int stack[P], sp = 0, cnt = 0;
    seen[0] = true; stack[sp++] = 0;
    while (sp) {
        int x = stack[--sp]; cnt++;
        for (auto& g : t) { int y = g[x]; if (!seen[y]) { seen[y] = true; stack[sp++] = y; } }
    }
    return cnt == P;
}
using Key = array<uint64_t,6>;
struct KeyHash {
    size_t operator()(Key const& k) const noexcept {
        size_t h = 1469598103934665603ULL;
        for (auto v : k) { h ^= v + 0x9e3779b97f4a7c15ULL; h *= 1099511628211ULL; }
        return h;
    }
};
Key canonical_key(const array<Perm,6>& t, const vector<Perm>& group) {
    Key best; best.fill(UINT64_MAX);
    for (auto& h : group) {
        Key key;
        for (int i = 0; i < 6; i++) key[i] = pack_perm(conj_perm(h, t[i]));
        if (key < best) best = key;
    }
    return best;
}

int main(int argc, char** argv) {
    if (argc != 7) { cerr << "usage: d6 k0 k1 k2 k3 k4 k5\n"; return 1; }
    int ks[6]; for (int i = 0; i < 6; i++) ks[i] = atoi(argv[i+1]);
    auto t_start = chrono::steady_clock::now();
    vector<Perm> invs[6];
    for (int i = 0; i < 6; i++) invs[i] = involutions(ks[i]);
    // g0 standard
    Perm g0 = identity_perm();
    for (int j = 0; j < ks[0]; j++) { g0[2*j] = 2*j+1; g0[2*j+1] = 2*j; }
    // centralizer of g0: permute its pairs, flip within, permute fixed points
    vector<Perm> cent;
    {
        vector<int> pair_idx(ks[0]); iota(pair_idx.begin(), pair_idx.end(), 0);
        vector<int> fixed_pts;
        for (int i = 2*ks[0]; i < P; i++) fixed_pts.push_back(i);
        sort(fixed_pts.begin(), fixed_pts.end());
        do {
            vector<int> fp = fixed_pts;
            do {
                for (int mask = 0; mask < (1 << ks[0]); mask++) {
                    Perm h;
                    for (int j = 0; j < ks[0]; j++) {
                        int src_pair = pair_idx[j];
                        int a = 2*src_pair, b = 2*src_pair+1;
                        if (mask & (1 << j)) swap(a, b);
                        h[a] = 2*j; h[b] = 2*j+1;
                    }
                    for (size_t j = 0; j < fixed_pts.size(); j++) h[fp[j]] = fixed_pts[j];
                    cent.push_back(h);
                }
            } while (next_permutation(fp.begin(), fp.end()));
        } while (next_permutation(pair_idx.begin(), pair_idx.end()));
    }
    // orbit reps of invs[2] under cent
    unordered_map<uint64_t,int> index_of;
    for (size_t i = 0; i < invs[2].size(); i++) index_of[pack_perm(invs[2][i])] = (int)i;
    vector<char> seen(invs[2].size(), 0);
    struct Sector { Perm g2; vector<Perm> stab; };
    vector<Sector> sectors;
    for (size_t i = 0; i < invs[2].size(); i++) if (!seen[i]) {
        Sector sec; sec.g2 = invs[2][i];
        for (auto& h : cent) {
            Perm c = conj_perm(h, sec.g2);
            seen[index_of[pack_perm(c)]] = 1;
            if (c == sec.g2) sec.stab.push_back(h);
        }
        sectors.push_back(std::move(sec));
    }
    cerr << "cent=" << cent.size() << " sectors=" << sectors.size()
         << " inv counts:";
    for (int i = 0; i < 6; i++) cerr << " " << invs[i].size();
    cerr << "\n";

    long long total_classes = 0, total_raw = 0, leaves = 0;
    vector<array<Perm,6>> all_reps;
    vector<Key> all_keys; // canonical under cent (for fixed test), computed lazily per rep
    // sectors are disjoint; process in parallel
    vector<vector<array<Perm,6>>> sector_reps(sectors.size());
    vector<long long> sector_raw(sectors.size(), 0), sector_leaves(sectors.size(), 0);
    #pragma omp parallel for schedule(dynamic)
    for (size_t si = 0; si < sectors.size(); si++) {
        auto& sec = sectors[si];
        unordered_map<Key, int, KeyHash> seen_class;
        vector<array<Perm,6>>& reps = sector_reps[si];
        for (auto& g1 : invs[1]) {
            Perm p01 = compose(g0, g1);
            Perm p012 = compose(p01, sec.g2);
            for (auto& g3 : invs[3]) {
                Perm p0123 = compose(p012, g3);
                for (auto& g4 : invs[4]) {
                    sector_leaves[si]++;
                    Perm prod = compose(p0123, g4);
                    Perm g5 = inverse_perm(prod);
                    if (!is_type(g5, ks[5])) continue;
                    array<Perm,6> t = {g0, g1, sec.g2, g3, g4, g5};
                    if (!transitive_tuple(t)) continue;
                    sector_raw[si]++;
                    Key key = canonical_key(t, sec.stab);
                    if (seen_class.emplace(key, (int)reps.size()).second)
                        reps.push_back(t);
                }
            }
        }
    }
    for (size_t si = 0; si < sectors.size(); si++) {
        total_classes += sector_reps[si].size();
        total_raw += sector_raw[si];
        leaves += sector_leaves[si];
        for (auto& r : sector_reps[si]) all_reps.push_back(r);
        cerr << "sector " << si << " stab=" << sectors[si].stab.size()
             << " classes=" << sector_reps[si].size() << " raw=" << sector_raw[si] << "\n";
    }
    // canonical key under full cent for each rep (g0 already std)
    unordered_map<Key,int,KeyHash> class_index;
    for (size_t i = 0; i < all_reps.size(); i++) {
        Key k = canonical_key(all_reps[i], cent);
        all_keys.push_back(k);
        class_index[k] = (int)i;
    }
    auto normalize_and_key = [&](array<Perm,6> t) -> Key {
        // conjugate so t[0] = g0 standard
        Perm gg = t[0];
        bool used[P] = {}; Perm c;
        vector<pair<int,int>> pairs; vector<int> fixed;
        for (int i = 0; i < P; i++) if (!used[i]) {
            if (gg[i] == i) { fixed.push_back(i); used[i] = true; }
            else { pairs.push_back({i, gg[i]}); used[i] = used[gg[i]] = true; }
        }
        for (size_t j = 0; j < pairs.size(); j++) { c[pairs[j].first] = 2*j; c[pairs[j].second] = 2*j+1; }
        for (size_t j = 0; j < fixed.size(); j++) c[fixed[j]] = 2*ks[0] + j;
        array<Perm,6> t2;
        for (int i = 0; i < 6; i++) t2[i] = conj_perm(c, t[i]);
        return canonical_key(t2, cent);
    };
    auto action = [&](const array<Perm,6>& t, const vector<vector<int>>& clusters) {
        array<Perm,6> r = t;
        for (auto& cl : clusters) {
            Perm h = t[cl[0]];
            for (size_t j = 1; j < cl.size(); j++) h = compose(h, t[cl[j]]);
            for (int idx : cl) r[idx] = conj_perm(h, t[idx]);
        }
        return r;
    };
    long long fix_x1 = 0, fix_r2 = 0;
    for (size_t i = 0; i < all_reps.size(); i++) {
        if (normalize_and_key(action(all_reps[i], {{0,1},{3,4}})) == all_keys[i]) fix_x1++;
        if (normalize_and_key(action(all_reps[i], {{1,2,3}})) == all_keys[i]) fix_r2++;
    }
    auto t_end = chrono::steady_clock::now();
    double sec = chrono::duration<double>(t_end - t_start).count();
    cout << "ks=";
    for (int i = 0; i < 6; i++) cout << ks[i] << (i<5?",":"");
    cout << " N=" << total_classes << " raw_reduced=" << total_raw
         << " leaves=" << leaves << " fix_X1=" << fix_x1 << " fix_R2=" << fix_r2
         << " time=" << sec << "s\n";
    return 0;
}
