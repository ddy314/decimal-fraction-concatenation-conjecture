"""Exact algebra and height checks for proofs/a2-ray24-digit-window.md."""

from fractions import Fraction as F
from itertools import combinations, permutations

from sympy import Matrix, diag, expand, eye, symbols

from window_gap import require


def sym_row(U):
    return [U[0, 0], U[0, 1], U[1, 1]]


def mixed(U, W):
    return U[0, 0]*W[1, 1]+U[1, 1]*W[0, 0]-2*U[0, 1]*W[0, 1]


def congruence(N):
    return Matrix([sym_row(N.T*V*N)
                   for V in (diag(1, 0), Matrix([[0, 1], [1, 0]]), diag(0, 1))])


def algebra():
    N = Matrix(2, 2, symbols("n0:4"))
    S = congruence(N)
    require(expand(S.det()-N.det()**3) == 0, "symmetric determinant")
    require(all(expand(v).as_poly(*N).rem(N.det().as_poly(*N)).is_zero
                for v in S.adjugate()), "symmetric minors")
    u, v, w, x, y, f = symbols("u v w x y f")
    U, W = Matrix([[u, v], [v, w]]), Matrix([[x, y], [y, f]])
    require(expand(mixed(N*U*N.T, N*W*N.T)-N.det()**2*mixed(U, W)) == 0,
            "mixed determinant")
    z, t, b, a, K = symbols("z t b a K")
    A, B = N[:, 0], N[:, 1]
    U = A*A.T
    W = (B*B.T+31*U)/z**2
    require(expand(mixed(U, W)-N.det()**2/z**2) == 0, "mixed term")
    P = Matrix(2, 2, symbols("p0:4"))
    M = N*P.adjugate()
    # In this check P is the unscaled base Q_1, so M/det(P) is M_i1.
    C = K**2*M.T*M
    A0, B0 = P[:, 0], P[:, 1]
    W0 = (B0*B0.T+31*A0*A0.T)/z**2
    U0 = A0*A0.T
    identity = ((C*W0).trace()-a*t**2*(C*U0).trace()
                -K**2*P.det()**2*(W.trace()-a*t**2*U.trace()))
    require(expand(identity) == 0, "transported trace")
    Ti = N.T*N
    require((P.T*C*P-K**2*P.det()**2*Ti).applyfunc(expand) == Matrix.zeros(2), "frame")
    # Here z is replaced by Z^2 to avoid half exponents.
    Z, xi = symbols("Z xi")
    scale = diag(1/Z, 1/Z**3)
    gram = Matrix([[x*t*Z**2, xi*t**2*Z**4], [xi*t**2*Z**4, y*t**3*Z**6]])
    E = Matrix([[x/t, xi], [xi, t*y]])
    require(scale*gram*scale/t**2 == E, "separated powers")
    s, g, r, l, m = symbols("s g r l m")
    V = Matrix([1, s])
    Wout = diag(31/z**2, 1)+s*Matrix([[g, r], [r, l]])
    deriv = (mixed(V*V.T, Wout)-(1+s*m)**2).diff(s).subs(s, 0)
    require(deriv == l-2*m, "mixed derivative")
    eq = ((E*Wout).trace()-b*t*(1+s*m)-a*t**2*(E*V*V.T).trace())
    require(expand(eq.diff(s).subs({s: 0, l: 2*m})
                   -(g*x/t+2*xi*r+t*(2*y-b)*m-2*a*t**2*xi)) == 0,
            "linear derivative")


def minors():
    # Compare orders at each prime. It suffices to check the three step vectors.
    for start in range(1, 4):
        e = [int(i >= start) for i in range(4)]
        target = 2*(e[1]+e[2])
        for i in range(4):
            j, k, _ = (p for p in range(4) if p != i)
            require(2*e[i]+4*e[j]+2*e[k] >= target, "3-row term")
        for i, j in combinations(range(4), 2):
            k = min(p for p in range(4) if p not in (i, j))
            require(2*(e[i]+e[j]+e[k]) >= target, "2-row term")

    # Exercise all cofactor quotients on genuinely nested rational matrices.
    K, a, b = 5952, 2639, 3720
    ts = [1, 10, 1000, 10000]
    base = eye(2)
    rows = []
    rhs = []
    p, q = symbols("p q")
    for i, t in enumerate(ts):
        if i:
            h = t//ts[i-1]
            base = Matrix([[h, i], [0, h]])*base
        M = (K*base).T*(K*base)
        u, v, w = sym_row(M)
        rows.append([4*u, 8*v, 4*w, -4*b*K**2*t**3])
        rhs.append(a*t*t*(u*p*p+2*v*p*q+w*q*q))
    D = Matrix(rows)
    g = (ts[1]*ts[2])**2
    require(D.det() != 0 and D.det() % g == 0, "numerical determinant divisor")
    result = D.adjugate()*Matrix(rhs)
    require(all(c % g == 0 for h in result for c in h.as_poly(p, q).coeffs()),
            "numerical cofactor divisor")


def margins():
    k, a, b = 5952, F(2639, 4), 3720
    require((139**2+F(744, 5)**2)/5 < 100**2 and 600 < 5*F(744, 5), "basis")
    require(50*k*k < 2*10**9 and 4*b*k*k < 10**14
            and 2639*4*2*10**9 < 10**14, "row heights")
    require(24*10**56 < 10**58 and 25*4+744**2 < 10**6, "height")
    lo, hi = F("5.39"), F("5.49")
    require(31*F(".96")-30*hi > -135 and 31-30*lo < -130, "signed X")
    require(max(hi/lo, F(135, 130), (2*a*hi+b)/(2*(a-F(31, 10**6))*lo+b))
            < F("1.1"), "column ratios")
    losses = []
    for perm in permutations(range(4)):
        if perm == tuple(range(4)):
            continue
        powers = [i-perm[i] for i in range(4)]
        exps = [sum(powers[i:]) for i in range(1, 4)]
        require(min(exps) >= 0, "monotone power loss")
        losses.append(sum(exps))
    require(len(losses) == 23 and min(losses) == 1 and losses.count(1) == 3,
            "second largest power products")
    require(F("1.1")**4*(F(3, 10)+F(20, 100)) < 1, "dominant diagonal")
    require((a*hi+b) < 8000 and 6*6*280*8000*k**6 < 10**25*F(744, 5)**3,
            "three-row height")
    require(4*4**3*10**25*10**14 < 10**42 and 100*10**100+744**2*10**84 < 10**103,
            "refined cofactor heights")
    require(F(25, 24)-1 == F(1, 24) and 9*24 > 206, "window")


if __name__ == "__main__":
    algebra()
    minors()
    margins()
    print("Transport, mixed derivative, divisor and four-scale determinant verified")
