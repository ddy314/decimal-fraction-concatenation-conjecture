"""Exact identities and margins for the uniform double-cover test."""
from fractions import Fraction as Q
from math import factorial

from sympy import Poly, cancel, expand, symbols


def algebra():
    A, B, C, t, T, w, r, y, d1, d2, U = symbols("A B C t T w r y d1 d2 U")
    delta = B**2 - 4*A*C
    norm = ((T-B)**2+124*A**2)*((T+B)**2+124*A**2)
    target = 16*A**2*((C-31*A)**2+31*B**2)
    assert Poly(norm-target, T).rem(Poly(T**2-delta, T)).is_zero
    kappa = d1**2-4*r**2*d2
    parameter = 2*r*(w-r)/y-d1
    lhs = cancel((parameter*parameter.subs(r, -r)-kappa)*y**2)
    assert expand(lhs+4*r**2*(w**2-r**2-d1*y-d2*y**2)) == 0
    yy = -4*r**2*U/(U**2+2*d1*U+kappa)
    ww = r+(U+d1)*yy/(2*r)
    assert cancel(ww**2-r**2-d1*yy-d2*yy**2) == 0
    assert cancel(parameter.subs({y: yy, w: ww})-U) == 0
    assert cancel((2*d1+4*r**2/y)**2-4*kappa
                  -16*r**2*(r**2+d1*y+d2*y**2)/y**2) == 0
    assert cancel((t+1/t)**2/4-(t-1/t)**2/4-1) == 0
    x, p, z, k, u, v = symbols("x p z k u v")
    common = 100*v*(x**2+31)*p-25*u*y**2*(81600*(x**2+31)-31*p)
    expr = common.subs(x**2, z**2*p/100-31).subs(y, z/k)
    assert cancel(expr - z**2*p/k**2*(v*k**2*p-25*u*(816*z**2-31))) == 0
    H = symbols("H")
    quad = 100*(x**2+31)*(A+B*y+C*y*y)+H*y*y*p
    assert cancel(quad.subs(x**2, z**2*p/100-31).subs(y, z/k)
                  - z**2*p/k**2*(A*k*k+B*k*z+C*z*z+H)) == 0


def exp_lower(a, n=160):
    return sum(Q(a**j, factorial(j)) for j in range(n))


def margins():
    p = 65975+372000+2214144
    assert 100*816*67*p+25*100000*(81600*67+31*p) < 3*10**15
    assert 300*67+p < 3*10**6
    assert 10**9*2**16*(3*10**15)**2 < exp_lower(105)
    L = 4_600_000
    assert 15100*(105+Q(2*L, 50000)) < L
    assert 15100*2 < 50000
    assert 5 < 10**9 and p*1100 < 10**18
    assert 2**5 < 10**9
    # b >= 20 and log 2 < 0.7, log 10 < 2.31.
    assert (Q(11, 4))**20 < 10**9
    assert 2 < sum(Q(7, 10)**j/factorial(j) for j in range(6))
    assert 10 < sum(Q(231, 100)**j/factorial(j) for j in range(12))
    # P_0 has degree <= N. The root field and quadratic extensions
    # cost <= 2 N b by log(N!) <= N log N <= N b. For n<=2d,
    # (1+2n+binom(n,2)) <= (2d+3)n <= 4dn+3n.
    assert 5+Q(8, 8) < 20 and 3 < 20
    # Compare the discriminant and leading-coefficient costs.
    assert 2*5*31 < 10**9 and 2*3+1 <= 8
    # W losses, divided by b >= 20.
    assert Q(3, 4)*7+3*(26+Q(7, 200))+Q(24, 20) < 90
    assert Q(3, 4)*16+Q(9, 4)+Q(9+24, 20) < 90
    # h(t), h(u) and the final three-target relabelling.
    assert Q(2+1+1, 4*20)+Q(3+5, 4)+Q(1, 20) < 3
    assert 3+13+Q(2, 20) < 20
    assert Q(2+7, 2)+Q(1, 40) < 5
    # .42 W > h + 5 D + 100, separating the coefficients of N and 1.
    gap = Q(42, 100)*Q(3, 4)-Q(1, 4)
    assert gap*800 > 50
    assert gap*1500 > Q(42, 100)*90+20+5*5+Q(100, 20)
    assert (Q(3, 8)-Q(1, 4))*1500 > 45+20+Q(10, 20)


if __name__ == "__main__":
    algebra()
    margins()
    print("quadratic relations, branch reductions, gcd and spectral margins verified")
