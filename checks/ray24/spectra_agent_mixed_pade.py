"""Exact Padé identities and finite comparison margins for J_0."""
from fractions import Fraction as Q
from math import comb, factorial, gcd

from spectra_agent import log_bounds


TARGET = {3: Q(1, 5), 4: Q(28, 100), 5: Q(3, 10), 6: Q(1, 3), 12: Q(39, 100)}
DEPTH = 16


def upper(x):
    return log_bounds(Q(x))[1]


def lower(x):
    return log_bounds(Q(x))[0]


def binomial(x, h):
    out = Q(1)
    for i in range(h):
        out = out*(x-i)/(i+1)
    return out


def pade(n, j, s):
    r = Q(j, n)
    coeff = [[binomial(s+sign*r, h)*comb(2*s-h, s) for h in range(s+1)]
             for sign in (-1, 1)]
    for row in coeff:
        assert all((c*n**s*factorial(s)).denominator == 1 for c in row)
        norm = sum(abs(c)*2**h for h, c in enumerate(row))
        assert norm <= (s+1)*2**(4*s+1)
    series = [binomial(r, h) for h in range(2*s+2)]
    for k in range(2*s+2):
        residual = sum(coeff[0][h]*series[k-h] for h in range(min(k, s)+1))
        if k <= s:
            residual -= coeff[1][k]
        assert (residual == 0) == (k <= 2*s)


def interval(m, a):
    return 1/a-1/(2*m-a)


def gain(m, a):
    return lower(m*m/(a*(2*m-a)))/2


def compare(n, t):
    js = [j for j in range(1, n//2+1) if gcd(j, n) == 1]
    b = Q(2, n)+2*t*(1-Q(1, n))
    assert Q(2, n) < b < 1 and interval(1, b) < 1
    prime = {3: 3, 4: 2, 5: 5}.get(n, 1)
    flag = upper(2)/2-lower(prime)/(4*len(js))
    gain_sum = Q(0)
    knots = {b, 2-b}
    for j in js:
        r = Q(j, n)
        h = mass = Q(0)
        for s in range(DEPTH+1):
            pade(n, j, s)
            m, a = 2*s+1, 2*(s+r)
            knots.update((a, 2*m-a))
            gain_sum += gain(m, a)
            h += (s+r)*interval(m, a)
            mass += interval(m, a)
        if j == 1:
            gain_sum += gain(1, b)
            h += r*interval(1, b)
            mass += interval(1, b)
        assert h < 5 and mass < 7
    knots = sorted(knots)
    assert min(y/x for x, y in zip(knots, knots[1:])) > Q(1008, 1000)
    assert Q(1, 6) <= knots[0] and knots[-1] < 34
    margin = gain_sum/len(js)-flag
    assert margin*4_600_000 > 3500
    print(f"n={n:2d}  left={str(b):>7s}  margin at L0 > {int(margin*4600000)}")


def constants():
    primes = [p for p in range(2, 205) if all(p%a for a in range(2, p))]
    extra = Q(0)
    for p in primes:
        power = p
        while power <= 204:
            extra += upper(p)/power
            power *= p
    assert extra < 6
    assert upper(2310*96) < 13 and 4*6*(13+6) < 500
    assert upper(126)+1 < 6 and 2*upper(204) < 11
    assert 6*4*6+2*11**2*3 < 900
    assert upper(12**16*factorial(16)*17*2**65)+1 < 140
    assert upper(3_000_000) < 15 and upper(13*17*29*31) < 13
    assert 9*upper(10)+upper(5) < 30
    assert 500+900+140*7+15*5+30*6+13 < 3000


if __name__ == "__main__":
    constants()
    for order, target in TARGET.items():
        compare(order, target)
