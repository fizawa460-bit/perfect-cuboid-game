"""Pure-braid orbits on the Nielsen class of degree-p legs, for p = 11.

The repo's e50/braid7.py builds the full p x p! multiplication table, which is impossible
for p = 11 (39.9M permutations).  Here permutations are plain tuples composed on the fly,
and a class representative is found by relabelling the p points canonically:

    g_1 is an involution with m = (p-1)/2 transpositions, so it has exactly ONE fixed point.
    Start there and walk breadth-first, applying g_1, ..., g_6 in order, numbering the
    points in the order they are met.  The result depends only on the conjugacy class of
    the tuple, so it is a canonical form - and it costs one walk, not |C(g_1)| conjugations.

Branch points are ordered (0, inf, 1, -1, i, -i) and the local monodromies are involutions
with (m, m, k_1, k_-1, k_i, k_-i) transpositions.  Pure-braid generators A_{jk} are the
standard words in the Hurwitz moves, as in braid7.py.  State is written to disk so a long
run can be resumed."""
import os, pickle, random, struct, sys, time
from collections import deque


def compose(a, b):
    """a after b"""
    return tuple(a[x] for x in b)


def inverse(a):
    r = [0] * len(a)
    for x, y in enumerate(a):
        r[y] = x
    return tuple(r)


def ntrans(a):
    """number of 2-cycles if a is an involution, else -1"""
    c = 0
    for x, y in enumerate(a):
        if y != x:
            if a[y] != x:
                return -1
            c += 1
    return c // 2


def rand_invol(p, k, rnd):
    pts = list(range(p))
    rnd.shuffle(pts)
    r = list(range(p))
    for t in range(k):
        u, v = pts[2 * t], pts[2 * t + 1]
        r[u], r[v] = v, u
    return tuple(r)


def transitive(t, p):
    seen = {0}
    st = [0]
    while st:
        x = st.pop()
        for g in t:
            y = g[x]
            if y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == p


def canon(t, p):
    """canonical relabelling: walk from the unique fixed point of t[0]"""
    start = next(x for x in range(p) if t[0][x] == x)
    lab = [-1] * p
    lab[start] = 0
    order = deque([start])
    seen = [start]
    nxt = 1
    while order:
        x = order.popleft()
        for g in t:
            y = g[x]
            if lab[y] < 0:
                lab[y] = nxt
                nxt += 1
                order.append(y)
                seen.append(y)
    assert nxt == p, 'not transitive'
    out = []
    for g in t:
        ng = [0] * p
        for x in range(p):
            ng[lab[x]] = lab[g[x]]
        out.append(tuple(ng))
    return tuple(out)


def pack(t):
    return b''.join(bytes(g) for g in t)


def unpack(b, p):
    return tuple(tuple(b[j * p:(j + 1) * p]) for j in range(len(b) // p))


def sig(t, i, s=1):
    """Hurwitz move: s=+1 sends (g_i, g_i+1) to (g_i g_i+1 g_i^-1, g_i)"""
    t = list(t)
    a, b = t[i], t[i + 1]
    if s == 1:
        t[i], t[i + 1] = compose(compose(a, b), inverse(a)), a
    else:
        t[i], t[i + 1] = b, compose(compose(inverse(b), a), b)
    return tuple(t)


def A(t, i, j):
    """pure-braid generator A_{ij}"""
    for k in range(j - 1, i, -1):
        t = sig(t, k)
    t = sig(sig(t, i), i)
    for k in range(i + 1, j):
        t = sig(t, k, -1)
    return t


def seed(p, typ, rnd, tries=10 ** 7):
    """random search for one transitive tuple with the given transposition counts"""
    for _ in range(tries):
        gs = [rand_invol(p, k, rnd) for k in typ[:-1]]
        x = gs[0]
        for g in gs[1:]:
            x = compose(x, g)
        last = inverse(x)
        if ntrans(last) == typ[-1] and transitive(gs + [last], p):
            return tuple(gs + [last])
    return None


def save_state(fn, seen, frontier, done):
    """raw format: 3 counts, then every key (6p bytes) -- no pickle memo, so no memory spike"""
    with open(fn + '.tmp', 'wb', buffering=1 << 22) as f:
        f.write(struct.pack('<qqq', len(seen), len(frontier), done))
        for k in seen:
            f.write(k)
        for k in frontier:
            f.write(k)
    os.replace(fn + '.tmp', fn)


def load_state(fn, keylen):
    with open(fn, 'rb', buffering=1 << 22) as f:
        ns, nf, done = struct.unpack('<qqq', f.read(24))
        seen = set(f.read(keylen) for _ in range(ns))
        frontier = deque(f.read(keylen) for _ in range(nf))
    return seen, frontier, done


def orbit(p, typ, target, statefile, report=20000, save=500000, deadline=None):
    rnd = random.Random(12345)
    n = len(typ)
    gens = [(i, j) for i in range(n) for j in range(i + 1, n)]
    if os.path.exists(statefile):
        seen, frontier, done = load_state(statefile, len(typ) * p)
        print(f'resumed: {len(seen)} states, {len(frontier)} in the frontier', flush=True)
    else:
        s = seed(p, typ, rnd)
        if s is None:
            print('no tuple found'); return
        c = pack(canon(s, p))
        seen, frontier, done = {c}, deque([c]), 0
    t0 = time.time()
    while frontier:
        t = unpack(frontier.popleft(), p)
        done += 1
        for i, j in gens:
            k = pack(canon(A(list(t), i, j), p))
            if k not in seen:
                seen.add(k)
                frontier.append(k)
        if done % report == 0:
            print(f'  {len(seen)} states, {len(frontier)} queued, {time.time()-t0:.0f}s', flush=True)
            if deadline is not None and time.time() > deadline:
                save_state(statefile, seen, frontier, done)
                print(f'TIME BUDGET REACHED: {len(seen)} states so far, saved for a later resume', flush=True)
                return None
            if done % save == 0:
                save_state(statefile, seen, frontier, done)
    print(f'orbit of the seed: {len(seen)}   (Nielsen class size = {target})', flush=True)
    print('TRANSITIVE (one pure-braid orbit)' if len(seen) == target else
          f'NOT transitive: at least 2 orbits, the seed lies in one of size {len(seen)}', flush=True)
    save_state(statefile, seen, deque(), done)
    return seen


if __name__ == '__main__':
    p = int(sys.argv[1])
    typ = tuple(int(c) for c in sys.argv[2].split(','))
    target = int(sys.argv[3])
    assert sum(typ) == 2 * p - 2, f'sum {sum(typ)} != {2*p-2}'
    orbit(p, typ, target, sys.argv[4] if len(sys.argv) > 4 else f'data/braid_{p}_{"".join(map(str,typ))}.pkl')
