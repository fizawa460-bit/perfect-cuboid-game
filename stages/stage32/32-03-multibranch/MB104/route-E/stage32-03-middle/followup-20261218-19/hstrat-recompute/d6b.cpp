// Independent recomputation of D-6 fixed counts, orbit-pruned enumeration.
// Layer: tuples (g0..g5) of involutions in S_11, gi has ks[i] transpositions,
// product g0 o g1 o ... o g5 = id, transitive, modulo simultaneous conjugation.
// g0 fixed to standard form. Remaining indices (except one determined by the
// product) are chosen successively as orbit representatives under the
// stabilizer (in centralizer of g0) of the previous choices, so each class
// is generated exactly once.
// Actions: X1 = full twists on index pairs {0,1} and {3,4};
//          R2 = full twist on cluster {1,2,3}.
#include <bits/stdc++.h>
using namespace std;
const int P = 11;
using Perm = array<uint8_t, P>;
Perm identity_perm() { Perm a; iota(a.begin(), a.end(), 0); return a; }
Perm compose(const Perm& a, const Perm& b) {
    Perm r; for (int i = 0; i < P; i++) r[i] = a[b[i]]; return r;
}
Perm inverse_perm(const Perm& a) { Perm r; for (int i = 0; i < P; i++) r[a[i]] = i; return r; }
struct GElem { Perm h, hi; };
GElem make_gelem(const Perm& h) { return {h, inverse_perm(h)}; }
Perm conj_perm(const GElem& e, const Perm& g) {
    Perm r; for (int i = 0; i < P; i++) r[i] = e.h[g[e.hi[i]]]; return r;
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

int ks_[6];
vector<Perm> invs_[6];
unordered_map<uint64_t,int> index_of_[6];
Perm g0_;
vector<GElem> cent_;
int det_idx_;
vector<int> order_;
vector<array<Perm,6>> reps_;
long long leaves_ = 0, nodes_ = 0;

void recurse(size_t pos, array<Perm,6>& t, const vector<GElem>& group) {
    nodes_++;
    if (pos == order_.size()) {
        leaves_++;
        Perm A = identity_perm();
        for (int i = 0; i < det_idx_; i++) A = compose(A, t[i]);
        Perm B = identity_perm();
        for (int i = det_idx_ + 1; i < 6; i++) B = compose(B, t[i]);
        Perm gs = compose(inverse_perm(A), inverse_perm(B));
        if (!is_type(gs, ks_[det_idx_])) return;
        t[det_idx_] = gs;
        if (!transitive_tuple(t)) return;
        reps_.push_back(t);
        return;
    }
    int idx = order_[pos];
    vector<char> seen(invs_[idx].size(), 0);
    for (size_t i = 0; i < invs_[idx].size(); i++) if (!seen[i]) {
        Perm rep = invs_[idx][i];
        vector<GElem> stab;
        for (auto& e : group) {
            Perm c = conj_perm(e, rep);
            seen[index_of_[idx][pack_perm(c)]] = 1;
            if (c == rep) stab.push_back(e);
        }
        t[idx] = rep;
        recurse(pos + 1, t, stab);
    }
}

Key canonical_key(const array<Perm,6>& t) {
    Key best; best.fill(UINT64_MAX);
    for (auto& e : cent_) {
        Key key;
        for (int i = 0; i < 6; i++) {
            uint64_t v = 0;
            for (int j = P - 1; j >= 0; j--) v = (v << 4) | e.h[t[i][e.hi[j]]];
            key[i] = v;
        }
        if (key < best) best = key;
    }
    return best;
}

int main(int argc, char** argv) {
    if (argc != 7) { cerr << "usage: d6b k0 k1 k2 k3 k4 k5\n"; return 1; }
    for (int i = 0; i < 6; i++) ks_[i] = atoi(argv[i+1]);
    auto t_start = chrono::steady_clock::now();
    for (int i = 0; i < 6; i++) {
        invs_[i] = involutions(ks_[i]);
        for (size_t j = 0; j < invs_[i].size(); j++) index_of_[i][pack_perm(invs_[i][j])] = (int)j;
    }
    g0_ = identity_perm();
    for (int j = 0; j < ks_[0]; j++) { g0_[2*j] = 2*j+1; g0_[2*j+1] = 2*j; }
    {
        vector<int> pair_idx(ks_[0]); iota(pair_idx.begin(), pair_idx.end(), 0);
        vector<int> fixed_pts;
        for (int i = 2*ks_[0]; i < P; i++) fixed_pts.push_back(i);
        do {
            vector<int> fp = fixed_pts;
            do {
                for (int mask = 0; mask < (1 << ks_[0]); mask++) {
                    Perm h;
                    for (int j = 0; j < ks_[0]; j++) {
                        int a = 2*pair_idx[j], b = a + 1;
                        if (mask & (1 << j)) swap(a, b);
                        h[a] = 2*j; h[b] = 2*j+1;
                    }
                    for (size_t j = 0; j < fixed_pts.size(); j++) h[fp[j]] = fixed_pts[j];
                    cent_.push_back(make_gelem(h));
                }
            } while (next_permutation(fp.begin(), fp.end()));
        } while (next_permutation(pair_idx.begin(), pair_idx.end()));
    }
    // determined index: largest involution list among 1..5 (prefer 5 on ties)
    det_idx_ = 5;
    for (int i = 1; i < 6; i++)
        if (invs_[i].size() > invs_[det_idx_].size()) det_idx_ = i;
    for (int i = 1; i < 6; i++) if (i != det_idx_) order_.push_back(i);
    sort(order_.begin(), order_.end(),
         [](int a, int b){ return invs_[a].size() < invs_[b].size(); });
    cerr << "cent=" << cent_.size() << " det=" << det_idx_ << " order=";
    for (int i : order_) cerr << i;
    cerr << " inv counts:";
    for (int i = 0; i < 6; i++) cerr << " " << invs_[i].size();
    cerr << "\n";
    array<Perm,6> t; t[0] = g0_;
    recurse(0, t, cent_);
    // canonical keys under cent (g0 already std)
    vector<Key> keys;
    for (auto& r : reps_) keys.push_back(canonical_key(r));
    {
        unordered_set<Key, KeyHash> uniq(keys.begin(), keys.end());
        if (uniq.size() != keys.size())
            cerr << "WARNING: duplicate classes " << keys.size() - uniq.size() << "\n";
    }
    auto normalize_and_key = [&](array<Perm,6> tt) -> Key {
        Perm gg = tt[0];
        bool used[P] = {}; Perm c;
        vector<pair<int,int>> pairs; vector<int> fixed;
        for (int i = 0; i < P; i++) if (!used[i]) {
            if (gg[i] == i) { fixed.push_back(i); used[i] = true; }
            else { pairs.push_back({i, gg[i]}); used[i] = used[gg[i]] = true; }
        }
        for (size_t j = 0; j < pairs.size(); j++) { c[pairs[j].first] = 2*j; c[pairs[j].second] = 2*j+1; }
        for (size_t j = 0; j < fixed.size(); j++) c[fixed[j]] = 2*ks_[0] + (int)j;
        GElem e = make_gelem(c);
        array<Perm,6> t2;
        for (int i = 0; i < 6; i++) t2[i] = conj_perm(e, tt[i]);
        return canonical_key(t2);
    };
    auto action = [&](const array<Perm,6>& tt, const vector<vector<int>>& clusters) {
        array<Perm,6> r = tt;
        for (auto& cl : clusters) {
            Perm h = tt[cl[0]];
            for (size_t j = 1; j < cl.size(); j++) h = compose(h, tt[cl[j]]);
            GElem e = make_gelem(h);
            for (int idx : cl) r[idx] = conj_perm(e, tt[idx]);
        }
        return r;
    };
    long long fix_x1 = 0, fix_r2 = 0;
    for (size_t i = 0; i < reps_.size(); i++) {
        if (normalize_and_key(action(reps_[i], {{0,1},{3,4}})) == keys[i]) fix_x1++;
        if (normalize_and_key(action(reps_[i], {{1,2,3}})) == keys[i]) fix_r2++;
    }
    double sec = chrono::duration<double>(chrono::steady_clock::now() - t_start).count();
    cout << "ks=";
    for (int i = 0; i < 6; i++) cout << ks_[i] << (i<5?",":"");
    cout << " N=" << reps_.size() << " leaves=" << leaves_ << " nodes=" << nodes_
         << " fix_X1=" << fix_x1 << " fix_R2=" << fix_r2 << " time=" << sec << "s\n";
    return 0;
}
