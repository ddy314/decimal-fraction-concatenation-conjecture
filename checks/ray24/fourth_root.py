"""A single vector at fourth precision and its exact Gaussian image."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

from sympy import expand, symbols

from first_pair import lift
from quaternion_lifts import E3_ORBIT2_A0, E3_ORBIT2_B0, gaussian_mul
from window_gap import require


def exact(a, b):
    x, r = divmod(a, b)
    require(r == 0, "inexact division")
    return x


def parameters(z):
    h, C = 25*z//2, 744*z*z//5
    d = 2639*z*z//4-31
    H, G, m = C*C//18, h*C//3, C//(6*h)
    require(H == m*G == 30752*z**4//25 and G == 620*z**3, "scale")
    return d, h, C, H, G, m


def branches(e):
    z = 10**e
    d, _, _, H, _, _ = parameters(z)
    two, five = 2**(4*e+5), 5**(4*e-2)
    require(H == two*five*31**2, "bad factorization")
    # R=1+4x, R^2=d mod 2*two.
    x = 1+4*int(lift(2, 4*e+3, 0, 2, 1, (1-d)//8))
    y = int(lift(5, 4*e-2, 2, 1, 0, -d))
    w = int(lift(31, 2, z % 31, 1, 0, -d))
    for r, s in product((x, -x), (y, -y)):
        t = r+two*((s-r)*pow(two, -1, five) % five)
        R = (t+two*five*((w-t)*pow(two*five, -1, 31**2) % 31**2)) % H
        require((R*R-d) % (2*H) == 0 and (R-z) % 31 == 0, "bad root")
        yield R


def gram(x, y, d):
    return x[0]*y[0]+d*x[1]*y[1]


def det(x, y):
    return x[0]*y[1]-x[1]*y[0]


def gauss(R, d, H):
    a, b = (H, 0), (-R, 1)
    while True:
        if gram(a, a, d) > gram(b, b, d):
            a, b = b, a
        n, t = gram(a, a, d), gram(a, b, d)
        if 2*abs(t) <= n:
            break
        q = (2*t+n)//(2*n)
        b = b[0]-q*a[0], b[1]-q*a[1]
    require(abs(det(a, b)) == H and all((x+R*y) % H == 0 for x, y in (a, b)),
            "basis of the wrong lattice")
    require(3*n*n <= 4*d*H*H, "first vector bound")
    return a, b


def invariants(z, row, u):
    r, b = row
    d, h, _, H, _, m = parameters(z)
    q = exact(r*r-d*b*b, H)
    require(q != 0, "d must be nonsquare")
    P = exact(9*b*b+6*r*u+d*u*u, m*m)
    N = -exact(3*r+d*u, m)
    square = P-18*q
    require(N*N+h*h*square == (d+h*h)*P, "norm identity")
    return q, P, N, square


def recover(z, row, u, mu):
    d, _, _, _, _, m = parameters(z)
    r, b = row
    q, _, _, square = invariants(z, row, u)
    require(mu*mu == square, "bad signed root")
    k = F(r*u-b*(m*mu-3*b), m*q)
    X = F(r*(m*mu-3*b)-d*b*u, m*q)
    return k, X


def in_window(z, k, X):
    if k.denominator != 1 or X.denominator != 1:
        return False
    k, X = int(k), int(X)
    if (X+30*z*k) % 31:
        return False
    N = (X+30*z*k)//31
    L = 120*z**3+60*N*z-(1+31*z*z//2)*k
    return (5*z < k and 31*k < 174*z and 24*z*z < 25*N < 25*z*z
            and L % 93 == 0 and 93*z**3 <= L and 20*L < 21*93*z**3
            and gcd(N, 30) == gcd(k, 310) == 1)


def first_test(z, R, stats):
    d, h, C, H, _, m = parameters(z)
    (r, b), _ = gauss(R, d, H)
    require(r*r+d*b*b < 193**2*z**5, "norm bound")
    u = (3*b*pow(R, -1, m)+m//2) % m-m//2
    q, P, N, square = invariants(z, (r, b), u)
    if 4*u*u >= 25*z:
        stats["residue"] += 1
        return
    if square < 0 or isqrt(square)**2 != square:
        stats["square"] += 1
        return
    for mu in {isqrt(square), -isqrt(square)}:
        k, X = recover(z, (r, b), u, mu)
        require(X*X == d*k*k+2*h*C*k-C*C, "recovered point off conic")
        if in_window(z, k, X):
            require((R*int(X)-d*int(k)-h*C) % H, "new solution in test range")
    stats["final tests"] += 1


def check_witness():
    # Conjugate the Gaussian data to match the existing unbounded witness.
    z = 1000
    d, h, C, H, G, m = parameters(z)
    a, b = E3_ORBIT2_A0, -E3_ORBIT2_B0
    g2, k = (a*a-b*b, 2*a*b), a*a+b*b
    sigma = (7712, -27505)
    T, X = gaussian_mul(sigma, g2)
    Y = d*k+h*C
    require(T == C-h*k and X*X == d*k*k+2*h*C*k-C*C, "bad witness")
    R, = [R for R in branches(3) if (R*X-Y) % H == 0]
    images = []
    for row in gauss(R, d, H):
        r, t = row
        u, mu = exact(r*k+t*X, G), exact(r*X+t*Y, H)
        require((R*u-3*t) % m == 0, "residue mismatch")
        q, P, N, square = invariants(z, row, u)
        require(square == mu*mu and recover(z, row, u, mu) == (k, X),
                "inverse formula failed")
        for choice in (mu, -mu):
            K, Z = recover(z, row, u, choice)
            require(Z*Z == d*K*K+2*h*C*K-C*C, "bad rational point")
        x, y = sigma
        i, j = g2
        p = exact((-k*y+h*j)*r+(C*x-d*i)*t, H)
        s = exact((k*x+h*i)*r+(C*y+d*j)*t, H)
        require(P == p*p+s*s and gaussian_mul(sigma, (p, -s)) == (h*mu, N),
                "Gaussian norm or scalar product")
        require(gaussian_mul((p, s), g2)[1] == 6*h*u and (d*u+m*N) % 3 == 0,
                "missing angular congruence")
        images.append((p, s))
    require(abs(det(*images)) == 18*h, "wrong angular index")


def identities():
    r, b, u, mu, m, h, d = symbols("r b u mu m h d")
    G = 2*m*h**2
    H = m*G
    Q = (r*r-d*b*b)/H
    P = (9*b*b+6*r*u+d*u*u)/m**2
    N = -(3*r+d*u)/m
    require(expand(N*N+h*h*(P-18*Q)-(d+h*h)*P) == 0, "norm polynomial")
    k = (r*u-b*(m*mu-3*b))/(m*Q)
    X = (r*(m*mu-3*b)-d*b*u)/(m*Q)
    require((r*k+b*X-G*u).cancel() == 0, "first functional")
    require((r*X+b*(d*k+3*G)-H*mu).cancel() == 0, "second functional")
    require((Q*(X**2-d*k*k-6*G*k+18*H)-H*(mu**2-P+18*Q)).cancel() == 0,
            "residual polynomial")


def margins():
    require(25**2 < F(2639, 4)-F(31, 1000**2) < F(2639, 4) < 26**2, "d")
    require(4*26**2*F(30752, 25)**2 < 3*193**4, "first-vector constant")
    require(F(549, 100)**2+F(139, 25)**2 < 8**2 and 193*8*2 < 5*620, "u")
    require(139**2+(26*F(549, 100)+F(1860, 25))**2 < 259**2, "mu")
    require(F(259, 1230)**2+F(18, 1230) < F(1, 16), "upper distortion")
    require(36*4*225 > 1231*26, "lower distortion")
    require(193**2 < 16*2329 and 125*1187*5 < 2*625**2
            and 4*31*32**2*2329 < 625**4, "coefficient constants")


if __name__ == "__main__":
    margins()
    identities()
    check_witness()
    print("Both basis vectors of the unbounded E=3 witness verified")
    stats = Counter()
    for e in range(3, 101):
        for R in branches(e):
            first_test(10**e, R, stats)
    print(f"{sum(stats.values())} branches, exclusions {dict(stats)}")
