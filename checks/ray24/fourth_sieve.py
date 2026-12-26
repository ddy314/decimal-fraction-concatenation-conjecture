"""Verify the all-exponent short-vector exclusion in a2-ray24-fourth-sieve.md."""

from functools import cache
from math import isqrt

from fourth_root import det, gauss, parameters, branches
from window_gap import require

# Each exponent class is retained only when both squares exist for the
# same choice of N at every prime. No consistency across primes is assumed.
STAGES = (
    (2, (3, 11), 98708, 197416),
    (6, (7, 13, 37), 22442, 49024),
    (12, (101, 9901), 6234, 13954),
    (24, (73, 137), 1739, 4008),
    (120, (31, 41, 61, 211, 241, 271, 2161, 3541, 9091), 3, 6),
    (840, (29, 43, 71, 127, 239, 281, 421), 0, 0),
)


def initial():
    for q in range(-213, 214):
        if q == 0:
            continue
        for mu in range(108):
            P = mu**2+18*q
            if not (0 < P < 16384 and 3264*P > 625*mu**2):
                continue
            for u in range(1, 7):
                yield (q, u, mu), [0]


@cache
def roots(p):
    table = [[] for _ in range(p)]
    for i in range(p):
        table[(i*i) % p].append(i)
    return table


@cache
def constants(p, residue):
    z = pow(10, residue, p)
    d = (2639*z*z*pow(4, -1, p)-31) % p
    m = 248*z*pow(125, -1, p) % p
    h = 25*z*pow(2, -1, p) % p
    return d, m, h*h % p


def possible(p, residue, q, u, mu):
    d, m, h2 = constants(p, residue)
    P = mu**2+18*q
    squares = roots(p)
    for N in squares[(d*P+18*h2*q) % p]:
        if squares[(m*m*P+2*m*u*N+d*u*u) % p]:
            return True
    return False


def sieve():
    candidates = list(initial())
    require(len(candidates) == 216516, "initial count")
    previous = 1
    for period, primes, triples, pairs in STAGES:
        require(period % previous == 0, "incompatible exponent moduli")
        for p in primes:
            require(p > 2 and all(p % a for a in range(2, isqrt(p)+1)), "prime")
            require(pow(10, period, p) == 1, "period")
        keep = []
        for triple, old in candidates:
            good = [j for i in old for j in range(i, period, previous)
                    if all(possible(p, j, *triple) for p in primes)]
            if good:
                keep.append((triple, good))
        counts = (len(keep), sum(len(hits) for _, hits in keep))
        require(counts == (triples, pairs), f"counts at period {period}")
        print(period, *counts)
        candidates, previous = keep, period
    require(not candidates, "unexcluded short vectors")


def bounds():
    require(8*512 < 7*620 and 259*512 < 108*1230
            and 512**2 < 214*1230, "parameter bounds")
    require((4*8*26)**2 < 3*512**2, "centred second lift")
    require(31*50 < 2*1230, "conic residual bound")


def centred_pair(z, R):
    """Apply the two rounding rules even on branches without a solution."""
    d, h, C, H, G, m = parameters(z)
    a, b = gauss(R, d, H)
    if det(a, b) < 0:
        b = (-b[0], -b[1])
    inv = pow(R, -1, m)
    u, v = ((3*t*inv+m//2) % m-m//2 for _, t in (a, b))
    k, r1 = divmod(u*b[1]-v*a[1], m)
    X, r2 = divmod(a[0]*v-b[0]*u, m)
    require(r1 == r2 == 0, "nonintegral pair")
    require(a[0]*k+a[1]*X == G*u and b[0]*k+b[1]*X == G*v, "lifts")
    require((R*X-d*k-h*C) % H == 0 and (X+30*z*k) % 31 == 0, "branch")
    require((X**2-d*k**2-2*h*C*k+C*C) % (2*H) == 0, "residual")
    return k, X


if __name__ == "__main__":
    bounds()
    sieve()
    for e in range(3, 101):
        for R in branches(e):
            centred_pair(10**e, R)
    print("All exponent classes excluded for V <= 512 z^2, 392 rounding checks")
