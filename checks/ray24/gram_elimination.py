"""Exact checks for scalar elimination on the rotated Gram surface."""

from fractions import Fraction
from itertools import product

import sympy as sp

from first_pair import lift
from gram_congruences import margins
from window_gap import require


s, u, z, x, w, a, b, c = sp.symbols("s U Z X W a b c")
f = (2639*z**2/4-31)*u**2+3720*z**3*u-(sp.Rational(744, 5)*z**2)**2


def parameters(t):
    q = 10**t
    return q, 1600*2639*q*q, -6400*124, 124*(6400*744*q*q//5)**2


def coordinates(h, d, e):
    return (2*h+d+e)/4, -s*(d-e)/124, (2*h-d-e)/124


def reduce_s(p):
    return sp.rem(sp.expand(p), s**2+31, s)


def polynomial_checks():
    h, d, e = sp.symbols("h d e")
    g1, g2, g3 = coordinates(h, d, e)
    for value in (g1+31*g3-h, g1-31*g3+2*s*g2-d, g1-31*g3-2*s*g2-e,
                  124*(g1*g3-g2**2)-h**2+d*e):
        require(reduce_s(value) == 0, "inverse of Gram coordinates")
    for t in range(3):
        q, L, B, C = parameters(t)
        H = L*u+6400*3720*q*q*z
        D = z*z*H/q**2-62*6400*u+12800*s*x
        E = D.subs(s, -s)
        loss = q**4*D*E-z**4*(H**2-C)
        require(sp.rem(reduce_s(loss), x**2-f, x) == 0, "exact norm")
        den = 124*B*u*w
        p, q1, r = 2*L*B*u**2*w, B**2*u**2, (L**2*u**2-C)*w**2
        J = (31*(p+q1+r), -s*(q1-r), p-q1-r)
        for G, v in zip(coordinates(L*u, B*u/w, (L**2*u**2-C)*w/(B*u)), J):
            require(sp.cancel(den*G-v) == 0, "denominator clearing")
        for value in (den, *J):
            P = sp.Poly(value, u, w, s)
            require(P.domain == sp.ZZ and P.degree(u) <= 2 and P.degree(w) <= 2,
                    "integrality or bidegree")
            require(sum(abs(v)*6**k for (i, j, k), v in P.terms()) < 10**24,
                    "coefficient bound")
        form = a*J[0]+b*J[1]+c*J[2]
        require(sp.expand(form.subs(w, 0)-B**2*u**2*(31*a-s*b-c)) == 0,
                "linear nonvanishing")
        if t == 0:
            check_resultants(H, L, B, C, D, E, J, den)


def check_resultants(H, L, B, C, D, E, J, den):
    # Repeated roots do not impair elimination in the local theorem.
    p = (u**2+1)**2
    for i in (J[0], J[1], J[0]+J[1]-31*J[2]):
        r = reduce_s(sp.resultant(p, i, u))
        require(r.subs(w, 0) != 0 and sp.degree(r, w) <= 8, "repeated root")
    # At Z=0, f=(L U)^2-1 and (h^2-1)(delta_++delta_-)+Z share a factor.
    first = (L*u)**2-1
    require(den == 124*B*u*w, "specialization denominator")
    second = ((J[0]+31*J[2])**2-den**2)*2*(J[0]-31*J[2])
    require(sp.resultant(first, second, u) == 0, "vertical factor")
    # Retention of the Z term gives a nonzero exact resultant.
    A = H**2-1+z
    poly = (H**2-1)*(z**4*D+w**2*E)+z**5*w
    norm = sp.rem(reduce_s(poly*poly.subs(x, -x)), x**2-f, x)
    require(not norm.has(x), "eliminate X")
    result = sp.resultant(A**2, norm, u)
    require(result != 0 and result.subs(z, 0) == 0, "exact resultant")
    require(sp.degree(result, w) <= 16 and sp.gcd(A, H**2-C) == 1, "degree")


def specialization():
    # Pick k freely. Complete the norm at the unit side, with the exact
    # 5-adic orders that occur in (5). This is not an integer solution.
    for n in (9, 15):
        for t, i, j in product(range(3), (-1, 1), (-1, 1)):
            q, L, B, C = parameters(t)
            exponent = 3*n+t
            modulus = 5**exponent
            root = -j*int(lift(5, exponent, 2, 1, 0, 31))
            pi = (1+i*root)*(1+2*j*root)*pow(2, -1, modulus) % modulus
            W = pow(pi, 4*n, modulus)
            for k in (1, 7, 31, 2639):
                h = L*k
                d = B*k*pow(W, -1, modulus)
                e = (h*h-C)//25*pow(d//25, -1, modulus) % modulus
                require((d*e-h*h+C) % modulus == 0, "specialized norm")
                p, q1, r = 2*L*B*k*k*W, B*B*k*k, (L*L*k*k-C)*W*W
                require((p-2*B*k*W*h) % modulus == 0 and
                        (q1-B*k*W*d) % modulus == 0 and
                        (r-B*k*W*e) % modulus == 0, "integral specialization")


def constants():
    margins()
    require(4*2 < 6*Fraction(16094, 10000), "root separation")
    require(3*50000 < 154000, "dependent range")
    require(13**4*50000**5 < 5**40 and 50000**3 > 56**4, "logarithm")


if __name__ == "__main__":
    constants()
    polynomial_checks()
    specialization()
    print("Gram elimination, local powers, repeated roots and exact resultants verified")
