"""Checks for unconditional height bounds on the exceptional graph."""

from fractions import Fraction as F
from itertools import product
from math import gcd

from cypari2 import Pari
from sympy import Matrix, expand, symbols

from angular_effective import exp_bounds
from window_gap import require


def polynomial_checks():
    x, y, d, a, s = symbols("x y d a s")
    b = d+s
    c = d-s
    u = 2*a*x+b*y
    v = 2*a*x+c*y
    require(expand(u*v-(4*a*a*x*x+4*a*d*x*y+(d*d-s*s)*y*y)) == 0,
            "norm")
    require(expand(b*v-c*u-4*a*s*x) == 0, "recover x")
    require(expand(2*a*(u-v)-4*a*s*y) == 0, "recover y")
    for i in range(5):
        require(expand((b*v-c*u)**i*(2*a*(u-v))**(4-i)
                       - (4*a*s)**4*x**i*y**(4-i)) == 0,
                "inverse quartic")
    p, q, r = symbols("p q r")
    # At v=(x,y) a zero of F, the mixed equation makes (-y,x)
    # isotropic. Multiplying the determinant by x^2 leaves a negative square.
    require(expand((p*r-q*q)*x*x+(p*y-q*x)**2
                   - p*(p*y*y-2*q*x*y+r*x*x)) == 0, "sign")


def orientations():
    """Test (5) and the congruence for the quartic, without a ray point."""
    pari = Pari()
    seen = set()
    for disc in (-31, -71, -79, 41, 89, 161):
        order = pari(f"bnfinit(x^2-x+{(1-disc)//4})")
        primes = [pari.idealprimedec(order, p) for p in [2, 5]]
        require(all(len(pair) == 2 for pair in primes), "split primes")
        for p2, p5 in product(*primes):
            ideal = pari.idealmul(order, p2, p5)
            for j in range(1, int(order.bnf_get_no())+1):
                cls, gen = pari.bnfisprincipal(order, pari.idealpow(order, ideal, j))
                if not cls:
                    break
            else:
                raise ArithmeticError("ideal class")
            seen.add(j)
            for m in (16, 28):
                E = j*m
                x, y = map(int, pari.nfeltpow(order, gen, m))
                require(gcd(x, y) == 1, "primitive norm representation")
                require(x*x+x*y+((1-disc)//4)*y*y == 10**E, "test norm")
                for prime in (p2, p5):
                    require(pari.idealval(order, pari.Col([x, y]), prime) == E,
                            "valuation on the selected side")
                # For positive E the larger valuation at 5 singles out s.
                mod = 5**E
                s = (-(2*x+y)*pow(y, -1, mod)) % mod
                require((s*s-disc) % mod == 0, "root")
                bar = 2*x+(1-s)*y
                for i in range(5):
                    require(((4*s)**4*x**i*y**(4-i)
                             - bar**4*(1+s)**i*(-2)**(4-i)) % mod == 0,
                            "quartic congruence at 5")
    require(seen == {1, 3, 5, 7}, "orders of ideal classes")


def reductions():
    # Integer weights in place of logarithms permit exact LLL with PARI.
    pari = Pari()
    for b, j, E in product((23, 51), (1, 3, 7), (175321, 1974211)):
        for B in (Matrix([[b, 0], [2*E, 2*j]]),
                  Matrix([[b, 0, 0], [2*E, 2*j, 0], [15, -13, 19]]),
                  Matrix([[72*b, 0], [8*E, 2*j]])):
            k = B.cols
            transform = pari.matrix(k, k, list(map(int, B))).qflll()
            C = B * Matrix(k, k, lambda i, h: int(transform[int(i), int(h)]))
            require(abs(C.det()) == abs(B.det()), "lattice preserved")
            d = C.inv()*B[:, 0]
            require(all(c.is_Integer for c in d), "integral coordinates")
            require(any(d[i] and C[0, i] for i in range(k)), "active first coordinate")
            q = 1
            for i in range(k):
                q *= C[:, i].dot(C[:, i])
            require(q <= 4*C.det()**2, "example product bound")
            for i in range(k):
                require(d[i]**2*C[:, i].dot(C[:, i]) <= 4*B[:, 0].dot(B[:, 0]),
                        "example coefficient bound")


def margins():
    hi, lo = F(2303, 1000), F(23, 10)
    require(exp_bounds(hi)[0] > 10 > exp_bounds(lo)[1], "log 10")
    require(3**39*4**90*6**6*2**8 < F(47, 100)*10**82, "quartic Thue")
    require(64*13 < F(46, 100)*10**5-1, "real root separation")
    require(F(2)*hi*4*1000**3/F(48, 100)**2 < 10**11, "height product")
    require(8**4*10**14*10**11 < 10**29, "Matveev factor")
    require(36*hi+2 < 10**5, "last logarithm")
    require(F(1, hi)-F(20, 10**5) > F(42, 100), "5-adic precision")
    require(exp_bounds(F(1609, 1000))[1] < 5, "log 5")
    require(1920 < 290*F(1609, 1000)**4, "5-adic coefficient")
    require((2*72*hi)**2 < 3*192**2 and 72*lo > 6*25, "Gauss normalization")
    require(exp_bounds(F(143, 10))[0] > 4*10**7//25, "5-adic log parameter")
    require(290*192*F(153, 10)**2 < F(42, 100)*4*10**7, "5-adic threshold")


if __name__ == "__main__":
    polynomial_checks()
    orientations()
    reductions()
    margins()
    print("Quartic, six quadratic fields, logarithm lattices and thresholds verified")
