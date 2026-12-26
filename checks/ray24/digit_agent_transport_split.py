"""Exact checks for the complementary lattices in a2-ray24-digit-transport-split.md."""

from fractions import Fraction as F
from math import gcd, isqrt

from sympy import Matrix, diag, sqrt_mod, symbols

from digit_agent_transport_crt import central_stop
from fourth_root import det, exact, gauss, parameters
from window_gap import require


def identities():
    d, x, y, B, L, R = symbols("d x y B L R")
    U = Matrix([[y, x], [-d*x, -y]])
    D = diag(-d, 1)
    M = y*y-d*x*x
    require((U*U-M*diag(1, 1)).expand().is_zero_matrix, "reverse transport")
    require((U.T*D*U-M*D).expand().is_zero_matrix, "indefinite form")
    b, l = U*Matrix([B, L])
    require((L*b+B*l-x*(L*L-d*B*B)).expand() == 0, "inverse x")
    require((d*B*b+L*l+y*(L*L-d*B*B)).expand() == 0, "inverse y")
    b, l = U*Matrix([1, R])
    require((l-R*b-(R*R-d)*x+2*R*(y+R*x)).expand() == 0, "image congruence")
    require(5400**2 < 18060000+659*130**2 and 5500**2 > 18070000+660*135**2,
            "y bounds")
    require((8*(5500+26*135))**2 < 17**2*18060000, "normalized distortion")
    require((36*115)**2 < 18060000 and (2*14*17)**2 < 3*288**2, "rounding margins")


def dyadic():
    total = 0
    for e in range(3, 8):
        M = 2**e
        for R in range(1, M, 2):
            d = (R*R-M) % (2*M)
            for x in range(M):
                for y in ((-R*x) % M, (M//2-R*x) % M):
                    if (y*y-d*x*x) % (2*M) == M:
                        require(x % 2 and (y+R*x) % M == 0, "extra bit")
                        total += 1
    return total


def basis(R, d, t):
    u, v = [(b, -r) for r, b in gauss(R, d, t)]
    if det(u, v) < 0:
        v = (-v[0], -v[1])
    require(det(u, v) == t, "positive basis orientation")
    return u, v


def lin(i, j, u, v):
    return (i*u[0]+j*v[0], i*u[1]+j*v[1])


def form(t, d, u, v):
    return exact(u[1]*v[1]-d*u[0]*v[0], t)


def transport(d, u, t, x, y):
    return (F(y*u[0]+x*u[1], t), -F(d*x*u[0]+y*u[1], t))


def test(z, d, R, M, g, t, expected):
    s = exact(M, t)
    u, v = basis(R, d, t)
    a, b = basis(R, d, s)
    w = transport(d, u, t, F(265*z*z, 2*g), F(5450*z**3, g))
    i, j = det(w, b)/s, det(a, w)/s
    I, J = round(i), round(j)
    if max(abs(i-I), abs(j-J)) >= F(1, 14) or gcd(I, J) != 1:
        require(expected is None, "rounding missed a pair")
        return
    up = lin(I, J, a, b)
    q = form(t, d, u, u)
    if q != form(s, d, up, up):
        require(expected is None, "norm missed a pair")
        return
    l = -I if not J else (-pow(I, -1, abs(J))) % abs(J)
    k = 0 if not J else exact(I*l+1, J)
    vp = lin(k, l, a, b)
    require(det(up, vp) == -s, "primitive completion")
    diff = form(t, d, u, v)-form(s, d, up, vp)
    if diff % q:
        require(expected is None, "cross congruence missed a pair")
        return
    vp = lin(diff//q, 1, up, vp)
    B, L = u
    Bp, Lp = up
    x = exact(L*Bp+B*Lp, q)
    y = -exact(d*B*Bp+L*Lp, q)
    require(y*y-d*x*x == M and (y+R*x) % M == 0, "integral oriented norm")
    require(transport(d, u, t, x, y) == up and transport(d, v, t, x, y) == vp,
            "extension from one vector")
    require(transport(d, up, s, x, y) == u and transport(d, vp, s, x, y) == v,
            "reverse extension")
    got = (x, y) if y > 0 and 130*z*z < g*x < 135*z*z else None
    require(got == expected, "inconsistent split")


def model(e):
    z = 10**e
    d, h, C, H, _, _ = parameters(z)
    x = 133*z*z+1
    # Force several repeated prime factors of the model modulus.
    m = 2**(e+4)*3**3*5**e
    y0 = isqrt(C*C*(d+h*h)+d*x*x)
    y = y0+(x*int(sqrt_mod(d, m))-y0) % m
    while gcd(y, x*d) != 1:
        y += m
    M = y*y-d*x*x
    require(18060000*z**6 < M < 18070000*z**6, "model scaling")
    R = -y*pow(x, -1, M) % M
    require((R*R-d) % (2*M) == M and M % m == 0, "model root")
    small = {2**i*3**j*5**k for i in (0, 1, e//2, e+4) for j in (0, 1, 3)
             for k in (0, e//2, e)}
    tests = small | {M//t for t in small}
    for t in tests:
        test(z, d, R, M, 1, t, (x, y))
    return len(tests)


def actual(e):
    z = 10**e
    d, h, C, H, _, _ = parameters(z)
    S = d+h*h
    trials = 0
    for a in sqrt_mod(d, C*C, all_roots=True):
        if (a-z) % 31 or not ((a*a-d)//(C*C)) % 2:
            continue
        for b in sqrt_mod(d, S, all_roots=True):
            R = int(a+C*C*((b-a)*pow(C*C, -1, S) % S))
            M = C*C*S
            p, x, _, digit = central_stop(R, M, d, M)
            y = p*M-R*x
            good = y > 0 and 130*z*z < x < 135*z*z and 24*z < digit < 26*z
            for t in (1, 2, H, C*C, S, 18*S, M//2, M):
                test(z, d, R, M, 1, t, (x, y) if good else None)
                trials += 1
    return trials


if __name__ == "__main__":
    identities()
    n = dyadic()
    m = sum(model(e) for e in (3, 4, 7, 13, 17, 25))
    a = sum(actual(e) for e in (3, 13))
    require(a > 0, "missing product roots")
    print(f"Identities, margins and {n} dyadic cases verified")
    print(f"Single-vector isometry test verified on {m} model and {a} original splittings")
