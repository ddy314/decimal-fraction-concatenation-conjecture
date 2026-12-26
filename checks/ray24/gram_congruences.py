"""Exact checks for the 5-adic and dyadic bounds on the rotated Gram matrix."""

from fractions import Fraction as F
from itertools import product

from sympy import Matrix, expand, rem, symbols

from angular_effective import exp_bounds
from first_pair import lift
from window_gap import require


def margins():
    lo, hi = F(16094, 10000), F(16095, 10000)
    require(exp_bounds(lo)[1] < 5 < exp_bounds(hi)[0], "log 5")
    require(exp_bounds(F(477, 1000))[0] > hi, "log log 5")
    require(exp_bounds(F(3454, 1500))[0] > 10, "log 10")
    require(exp_bounds(11)[1] < 90000, "minimum height parameter")
    require(2639*34 < 90000 and 32**2+4*31 <= 34**2, "height bounds")
    require(6+2*F(4, 1)/lo < 2*11 and exp_bounds(4)[0] > 34, "precision loss")
    require((10**6+1)**2 < 5**18, "torsion case")
    require(1920*F(3454, 1000) < 990*lo**4, "two-log coefficient")
    require(F(2, 3)+F(1, 154000) < F(667, 1000), "b prime")
    require(exp_bounds(F(12420-877, 1000))[0] > 154000*F(667, 1000),
            "log majorant")
    require(990*F(1242, 100)**2 < 154000-6, "threshold")


def rotation():
    s, k, X, q, z, h0, h1, delta0, delta1, alpha = symbols(
        "s k X q z h0 h1 delta0 delta1 alpha")
    for u, v in product((-1, 1), repeat=2):
        pi = (1+u*s)*(1+2*v*s)/2
        require(rem(pi*pi.subs(s, -s)-1000, s**2+31, s) == 0, "norm")
        if u == -v:
            require(rem((-(3+v*s)/2)**3-pi, s**2+31, s) == 0, "cube")
    h = q**2*(2639*k/4+3720*z)
    ad = z**2*h/q**2-62*k+2*s*X
    expr = 2639*q**2*ad+496*h
    err = 2639*q**2*(z**2*h/q**2+2*s*(X-s*k))+496*q**2*3720*z
    require(rem(expr-err, s**2+31, s) == 0, "unit-place congruence")
    L0 = 2639*q**2*alpha**2*delta0+496*h0
    L1 = 2639*q**2*alpha**2*delta1+496*h1
    require(expand(h0*L1-h1*L0-2639*q**2*alpha**2*(h0*delta1-h1*delta0)) == 0,
            "cross minors")

    for E in range(3, 31):
        d, t = divmod(E, 3)
        z0 = 10**E
        modulus = 5**(2*E)
        for u, v in product((-1, 1), repeat=2):
            # The chosen unit place has 1+2*v*s nonzero modulo 5.
            root = -v * int(lift(5, 2*E, 2, 1, 0, 31))
            pi = (1+u*root)*(1+2*v*root)*pow(2, -1, modulus) % modulus
            require(pi % 5 != 0 and (root**2+31) % modulus == 0, "local sign")
            a = pow(pi, 4*d, modulus)
            for k0 in (1, 17, 2639):
                h4 = 10**(2*t)*(2639*k0+14880*z0)
                delta4 = -496*k0 * pow(a, -1, modulus) % modulus
                require((2639*10**(2*t)*a*delta4+496*h4) % 5**(E+2*t) == 0,
                        "5-adic specialization")


def v2(x):
    require(x != 0, "infinite valuation")
    return (x & -x).bit_length()-1


def dyadic():
    a, b, c, p1, p2, q1, q2 = symbols("a b c p1 p2 q1 q2")
    p, q = Matrix([p1, p2]), Matrix([q1, q2])
    A = 2*a*p+b*q
    require(expand(A.dot(A)+(4*a*c-b*b)*q.dot(q)
                   -4*a*(a*p.dot(p)+b*p.dot(q)+c*q.dot(q))) == 0, "squares")
    require(expand(A.row_join(q).det()-2*a*p.row_join(q).det()) == 0, "determinant")
    require(v2(6400*744//5) == 11, "determinant order")
    for x, y in product(range(8), repeat=2):
        if x % 2 or y % 2:
            n = x*x+y*y
            require(v2(n) <= 1 and (n >> v2(n)) % 4 == 1, "norm odd part")
    seen = set()
    for p1, p2, q1, q2 in product(range(5), repeat=4):
        det = p1*q2-p2*q1
        if not det:
            continue
        d = v2(det)
        for a, b, c in product(range(-3, 4), repeat=3):
            delta = 4*a*c-b*b
            h = max(abs(a), abs(b), abs(c))
            if not h or delta and (delta >> v2(delta)) % 4 != 1:
                continue
            n = a*(p1*p1+p2*p2)+b*(p1*q1+p2*q2)+c*(q1*q1+q2*q2)
            e = v2(n)
            if delta:
                require(2*e <= 2*d+2+v2(delta), "anisotropic estimate")
            else:
                require(2**e <= 2**(2*d+1)*h, "rank one estimate")
            seen.add((delta > 0)-(delta < 0))
    require(seen == {-1, 0, 1}, "missing dyadic sign")


if __name__ == "__main__":
    margins()
    rotation()
    dyadic()
    print("Rotated Gram congruences, logarithm margins and dyadic estimates verified")
