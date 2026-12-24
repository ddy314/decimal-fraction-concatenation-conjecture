"""Checks supporting the multiple-root argument. No spectral input assumed."""
from fractions import Fraction as Q

import sympy as sp

from jet_flags import log_bounds


def projection():
    k, z, x, y, c = sp.symbols("k z x y c")
    a = sp.Rational(2639, 4)
    b = 3720
    m = sp.Rational(744, 5)
    F = (a*z*z-31)*k*k+b*z**3*k-m**2*z**4
    assert sp.expand(sp.discriminant(F, k)-4*m**2*z**4*(816*z**2-31)) == 0
    # Repeated k root, two images unless X=0, nonconstant leading coefficient.
    A = ((z+1)*k-z)**2
    image = (y-(z+1)**2*k)**2-c**2*(z+1)**4*F
    eq = sp.cancel(image.subs(k, z/(z+1)))
    assert sp.Poly(eq, y).LC() == 1
    assert sp.expand(sp.resultant(A, image, k)-(z+1)**4*eq**2) == 0
    assert sp.Poly(eq, z, y, c).total_degree() > 2


def pullback():
    y, z, t = sp.symbols("y z t")
    # Special fibre has two double roots. Substitution creates quadratics.
    H = (y*y+1)**2-z
    assert sp.expand(H.subs(z, 10**2*t**4)-(y*y+1-10*t*t)*(y*y+1+10*t*t)) == 0
    M = 14
    branches = [
        s*sp.I*sp.series(sp.sqrt(1+a*10*t**2), t, 0, M).removeO()
        for s in [-1, 1] for a in [-1, 1]
    ]
    diff = sp.Poly(sp.prod(y-f for f in branches)-H.subs(z, 100*t**4), t)
    assert all(diff.nth(j) == 0 for j in range(M))
    # The two-conjugate ratio gives a fixed product and a linear trace.
    a, b, u, v, S, alpha, beta = sp.symbols("a b u v S alpha beta")
    ratio = (a+b)/(a-b)
    assert sp.cancel(ratio+1/ratio-(2*a*a+2*b*b)/(a*a-b*b)) == 0
    trace = (4*S-2*alpha-2*beta)/(beta-alpha)
    trace0 = trace.subs(S, 0)
    expr = (u-v)*(u-1/v)-u*(trace-trace0)
    assert sp.cancel(expr-u*(u+1/u-trace)+u*(v+1/v-trace0)) == 0


def margins():
    for w in range(1, 501):
        r, N = 6*w, 3*w-1
        assert sum(N-i*w+1 for i in range(3)) == r
        assert Q(r-1, 2) == N+Q(1, 2)
        delta = Q(1, 8*r)
        assert 1+delta < 2*(1-delta)
        assert (r-1)*delta < Q(1, 8)
    J = Q(1, 4)+log_bounds(Q(9, 8))[0]/2
    assert J-log_bounds(2)[1]/200 > Q(3, 10)
    assert Q(3, 10)/2 > Q(3, 4)/6


if __name__ == "__main__":
    projection()
    pullback()
    margins()
    print("Projection, ramified pullback, conjugate ratios and spectral margins checked.")
