"""Exact bounds for the comparisons in a2-ray24-spectra-mixed.md."""
from fractions import Fraction as Q
from math import gcd

from spectra_agent import log_bounds


PROFILES = {
    3: (Q(84, 100),),
    4: (Q(76, 100),),
    5: (Q(70, 100),),
    6: (Q(68, 100),),
    12: (Q(69, 100), Q(74, 100)),
}
TARGETS = {3: Q(1, 8), 4: Q(17, 100), 5: Q(18, 100),
           6: Q(1, 5), 12: Q(28, 100)}
L0 = 4_600_000


def upper(x):
    return log_bounds(Q(x))[1]


def lower(x):
    return log_bounds(Q(x))[0]


def R(a):
    return 1/a - 1/(2-a)


def J_lower(a):
    return 1 - 1/(2-a) + lower(1/(a*(2-a)))/2


def comparison(n):
    labels = [j for j in range(1, n//2+1) if gcd(j, n) == 1]
    m = len(labels)
    profiles = {j: (Q(2*j, n),) + (PROFILES[n] if j == 1 else ())
                for j in labels}
    assert 4*n*m <= 96
    endpoints = sorted({x for values in profiles.values()
                        for a in values for x in (a, 2-a)})
    assert endpoints[0] >= Q(1, 6) and endpoints[-1]/endpoints[0] <= 11
    assert all(b/a > Q(51, 50) for a, b in zip(endpoints, endpoints[1:]))
    assert all(tuple(sorted(s)) == s for s in profiles.values())
    prime = {3: 3, 4: 2, 5: 5}.get(n, 1)
    F = upper(2)/2 - lower(prime)/(4*m)
    assert upper(2)/2 + upper(prime)/(4*m) < 1
    A = sum(J_lower(a) for s in profiles.values() for a in s)/m - F
    B = sum(j*R(a) for j, s in profiles.items() for a in s)/(m*n)
    assert 0 < A < 1 and 0 < B < 1

    def loss(e):
        if e and e % n == 0:
            return Q(0)
        r = Q(e, n)
        out = R(PROFILES[n][0])*max(0, 1-r)
        if n == 12:
            out += R(PROFILES[n][1])*min(1, max(0, 2-r))
        return out/m

    assert 0 < loss(1) <= loss(0) < 1
    for e in range(1, 3*n+1):
        assert 0 <= loss(e) <= loss(1)
        if n != 12:
            assert loss(e)/loss(1) == max(0, Q(n-e, n-1))
        else:
            assert (loss(e) > 0) == (e < 24 and e != 12)
    # The coefficient and the absolute error are kept separate.
    margin = (A-B - (A+B+3*loss(0))/10000 - Q(3000, L0))/loss(1)
    assert margin > TARGETS[n]
    print(f"n={n:2d}  normalized bound > {int(100000*margin)}/100000")


def check_constants():
    assert upper(31) < 4 and upper(96) < 5 and upper(2310) < 8
    assert upper(11) < 3 and upper(51)+1 < 5
    assert upper(284) < 6 and upper(10)+upper(12)+3*upper(10) < 15
    assert 9*6*(13+3*8) < 2000
    assert 5*9*6 + Q(9*9*6, 4) + 18 < 420
    assert 2000+420+15+6+upper(5) < 3000
    assert Q(10001, 30000)+Q(6+3+3*18, 3*L0) < (Q(9999, 10000)-Q(15, L0))/2
    assert upper(2214144) < Q(L0, 10000)
    assert 372000**2+4*65975*2214144 == 119040**2*51
    assert 65975 == 25*7*13*29
    assert 119040 == 2**8*3*5*31 and 51 == 3*17


if __name__ == "__main__":
    check_constants()
    for n in PROFILES:
        comparison(n)
