"""Exact algebra for proofs/a2-ray24-digit-single.md."""

from fractions import Fraction as F
from itertools import combinations, permutations

from sympy import Matrix, Rational, diag, expand, eye, resultant, simplify, symbols, trace

from window_gap import require


def mixed(U, W):
    return U[0, 0]*W[1, 1]+U[1, 1]*W[0, 0]-2*U[0, 1]*W[0, 1]


def zero(expr, label):
    require(expand(expr) == 0, label)


def polynomial_section():
    p, q, x, y, v = symbols("p q x y v")
    a, b, c, d = symbols("a b c d")
    S, A = Matrix([[x, v], [v, y]]), Matrix([p, q])
    J = Matrix([[0, -1], [1, 0]])
    U = A*A.T
    k, Z, L = A.dot(A), A.dot(S*A), (J*A).dot(S*A)
    lam = (b-c**2*trace(S))/2
    N = a*eye(2)/2+lam*S+d*J
    W = c**2*Z*S.adjugate()+N*U+U*N.T
    zero(trace(W)-a*k-b*Z, "central trace")
    zero(mixed(U, W)-c**2*Z**2, "mixed identity")
    zero(L**2-trace(S)*k*Z+S.det()*k**2+Z**2, "traceless substitution")
    zero((J*A).dot(W*A)-(lam*k-c**2*Z)*L-d*k**2, "off-diagonal term")
    A0, B0, C0 = symbols("A0 B0 C0")
    V = Matrix([[A0, B0], [B0, C0]])
    zero((J*A).dot(V*A)**2+k**2*V.det()-mixed(U, V)*(k*trace(V)-mixed(U, V)),
         "determinant in the moving frame")
    C, e, l, m = symbols("C e l m")
    odd = (C*l+d*k**2)**2+31*c**2*k**2*(m+e*l)**2
    zero(odd-odd.subs(l, -l)-4*k**2*l*(C*d+31*c**2*e*m), "odd term")
    mu = 31*c**2*e**2
    zero(odd.subs(m, -d*C/(31*c**2*e))-(l**2+d**2*k**2/mu)*(C**2+mu*k**2),
         "definite factor")
    Z0 = Matrix([[x, v], [v, -x]])

    def comm(M):
        return J*M-M*J

    require(comm(comm(Z0)) == -4*Z0, "traceless commutator")
    require(816 % 3 == 0 and 816 % 9 != 0
            and all((i*i+31) % 3 for i in range(3)), "inert prime")


def pairing():
    a, b, r, c, G, t, delta = symbols("a b r c G t delta")
    x, y, w = symbols("x y w")
    # Inverse Gram forms on the coordinates (11,12,22,scalar).
    detgram = Matrix([[0, 0, Rational(1, 2)], [0, -1, 0], [Rational(1, 2), 0, 0]])
    lhs = diag(detgram, r*c**2)
    rhs = diag(G*detgram, 31*c**2)

    def row(q, last):
        return Matrix([q*x, 2*q*y, q*w, last])

    S = x+w
    l0, l1 = Matrix([1, 0, 1, -b]), row(1, -b*t**3)
    r0, r1 = Matrix([a-r, 0, a-r, 0]), row(a*t**2-r, t**2*delta)
    zero(l0.dot(lhs.inv()*l1)-2*S-b**2*t**3/(r*c**2), "free D left")
    zero(r0.dot(rhs.inv()*r1)-2*S*(a-r)*(a*t**2-r)/G, "free D right")
    # Projection of the identity onto the determinant-orthogonal complement.
    u, v, s = symbols("u v s")
    V = Matrix([[u, v], [v, b-u]])
    adj = G/(a-r)*(eye(2)+b*V/(2*r*c**2))
    require(simplify(mixed(V, adj)-G*b/(a-r)*(1+V.det()/(r*c**2))) == 0,
            "dependent D projection")
    C = Matrix([[x, y], [y, w]])
    require(simplify(trace(C*adj)-G/(a-r)*(S+b*trace(C*V)/(2*r*c**2))) == 0,
            "dependent D trace")
    # The central equation removes the constant term of the pairing.
    ratio = 4*r*c**2/b**2*((a-r)*(a*t**2-r)/G-1)
    require(simplify((ratio-ratio.subs(t, 1))/(t**2-1)-4*r*c**2*a*(a-r)/(b**2*G)) == 0,
            "slope in the squared scale")
    X, Y = symbols("X Y")
    U = Matrix([[x, y], [y, w]])
    W = Matrix([[u, v], [v, s]])
    zero((W-r*U).det()+r*c**2*X**2-W.det()+r*(mixed(U, W)-c**2*X**2)-r**2*U.det(),
         "proportional equations")


def pencil():
    a, b, c, u, v, w, x, t = symbols("a b c u v w x t")
    f, g = Matrix([[a, b], [b, c]]), Matrix([[u, v], [v, w]])
    det = expand((f+t*g).det())
    disc = det.coeff(t, 1)**2-4*det.coeff(t, 0)*det.coeff(t, 2)
    zero(disc-resultant(a+2*b*x+c*x*x, u+2*v*x+w*x*x, x), "pencil resultant")
    # A two-rowed minor of a Cramer parametrization equals a maximal
    # minor after filling in the unused free rows, split by column type.
    I = eye(4)
    R = Matrix([[4, 0, 1, 2], [1, -1, 4, 3], [8, 7, 1, 1], [2, 3, 5, 1]])
    N = Matrix([[5, 4, -1, 2], [1, 4, 0, 1], [6, 2, 8, 4], [-3, 1, 7, 5]])
    rows = N.row_join(R)
    d = R.det()
    S = (d*I).col_join(-R.adjugate()*N)
    require(rows*S == Matrix.zeros(4), "Cramer kernel")
    for i, j in combinations(range(8), 2):
        for k in range(3):
            indices = [i, j]+[m for m in range(3) if m != k]
            other = [m for m in range(8) if m not in indices]
            minor = rows[:, other].det() if len(other) == 4 else 0
            require(abs(S[[i, j], [k, 3]].det()) == abs(d*minor), "complementary minor")


