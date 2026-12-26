"""Check the scalar rotation, local parametrization and two-point exception."""

from fractions import Fraction as F
from itertools import product

import sympy as sp
from angular_effective import exp_bounds
from first_pair import lift
from gram_congruences import margins
from window_gap import require

A = 2639
a, b, c = sp.Rational(A, 4), 3720, sp.Rational(744, 5)
s, x, y, w = sp.symbols("s x y w")


def red(expr):
    num, den = sp.cancel(expr).as_numer_denom()
    require(not den.has(s), "nonrational denominator")
    return sp.rem(sp.expand(num), s**2 + 31, s)/den


def f(t):
    return sp.Matrix([s*(496 - A*t**2), 496 + A*t**2, 31*t])


def pair(p):
    return p[0] + s*p[1], p[0] - s*p[1]


def identities():
    B, D = pair(f(x))
    require(red(B - 992*s) == red(D + 2*A*s*x**2) == 0, "parametrization")
    require(red(B*D - 64*A*f(x)[2]**2) == 0, "projective cone")
    coeff = sp.Matrix([[sp.expand(t).coeff(x, i) for i in range(3)] for t in f(x)])
    require(red(coeff.det()) != 0, "invertible coordinate change")
    d = sp.Rational(496, A)
    require(all(red(v) == 0 for v in f(x).subs(s, -s) - x**2/d*f(d/x)),
            "conjugate parametrization")
    p, q = sp.symbols("p q")
    lam, mu = p + s*q, p - s*q
    B2, D2 = pair(f(y))
    lit = lam*D*B2 + mu*B*D2 - 64*A*(1+lam*mu)*f(x)[2]*f(y)[2]
    require(red(lit - 64*A*31**2*(y-lam*x)*(mu*y-x)) == 0,
            "two distinct factors")
    for h in range(1, 9):
        # Normal monomials on the cone have degree <= 1 in U.
        rows = []
        for j in (0, 1):
            for i in range(h+1-j):
                v = sp.expand(f(x)[0]**j*f(x)[1]**i*f(x)[2]**(h-j-i)/s**j)
                rows.append([v.coeff(x, u) for u in range(2*h+1)])
        require(sp.Matrix(rows).det() != 0, "restriction to the conic")

    X, k, z, X2, k2, q1, q2 = sp.symbols("X k z X2 k2 q1 q2")
    expr = 256*(X+s*k)*(X-s*k) - 256*z**2*(a*k**2 + b*k*z - c*c*z**2)
    norm = X**2 - (a*z**2-31)*k**2 - b*z**3*k + c*c*z**4
    require(red(expr-256*norm) == 0, "scalar norm")
    tau = -25-A*k/(2*c*z)
    require(sp.cancel(A*(X**2+31*k**2)/(c**2*z**4)-tau**2+3264
                      - A*norm/(c**2*z**4)) == 0, "compact form")
    term = 256*q1*q2*(X-s*k)*(X2+s*k2)/z**2
    rel = term + term.subs(s, -s) - 64*A*(1+w**2)*q1*q2*k*k2
    require(red(z**2*rel/(256*q1*q2) -
                (2*(X*X2+31*k*k2)-a*(1+w**2)*z**2*k*k2)) == 0,
            "real exclusion")


def specialization():
    count = 0
    for E, u, v, k in product(range(3, 31), (-1, 1), (-1, 1), (1, 17, 2639, 31)):
        z = 10**E
        n, t = divmod(E, 3)
        q = 10**t
        modulus = 5**E
        high = 5**(3*E)
        root = -v*int(lift(5, 3*E, 2, 1, 0, 31))
        pi = (1+u*root)*(1+2*v*root)*pow(2, -1, high) % high
        require(pi % 5 != 0 and (root*root+31) % high == 0, "local unit side")
        alpha = pow(pi, 2*n, high)
        # Newton lifting of the full conic. These k need only be local units.
        value = int((a*z**2-31)*k*k + b*z**3*k - c*c*z**4)
        X = root*k % high
        X = (X - (X*X-value)*pow(2*X, -1, high)) % high
        require((X*X-value) % high == 0, "local norm")
        B = 16*(X+root*k)*pow(alpha, -1, modulus) % modulus
        numer = 16*alpha*(X-root*k)
        require(numer % (5**(2*n*3)) == 0, "conjugate integrality")
        D = (numer//(5**(6*n)))*pow(2, -6*n, modulus) % modulus
        U = (B+D)*pow(2, -1, modulus) % modulus
        V = (B-D)*pow(2*root, -1, modulus) % modulus
        t0 = A*(q*alpha)**2
        direction = root*(496-t0), 496+t0, 31*q*alpha
        require(all((31*alpha*d0-k*d1) % modulus == 0
                    for d0, d1 in zip((U, V, q*k), direction)), "unit direction")
        count += 1
    return count


def constants():
    margins()
    K = exp_bounds(20)[0]
    require(6*(496 + A*100**2) < K, "parametrization cost")
    require(25*(31+64*A+256*b+256*c**2) < K, "monic reduction cost")
    require(16*(139+F(6*6, 1000)) < 2300, "size")
    require(2*28**2+F(62, 10**6) < 1569 < 6500 < 10*a, "two-point separation")


if __name__ == "__main__":
    constants()
    identities()
    print("Scalar rotation, projective cone, bilinear exception and", specialization(),
          "local specializations verified")
