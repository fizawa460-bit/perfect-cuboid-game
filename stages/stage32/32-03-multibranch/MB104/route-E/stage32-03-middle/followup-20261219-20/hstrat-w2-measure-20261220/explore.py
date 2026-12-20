"""Recursive cluster exploration (ordinary primes, d=1 linear shifts)."""
from fractions import Fraction
from tower import ordinary_segments, shift_ordinary
from ff import deg as fdeg


def explore(coeffs, prime, close_bound, tag='', depth=0, min_rho=None, log=None):
    """Return list of results dicts: count, e_exact or None, e_upper, e_multiple, info.
    Only segments with rho>min_rho if min_rho is not None (cluster after shift)."""
    if log is None:
        log = []
    segs = ordinary_segments(coeffs, prime)
    results = []
    for s in segs:
        if min_rho is not None and not (s['rho'] > min_rho):
            continue
        log.append(f"{tag}seg L{s['L']} rho={s['rho']} d={s['d']} Rdeg{s['rdeg']} "
                   f"sep={s['separable']} fac={s['factor_degrees']}")
        for phi, m in s['factors']:
            count = s['d'] * fdeg(phi) * m
            if m == 1:
                results.append(dict(count=count, e_exact=s['d'], e_upper=s['d'],
                                    e_multiple=s['d'],
                                    info=f"{tag}residual factor deg{fdeg(phi)} mult1"))
            elif fdeg(phi) == 1 and s['d'] == 1 and count > close_bound and depth < 12:
                F = prime[3]
                alpha = F.neg_t[phi[0]]
                if F.quad:
                    a0 = (alpha % F.p, alpha // F.p)
                else:
                    a0 = (alpha, 0)
                log.append(f"{tag} shift cluster count={count} rho={s['rho']} alpha={alpha} a0={a0}")
                g1 = shift_ordinary(coeffs, prime, s['rho'], a0)
                sub = explore(g1, prime, close_bound, tag + '  ', depth + 1,
                              min_rho=Fraction(0), log=log)
                assert sum(r['count'] for r in sub) == count, (sub, count)
                results.extend(sub)
            else:
                results.append(dict(count=count, e_exact=None, e_upper=count,
                                    e_multiple=s['d'],
                                    info=f"{tag}repeated residual factor deg{fdeg(phi)} mult{m} d={s['d']}"))
    return results
