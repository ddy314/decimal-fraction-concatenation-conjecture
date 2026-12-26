"""Inverse of the angular sextic and explicit bounds for the probes."""

from fractions import Fraction as F

from sympy import Matrix, expand, factor, rem, symbols

from window_gap import require


def check_pencil():
    P, c, m, f, T, W, t, n = symbols("P c mu f T W t n")
    D, A, B = 2639*c*c+f*f*P, 3264*P-625*m*m, P-m*m
    Delta = D*D-4*f*f*c*c*A
    a, b0 = -31*(P*D-2*A*c*c), 775**2*c**4*B
    U = W*W+31*c*c
    M = D*U-62*f*f*c*c*P
    phi = A*W**4+a*W**2+b0
    require(expand(M*M-4*f*f*c*c*phi-Delta*U*U) == 0, "quartic factorization")
    require(expand(Delta*T*T-2*M*T+U*U-(U-D*T)**2+4*f*f*c*c*T*(A*T-31*P)) == 0,
            "two quadrics")
    G = D*n*t+f*c*(n*n+A*t*t)
    W2 = D*t*t+2*f*c*t*n-31*c*c
    require(rem((M-Delta*t*t-2*f*c*G).subs(W**2, W2), n*n-A*t*t+31*P, n) == 0,
            "sign in the inverse")
    u, v, w, a, b = symbols("u v w a b")
    P0 = Matrix([[u, v], [v, w]])
    mu = Matrix([a, b])
    A0 = 3264*P0-625*mu*mu.T
    require(expand(3264*(T*A0-31*P0).det() -
                   (3264*T-31)*(A0.det()*T-31*3264*P0.det())) == 0,
            "determinant roots")


def check_angle():
    k, t, alpha, beta, X, x, y = symbols("k t alpha beta X x y")
    S, h, f = 3264*t*t-31, 25*t, 496
    C = 6*f*t*t/5
    l = 5*k/(6*t)
    d = S-h*h
    err = l*l*alpha**2-f*f*t*t-2*f*l*t*beta-d*l*l
    require(expand(err-l*l*(alpha**2+beta**2-S+h*h-(beta+C/k)**2)) == 0,
            "branch test")
    mu = ((C-h*k)*x+X*y)/(h*k)
    require(expand(125*(k*x+k*mu)/6-f*t*x-l*X*y/k) == 0,
            "denominator form")
    require((25+F(6*f, 5*12))**2 > 3264 and F(6*f, 5) > 25*12, "sign margins")


def check_probe_bounds():
    L = 5500000
    require(125+6*126 < 900 and 125+901*11 < 12000, "resultant size")
    require(6*13+4*10+2*2 < 125, "degree bound")
    require(10**5*L-1 > 5*10**11, "prime interval")
    # log(Y) < 28 at the lower endpoint and log(Y)/sqrt(Y) decreases.
    require((F(27, 10))**28 > 5*10**11 and
            F(69, 100)-F(100, 700000) > F(6, 10), "binomial estimate")
    require(3*(10**5*L-1) > 5*(12000*L+14*10**6), "prime budget")
    require(61*11 < 75*10, "probe density")


if __name__ == "__main__":
    check_pencil()
    check_angle()
    check_probe_bounds()
    print("Joint sextic: both directions of the inverse and probe margins verified")
