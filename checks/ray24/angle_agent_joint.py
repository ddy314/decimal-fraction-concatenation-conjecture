"""Exact tests of the simultaneous elliptic curves and the angular sieve."""

from fractions import Fraction as F
from math import gcd, isqrt

from sympy import Matrix, discriminant, expand, factor, rem, symbols

from angle_agent_directions import good_parameters
from fourth_root import det, exact, parameters
from quaternion_lifts import E3_ORBIT2_A0, E3_ORBIT2_B0, gaussian_mul
from window_gap import require


def check_elliptic():
    P, mu, c, t, n, f, lam, x = symbols("P mu c t n f l x")
    A, B, D = 3264*P-625*mu**2, P-mu**2, 2639*c*c+f*f*P
    Delta = D*D-4*f*f*c*c*A
    a, b0 = -31*(P*D-2*A*c*c), 775**2*c**4*B
    b = A*b0
    rhs = x*(x*x+a*x+b)
    pencil = Matrix([[lam, 0, -f*c, 0], [0, 1, 0, 0],
                     [-f*c, 0, -A*lam-D, 0], [0, 0, 0, 31*(P*lam+c*c)]])
    require(factor((31*A*P)**2*pencil.det()-rhs.subs(x, -31*A*(P*lam+c*c))) == 0,
            "determinant model")
    require(expand(a*a-4*b-31**2*P*P*Delta) == 0, "discriminant")
    Z2 = D*t*t+2*f*c*t*n-31*c*c
    G = D*n*t+f*c*(n*n+A*t*t)
    require(rem(G*G-b0-a*Z2-A*Z2**2, n*n-A*t*t+31*P, n) == 0, "first point")
    xq = -31*A*c*c
    require(expand(rhs.subs(x, xq)+31*(31*A*P*f*c*c)**2) == 0, "second point")
    require(factor(b0*xq/b+31*c*c) == 0, "contact ratio")
    u, v, x = symbols("u v x")
    x2 = x+u+v/x
    require(factor(x*(x*x+u*x+v)*(1-v/x**2)**2 -
                   x2*(x2*x2-2*u*x2+u*u-4*v)) == 0, "two-isogeny")
    require(factor(discriminant((2639+x)**2-4*3264*x, x)-16*3264*625) == 0
            and isqrt(3264)**2 != 3264, "zero of mu")


def check_wedges():
    U, W, M, N, k, t, f, delta = symbols("U W M N k t f delta")
    h = 25*t
    R, u = Matrix([U, -W]), Matrix([W, U])/(6*h)
    mu, n = Matrix([M, N])/h, Matrix([N, -M])
    Z = 125*(R+k*mu)/6
    X, T, S = W*M+U*N, U*M-W*N, M*M+N*N
    wedge = lambda a, b: 6*h*delta*det(a, b)
    for i, (v, w, val) in enumerate((
            (u, n, -delta*X), (Z, mu, 125*delta*X),
            (mu, u, delta*T/h), (mu, n, -6*delta*S),
            (Z, n, -125*delta*(h*T+k*S)),
            (Z, 125*u, 125**2*delta*(U**2+W**2+k*T/h)/6))):
        require(factor(wedge(v, w)-val) == 0, f"wedge {i}")
    Q = 125*delta
    require(factor((6*h*delta)**2*Z.dot(Z) -
                   Q**2*(h*h*(U**2+W**2)+k*k*S+2*h*k*T)) == 0, "P perpendicular")
    X, C = symbols("X C")
    P, B, c2 = Q**2*(X**2+C**2), Q**2*C**2, (Q*f*t*k)**2
    A = 2639*P+625*B
    Delta = (2639*c2+f*f*P)**2-4*f*f*c2*A
    rel = X**2+C**2-(2639*t*t-31)*k*k-2*h*C*k
    require(rem(Delta-31*(Q*f)**4*k**3*(31*k-4*h*C), rel, X) == 0,
            "Delta perpendicular")


