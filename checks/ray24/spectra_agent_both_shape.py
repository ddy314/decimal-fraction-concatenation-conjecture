"""Dimension, specialization and threshold checks for the effective shape theorem."""
from fractions import Fraction as Q
from math import factorial

from sympy import Poly, expand, symbols


def dimension():
    a, M, r, t, n = symbols("a M r t n")
    assert expand(r*(t+1-n)-(r-M)*(t+1)-M*(t+1)+r*n) == 0
    s = 2*a**2-a
    assert expand((2*a+1)*(a-1)+1-s) == 0
    assert expand(s-2*a*(a-1)-1) == a-1
    R = 4*s*(s+1)
    assert expand(R/2-s*(2*s+1)) == s
    for a in range(1, 31):
        s = 2*a*a-a
        for n in range(1, 2*a):
            q = a*(n-1)//(2*a-n)+1
            assert a*(2*q+1) > (q+a)*n
            assert q <= s
        for c, M, n in [(2, 2*a+1, a), (4, 4*a+2, a)]:
            t = M*(n-1)//(M-c*n)+1
            assert M*(t+1) > (c*t+M)*n
            assert t <= s
        assert 4*s*(s+1)+1 <= 25*a**4 <= (3_000_000*(a+1))**a


def norm_specializations():
    X, Y, V, Z, l = symbols("X Y V Z l")
    p = 65975+372000*Y-2214144*Y**2
    j = p*Y**2
    H = 1+l*Y**4
    assert 2214144-372000-65975 > 1
    assert 372000**2+4*65975*2214144 == 51*119040**2
    for a in range(1, 7):
        coeff = symbols(f"c:{a+1}")
        F = sum(coeff[i]*X**i for i in range(a+1))
        prod = Poly(expand(F*F.subs(X, -X)), X)
        assert all(i[0] % 2 == 0 for i in prod.monoms())
        P = sum(prod.nth(2*i)*(Z-31)**i for i in range(a+1))
        E = sum(coeff[i]*(Z-31)**(i//2) for i in range(0, a+1, 2))
        O = sum(coeff[i]*(Z-31)**(i//2) for i in range(1, a+1, 2))
        assert expand(P-E**2-(31-Z)*O**2) == 0
        assert Poly(P, Z).nth(a) == (-1)**a*coeff[-1]**2
        # The two factors used in the substitution have degree four.
        assert Poly(V*j-31*H, Y).degree() == Poly(H, Y).degree() == 4
    assert 32*4+65975+372000+2214144 < 3_000_000


def thresholds():
    assert 10**9*2**16*36**2 < sum(Q(40**j, factorial(j)) for j in range(90))
    for a in (1, 2, 3):
        s = 2*a*a-a
        R = 4*s*(s+1)
        m = a*(R+4)+3*s
        assert 3_000_000*(a+1) < sum(Q(17**j, factorial(j)) for j in range(50))
        assert m*a*17 < 15100*40 and m < 15100


if __name__ == "__main__":
    dimension()
    norm_specializations()
    thresholds()
    print("height comparison, norm contents and first-degree thresholds verified")
