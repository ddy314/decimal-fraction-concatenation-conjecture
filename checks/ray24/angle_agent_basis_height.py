"""Check rational approximation, the angular index and the two-scale subtraction."""

from fractions import Fraction as F
from itertools import product
from math import factorial

import sympy as sp


def require(test, reason):
    if not test:
        raise ArithmeticError(reason)


def constants():
    def below_exp(n, x):
        require(n < sum(F(x**j, factorial(j)) for j in range(100)), "exponential")

    require(496*5278 == 32*31*2639 and 1600*(1+6*6) < 60000, "one rotation")
    require((496+2639*100**2)*60000+496*16*140*100**2 < 2*10**12, "one cost")
    below_exp(2*10**12, 29)
    require((29**2*3264 < 9*31*625*6**2 and 3*139+F(29, 1000) < 815
             and 29+F(31, 1000) < 30), "angular index")
    require(10000 < F(2639, 4)*10+3720 < F(2639, 4)*12+3720 < 12000,
            "lower and upper slopes")
    require(278+F(1116, 1000) < 10000 and 12000+F(1116, 1000) < 238*60,
            "real subtraction")
    require(1600*(60+6*6*F(11, 10)) < 210000, "two rotations")
    require((2639*100**2+496)*210000+32*6*2639*100**2*2 < 10**13, "two cost")
    below_exp(10**13, 31)


def identities():
    z, X, k, a, b, U, V, q, e, f = sp.symbols("z X k a b U V q e f")
    S = 816*z*z-31
    h, G, m = 25*z/2, 620*z**3, 248*z/125
    H, J, d = m*G, 6*m-k, 2639*z**2/4-31
    Y = d*k+3*G
    residual = X**2-d*k**2-6*G*k+18*H
    xi1, xi2 = b*U-16*a*q*q*e, b*V+16*a*q*q*f
    require(sp.expand(V*xi1-U*xi2+16*a*q*q*(U*f+V*e)) == 0, "relation plane")
    require(sp.expand(X**2+h**2*J**2-S*k**2-residual) == 0, "norm")
    gamma = sp.Rational(31*625, 3264)
    M = S*a*a-2*X*a*b+(k*k-sp.Rational(625, 3264)*J*J)*b*b
    require(sp.expand((b*X-a*S)**2+gamma*b*b*J*J-S*M-b*b*residual) == 0, "M")
    require(sp.expand(k*Y-X**2+residual-3*G*J) == 0, "index")
    r, b0 = sp.symbols("r b0")
    mu = (r*X+b0*Y)/H
    u = (r*k+b0*X)/G
    n = -(Y*r+d*X*b0)/H
    require(sp.expand(X*mu-6*S*u-J*n-r*residual/H) == 0, "changed coordinates")
    P = mu**2+18*(r*r-d*b0*b0)/H
    A = 3264*P-625*mu*mu
    require(sp.cancel(sp.rem(sp.together(S*A-3264*n*n-31*625*mu*mu)
                             .as_numer_denom()[0], residual, X)) == 0, "fixed form")


def local(E, shift, u, v, eps):
    # Use a single 5-adic lift and independently lift both original conic equations.
    z, w = 10**E, 10**shift
    d, q = divmod(E, 3)
    q = 10**q
    modulus, high = 5**E, 5**(3*(E+shift)+6)
    root = -2*v
    for _ in range(high.bit_length().bit_length()+1):
        root = (root-(root*root+31)*pow(2*root, -1, high)) % high
    pi = (1+u*root)*(1+2*v*root)*pow(2, -1, high) % high
    require((root*root+31) % high == 0 and pi % 5, "5-adic unit choice")
    alpha = pow(pi, 2*d, high)
    alpha_bar = (z//q)**2*pow(alpha, -1, high) % high

    def rotation(Z, K):
        value = (2639*Z**2//4-31)*K*K+3720*Z**3*K-(744*Z*Z//5)**2
        X = root*K % high
        for _ in range(5):
            X = (X-(X*X-value)*pow(2*X, -1, high)) % high
        require((X*X-value) % high == 0, "conic lift")
        B = 16*(X+root*K)*pow(alpha, -1, modulus) % modulus
        C, rem = divmod(16*(X-root*K)*alpha, 5**(6*d))
        require(not rem, "conjugate numerator")
        return B, C*pow(2, -6*d, modulus) % modulus

    k1, k2 = 17, 31
    B, C = rotation(z, k1)
    a, b = 107, 53
    xi, xibar = b*B-16*a*q*q*alpha_bar, b*C-16*a*q*q*alpha
    require((496*xibar+496*16*a*q*q*alpha+2639*q*q*xi*alpha**2) % modulus == 0,
            "one-point congruence")
    B2, C2 = rotation(w*z, eps*k2)
    D, Dbar, h = B2-w*w*B, C2-w*w*C, k2-w*k1
    poly = (2639*q*q*w*D*alpha**2-32*root*2639*q*q*w*eps*(1+eps*w)*h*alpha
            -496*eps*Dbar)
    require(poly % modulus == 0, "two-point congruence")


if __name__ == "__main__":
    constants()
    identities()
    cases = list(product(range(3, 25), (1, 2, 3, 7), (-1, 1), (-1, 1), (-1, 1)))
    for case in cases:
        local(*case)
    print(f"Real approximation, angular index, and {len(cases)} two-scale lifts verified")
