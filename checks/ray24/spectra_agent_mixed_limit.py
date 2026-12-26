"""Exact all-degree bound for the cyclotomic comparison, including the finite range."""
from fractions import Fraction as Q
from math import gcd

from sympy import simplify, symbols

from spectra_agent import log_bounds


def check_pivots():
    r = symbols("r")
    c1, c2, c3 = r, r*(r+1)/2, r*(r+1)*(r+2)/6
    assert simplify(c2-c1-r*(r-1)/2) == 0
    assert simplify(c2-(r+1)*c1/2) == 0
    assert simplify(c3-(r+1)*c2/2-r*(r+1)*(1-r)/12) == 0


def independent_labels():
    n, s1, s2 = symbols("n s1 s2", positive=True)
    # s1 = sum(q_i), s2 = sum(q_i**2).
    contact = (s1**2-s2)/(2*n)
    scalar = contact/2 - (n-1)*s2/(4*n)
    assert simplify(scalar+n*(s2/n-(s1/n)**2)/4) == 0
    f, a, b, r = symbols("f a b r")
    w = f*a-(1-f)*b
    # For f >= 1/2 the first identity has nonnegative right side.
    gap = (f-r)*f*(a-1) - (Q(1, 2)-r)*(w-1)
    lower = (f-Q(1, 2))*f*(a-1)+(Q(1, 2)-r)*(1-f)*(1+b)
    assert simplify(gap-lower) == 0
    # For f < 1/2 and w > 1 use w <= f(a-b) and w^2/4 >= w-1.
    assert simplify(f*(a-b)-w-(1-2*f)*b) == 0
    assert simplify(w**2/4-(w-1)-(w-2)**2/4) == 0
    for n in (3, 4, 5, 6, 12):
        js = [j for j in range(1, n//2+1) if gcd(j, n) == 1]
        d = max(Q(1), Q(2*max(js), n-max(js)))
        assert d < 2
        for j in js:
            r = Q(j, n)
            assert d*min(3*r/2, (1-r)/2) >= r
        if n in (3, 4, 6, 12):
            assert d == (Q(10, 7) if n == 12 else 1)


def integral():
    t = Q(29, 100)
    assert (2-t)*(Q(1, 2)-t)/(t*(1-t)) < Q(7, 4)
    log2 = log_bounds(Q(2))[0]
    half_integral = ((1-2*t) - t*log_bounds(1/t)[0]
                     + (1-t)*log_bounds(1/(1-t))[1] - (1-2*t)*log2)/2
    main = Q(3, 2)*log2 - 1 - 2*(1+1/(1-t))*half_integral
    assert main > Q(82, 10000)
    assert main - (Q(1, 12)+Q(7, 16))/80 > Q(1, 1500)
    assert 2*3*5*7*11*13 == 30030
    assert 2048*Q(16, 77)**2 > 80
    assert 4**5*30030**3 > 80**5*6**8
    assert 4**5 > 5**4


def prime_power_base(n):
    p = next(i for i in range(2, n+1) if not n % i)
    while n % p == 0:
        n //= p
    return p if n == 1 else 1


def finite_range():
    tested = []
    for n in range(3, 2048):
        js = [a for a in range(1, n//2+1) if gcd(a, n) == 1]
        phi = 2*len(js)
        if phi*phi >= 80*n:
            continue
        tested.append(n)
        # Product of 4r(1-r) at the three arguments below one half.
        num = den = 1
        for a in js:
            for x, y in ((a, n), (29*n+71*a, 100*n), (29*n+100*a, 100*n)):
                if 2*x < y:
                    num *= 4*x*(y-x)
                    den *= y*y
        # exp(1/750) < 750/749 by the geometric series.
        assert 2**phi * num**2 * 749**phi > prime_power_base(n) * den**2 * 750**phi
    print(f"All n >= 3 passed. Direct products for {len(tested)} indices, max {max(tested)}.")


if __name__ == "__main__":
    check_pivots()
    independent_labels()
    integral()
    finite_range()