def margins():
    lo, hi = F("5.38"), F("5.50")
    c, a, b = F(744, 5), F(2639, 4), 3720
    require(a+(F(b)/(2*c))**2 == 816, "conic normalization")
    require(max(hi/lo, F(136, 129), F(7450, 7150), F(14900-b, 14300-b)) < F("1.1"),
            "column ratio")
    for n in (3, 4):
        losses = []
        for perm in permutations(range(n)):
            if perm == tuple(range(n)):
                continue
            powers = [i-perm[i] for i in range(n)]
            exps = [sum(powers[i:]) for i in range(1, n)]
            require(min(exps) >= 0, "nonnegative loss")
            losses.append(sum(exps))
        require(F("1.1")**n*sum(F(1, 10**j) for j in losses) < 1, "diagonal")
        require(losses.count(1) == n-1, "adjacent swaps")
    upper = hi*7450+2*F(136**2, 100)+7450*hi/10000
    lower = lo*7150-2*F(136**2, 100)
    require(F("1.06") < 2*c*c/upper < 2*c*c/lower < F("1.18"), "shape ratios")
    require(F(".18") < 100*F(".06"), "incompatible slopes")
    require(600/c < 5 and 8*max(100, 100*a, b, 1) < 10**6, "row heights")
    require(25*(4*4+c**2*4**2) < 10**9 and 25*(2+31*c**2)*4**2 < 10**9,
            "coefficient sums")
    require(50*(4+31*c**2) < 4*10**7 and 2*9*(8*10**7)**2 < 10**18,
            "pencil coefficient sums")
    require(5*10**36 < 10**38 and 24*10**24 < 10**26 and 38+26*4 < 36*4,
            "elimination constants")
    # Propagation of the rounding errors through all four normalizations.
    eps = F(1, 10**16)
    require(148 < c-400*eps-2*eps**2 < c+400*eps+2*eps**2 < 1000, "rounded determinant")
    require(F(200, 148) < 2 and eps+200*10**6*2*eps < F(5, 10**8), "rounded frame")
    err = 401*F(5, 10**8)
    require(lo+err < F("5.39") < F("5.49") < hi-err, "rounded first norm")
    require(129+err < 30*F("5.39")-31 and 30*F("5.49")-31*F(".96") < 136-err,
            "rounded dot product")
    require(7150+err < (a-F(31, 1000**2))*F("5.39")+b and a*F("5.49")+b < 7450-err,
            "rounded second norm")


def frames():
    # Exercise the actual rational construction on a point of the real arc.
    # This test does not assume that the integral system has a solution.
    from sympy import floor, sqrt
    z = 10**3
    a, b, c = Rational(2639, 4), 3720, Rational(744, 5)
    x = Rational("5.44")
    y = (a-Rational(31, z*z))*x+b
    xi = -sqrt(x*y-c**2)
    P = Matrix([[sqrt(x), xi/sqrt(x)], [0, c/sqrt(x)]])
    P0 = P.applyfunc(lambda value: floor(value*10**16)/10**16)
    K = int(abs((P0*10**16).det()))
    require(0 < K < 10**35 and P.det() == c, "frame denominator")
    U = z*P[:, 0]*P[:, 0].T
    W = z*P[:, 1]*P[:, 1].T+Rational(31, z*z)*U
    rows = []
    for t in (1, 100, 10000, 1000000):
        M = P0*diag(sqrt(t), t*sqrt(t))*P0.inv()
        require(M.det() == t*t and all(u.is_integer for u in K*M), "rational frame")
        C = M.T*M
        gram = P.T*C*P
        X, B, Y = gram[0, 0]/t, gram[0, 1]/t**2, gram[1, 1]/t**3
        require(Rational("5.38") <= X <= Rational("5.50") and 129 <= abs(B) <= 136
                and 7150 <= Y <= 7450, "rational example")
        if t >= 100:
            require(Rational("1.06") < 2*t**3/trace(C) < Rational("1.18"), "example trace")
        residual = t*z*(Y-a*X-b)+31*X/(t*z)
        require(simplify(trace(C*W)-a*t*t*trace(C*U)-b*t**3*z-t*t*residual) == 0,
                "example residual")
        rows.append([C[0, 0], 2*C[0, 1], C[1, 1]])
    require(all(Matrix(sub).det() for sub in combinations(rows, 3)), "triple independence")
    require(Matrix([r+[t*t*u for u in r]
                    for r, t in zip(rows, (1, 100, 10000, 1000000))]).rank() == 4,
            "four-row rank")


if __name__ == "__main__":
    polynomial_section()
    pairing()
    pencil()
    margins()
    frames()
    print("Graph identities, both inverse pairings, determinant and resultant bounds verified")
    print("Four rational frames and exact trace discrepancies verified on the real arc")