def check_constants():
    K0, L = 10**100, 5500000
    require(2418706*23 > 10*L, "L threshold")
    # log 2 < .7, log 10 < 2.31, log(10^6 L) < 30 at the lower endpoint.
    # For increasing L the linear margins dominate the derivatives.
    require(2**10 < 3**7 and 10**100 < F(273, 100)**231 and
            F(271, 100)**30 > 10**6*L, "rough logarithmic inputs")
    m, m1 = 4730, 7*4730
    require(700*m+6*m1 < K0//2 and 12*m1 < 10**6, "length bound")
    require(F(1, m1)+F(15, 200) < F(50, 20), "Z transfer")
    require(31*100 < 10*20**2 and 3*260**2 >= 4*225**2, "metric bounds")
    require(125*5*(F(56, 25)-1) > 6*100 and
            125*F(549, 100)*(1+F(58, 25)) < 6*400, "norm of Z")
    require(F(L, 2000)-15 >= F(L, 2100) and 2*10**6 < F(27, 10)**15, "J lower")
    require(125*3*m*m < F(27, 10)**24, "progression content")
    # J > L^3 and log J >= L/2100.
    require(F(L, 2100) > 3*30 and
            F(24, L)+F(4, 2000)+9*F(201, 100)*F(2100, L)+
            F(60, L**3)+F(30*201, 100*L**2) < F(1, 100), "mean loss")
    I, U, R = 50000, 100, 180
    require(R*(I+U+14*R) < 2*I*U and 2*I < 10**6, "Stepanov dimension")
    require(F(I, 10**6)+U-1+7 < R*F(60, 100), "root count")
    require(40*15+14 < 700 and 701*27+40 < 21000, "bad primes")
    require(6+2*30+F(21000, 10**6) < F(3*L, 100*2100) and
            F(2, L) < F(3, 100*2100), "factorial loss and derivative")
    require(F(4, 5) < 5*(F(77, 61)-1), "larger sieve")
    for r in (F(8*7, 100000*10), F(2, 30000)):
        require(F(231, 100)+36*F(7, 10)+L*(F(1, 100000)+r)
                < F(L, 5*2100), "family selection")


def check_local_pair():
    """Extra forcing at 11 and separation at 47, on every possible base pair."""
    for p, expected, minima in ((11, 14, [1]), (47, 1104, [2, 4])):
        roots = {x*x % p: x for x in range(p)}
        chi = [1 if x in roots else -1 for x in range(p)]
        chi[0] = 0
        table = {}
        for z in {pow(10, i, p) for i in range(p-1)}:
            t = z*pow(2, -1, p) % p
            h, C = 25*t, 2976*t*t*pow(5, -1, p)
            for k in range(1, p):
                rhs = ((3264*t*t-31)*k*k-(C-h*k)**2) % p
                if rhs not in roots:
                    continue
                for X in {roots[rhs], -roots[rhs] % p}:
                    counts = [0]*len(minima)
                    for x in range(p):
                        P = (x*x+1) % p
                        mu = ((C-h*k)*x+X)*pow(h*k, -1, p) % p
                        c = 5*k*pow(6*t, -1, p) % p
                        A = (3264*P-625*mu*mu) % p
                        B = (P-mu*mu) % p
                        D = 2639*c*c+496**2*P
                        Delta = (D*D-4*496**2*c*c*A) % p
                        if p == 11:
                            if mu and chi[A] == 1 and chi[B] == chi[Delta] == -1:
                                counts[0] += 1
                        else:
                            for i, sign in enumerate((1, -1)):
                                if chi[A*B % p] == chi[Delta] == sign:
                                    counts[i] += 1
                    require(table.setdefault((z, k), counts) == counts, "root choices")
        require(len(table) == expected and list(map(min, zip(*table.values()))) == minima,
                f"joint angular tests at {p}")
    m = 4730*47
    require(132*m < 3*10**7 and 2*132*m*m < 2*10**13, "fixed lengths and index")
    require((375*496*125)**2*775*(375*125*3*31)**2 < 10**32, "fixed content")
    require(375*2*10**13 < 10**16 and 128**2*6 < 10**5, "pair common part")
    require(2418706*(128-100) > 60*50*128,
            "constant denominator margin")


def reduce_basis(e1, e2):
    def dot(a, b):
        return sum(x*y for x, y in zip(a, b))
    while True:
        if dot(e2, e2) < dot(e1, e1):
            e1, e2 = e2, e1
        n0, w = dot(e1, e1), dot(e1, e2)
        if abs(2*w) <= n0:
            break
        e2 = add(e2, 1, e1, -((2*w+n0)//(2*n0)))
    if det(e1, e2) < 0:
        e2 = tuple(-x for x in e2)
    return e1, e2


def add(a, b, c, d):
    return tuple(x*b+y*d for x, y in zip(a, c))


def check_example():
    # The integral E=3 witness does not meet the real bounds. Use it for
    # algebraic identities and CRT, with no centring of its exact lifts.
    t, f = 500, 496
    d, h, C, _, _, _ = parameters(2*t)
    a, b = E3_ORBIT2_A0, -E3_ORBIT2_B0
    M, N, k, U, W = 7712, -27505, a*a+b*b, a*a-b*b, 2*a*b
    T, X = gaussian_mul((M, N), (U, W))
    require(T == C-h*k and gcd(X, f*t*k) == 1, "Gaussian example")

    def linear(pair):
        p, q = pair
        mu = exact(p*M+q*N, h)
        n = p*N-q*M
        c = 125*exact(p*W+q*U, 6*h)
        Z = exact(125*(p*U-q*W+k*mu), 6)
        return c, mu, n, Z

    def data(pair):
        p, q = pair
        c, mu, n, Z = linear(pair)
        P = p*p+q*q
        A, B, D = 3264*P-625*mu**2, P-mu**2, 2639*c*c+f*f*P
        Delta = D**2-4*f*f*c*c*A
        return P, A, B, Delta, c, mu, n, Z

    w0 = (U, -W)
    p0 = 6*h*pow(W, -1, abs(U)) % abs(U)
    w1 = p0, exact(6*h-p0*W, U)
    for delta in (1, 3):
        # du + m n = 0 (mod 3) for the fourth image.
        j0 = next(j for j in range(delta)
                  if (d+exact(C, 6*h)*linear(add(w1, 1, w0, j))[2]) % delta == 0)
        e1, e2 = reduce_basis(add(w0, delta, w1, 0), add(w1, 1, w0, j0))
        require(det(e1, e2) == 6*h*delta, "angular basis")
        F0 = 125*delta
        Z1, Z2 = linear(e1)[-1], linear(e2)[-1]
        require(F0 % gcd(Z1, Z2) == 0, "Z content")
        P, A, B, D0, c, mu, n, Z = data(add(e1, -Z2, e2, Z1))
        require(Z == 0 and P == F0**2*(C*C+X*X) and B == F0**2*C*C and
                D0 == 31*(F0*f)**4*k**3*(31*k-4*h*C), "perpendicular")
        v = next(v for q in range(6) if all(linear(v := add(e2, 1, e1, q)))
                 and linear(v)[-1] % 7)
        m = 4730
        # Search projective residues with a prescribed second coordinate.
        def good(pair, prime):
            P, A, B, D0, c, mu, n, Z = data(pair)
            if prime in (2, 5):
                return (c//125)*n % prime != 0
            if not P*c*B % prime or pow(D0, (prime-1)//2, prime) != prime-1:
                return False
            if prime == 11:
                return pow(A, 5, prime) == 1
            return mu % prime != 0 and pow(A, 21, prime) == pow(P, 21, prime) == 42

        b1 = 1
        for p in (2, 5, 11, 43):
            if good(v, p):
                b1 *= p
        N1, a1 = b1*7**4, 1
        for p in (2, 5, 11, 43):
            if b1 % p:
                a1 += 7*m//p*next(j for j in range(p)
                                   if good(add(e1, N1, v, a1+7*m//p*j), p))
        a1 = (a1+7*m//2) % (7*m)-7*m//2
        for j in (-1, 1, 8):
            coord = a1+7*m*j
            require(gcd(N1, coord) == 1, "primitivity")
            P, A, B, Delta, c, mu, n, Z = data(add(e1, N1, v, coord))
            require(good_parameters(P, c, mu) and gcd(c//125*n, 10) == 1
                    and Z % 7 != 0, "simultaneous progression")
            D = 2639*c*c+f*f*P
            G = D*n*t+f*c*(n*n+A*t*t)
            a0, b0 = -31*(P*D-2*A*c*c), 775**2*c**4*B
            require(G*G == b0+a0*Z*Z+A*Z**4, "elliptic point")
    print("Both lattices and the simultaneous progression checked on the E=3 witness")


if __name__ == "__main__":
    check_constants()
    check_elliptic()
    check_wedges()
    check_example()
    print("Joint angular checks passed")
