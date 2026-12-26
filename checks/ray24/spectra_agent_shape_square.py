"""Check the square-value reductions and the explicit spectral margins."""
from fractions import Fraction as Q
from math import factorial, gcd, isqrt

from sympy import cancel, expand, symbols


def exp_lower(x):
    return sum(Q(x**k, factorial(k)) for k in range(320))


def reductions():
    a, b, c, d, k, z, w = symbols("a b c d k z w")
    F = (Q(2639, 4)*z*z-31)*k*k+3720*z**3*k-Q(744, 5)**2*z**4
    assert expand((2*a*k+b*z)**2-((b*b-4*a*c)*z*z-400*a*d)
                  -4*a*(a*k*k+b*k*z+c*z*z+100*d)) == 0
    W = w-b*z
    poly = (65975*z*z-3100)*W**2+372000*(2*a)*z**3*W-2214144*(2*a)**2*z**4
    assert cancel(400*a*a*F.subs(k, W/(2*a))-poly) == 0
    assert gcd(65975, 372000, 2214144) == 1
    disc = 372000**2+4*65975*2214144
    assert isqrt(disc)**2 < disc
    assert (65975+3100)*21**2+372000*2*21+2214144*4 < 10**8
    assert 16*10**8 < exp_lower(22) and 1100*22+20000 < 45000


def contacts():
    a, b, c, d = symbols("a b c d")
    z = a*a-c*c
    u = (a+b)/(a-b)
    v = (c+d)/(c-d)
    alpha, beta = -c*c, -d*d
    # b^2=z-beta, a^2=z-alpha.
    for test in ((u+1/u)*(beta-alpha)-(4*z-2*alpha-2*beta),
                 (u-v)*(u-1/v)*(beta-alpha)-4*u*z):
        num = cancel(test).as_numer_denom()[0]
        assert expand(num).subs(b*b, z-beta).expand() == 0
    assert 6*4**4 < exp_lower(8)
    assert factorial(4)*4*2**8*12**48 < exp_lower(142)
    # Height, local-contact offsets and the discriminant contribution.
    assert 16**2 < exp_lower(12)
    assert 2*12*10**16 < exp_lower(41)
    assert 2 < exp_lower(Q(7, 10))
    R, N = Q(3, 4), 16
    assert N*R/4 == 3
    # log(1+t) > t-t^2/2 for t>0, and log 2 < .7
    Jlow = Q(1, 4)+(Q(1, 8)-Q(1, 128))/2
    gain = Jlow/R-2*Q(7, 10)/(N*R)
    assert gain > Q(29, 100)
    # With L>=1100*B+20000, first stability, then the contradiction.
    assert (Q(1, 4)-Q(1, 12))*1100 > 1+Q(1, 4)
    assert (Q(1, 4)-Q(1, 12))*20000 > 21+1+1+3
    gap = Q(29, 200)-Q(1, 12)
    assert 1100*gap > Q(58, 100)+Q(1, 4)+64
    assert 20000*gap > 41*Q(29, 100)+2+8*150


if __name__ == "__main__":
    reductions()
    contacts()
    print("Pell and quartic reductions, twelfth-root contact and numerical margins verified")
