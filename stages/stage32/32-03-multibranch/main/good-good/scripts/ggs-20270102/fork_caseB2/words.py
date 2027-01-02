# G* = V4 * <beta>. Elements in normal form: alternating tuple of V4-letters (1,2,3) and 'b'.
# V4 letters: 1,2,3 with 1*2=3 etc (xor on {1,2,3}, 0=identity).
import itertools, sys
def mul(w1, w2):
    w = list(w1)
    for t in w2:
        if w and t == 'b' and w[-1] == 'b': w.pop(); continue
        if w and t != 'b' and w[-1] != 'b':
            s = w.pop() ^ t
            if s: w.append(s)
            continue
        w.append(t)
    return tuple(w)
def inv(w):
    return tuple(reversed(w))  # all letters are involutions
def sq(i):  # (sigma_i b)^2
    return (i,'b',i,'b')
def check_pair(i, j, L):
    u, v = sq(i), sq(j)
    gens = {'u':u,'U':inv(u),'v':v,'V':inv(v)}
    bad = 0; minb = {}
    for k in range(1, L+1):
        for word in itertools.product('uUvV', repeat=k):
            if any((a+b_) in ('uU','Uu','vV','Vv') for a,b_ in zip(word, word[1:])): continue
            w = ()
            for c in word: w = mul(w, gens[c])
            nb = w.count('b')
            if nb < k: bad += 1
            minb[k] = min(minb.get(k, 99), nb)
    return bad, minb
if __name__ == '__main__':
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for i, j in [(1,2),(1,3),(2,3)]:
        bad, minb = check_pair(i, j, L)
        print(f"pair (sigma{i} b)^2,(sigma{j} b)^2: reduced words up to length {L}: words with fewer b's than length = {bad}; min #b by length = {minb}")
