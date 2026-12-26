"""Exact checks for simultaneous split angular directions."""

from fractions import Fraction as F
from math import gcd, isqrt

from sympy import Matrix, Poly, discriminant, expand, factor, rem, symbols

from angular_thue import data, forms, split
from fourth_root import branches, det, exact, gauss, invariants, parameters
from quaternion_lifts import E3_ORBIT2_A0, E3_ORBIT2_B0, gaussian_mul
from window_gap import require


def check_split():
    p, q, u, mu = 3750, 9625, 496, 10000
    P, A, c, D = data(p, q, u, mu)
    r, s = split(p, q, u, mu)
    a, b = s.numerator, s.denominator
    B, v = F(A, b**2), r/(496*b)
    L = (B-2639*v*v)/496**2
    w = r*r/A
    require(w*w*A-D*w+496**2*c*c == 0 and c == v*a, "resolvent")
    require(P == L*a*a+v*v*b*b and
            625*mu**2 == 3264*L*a*a+(3264*v*v-B)*b*b, "templates")
    require((2*r/b).denominator == 1 and (4*B).denominator == 1, "height")
    n, t, Z = symbols("n t Z")
    prod = (2*b*Z)**2-(2*496*v*b*b*t+2*a*n)**2
    red = expand(prod-124*L*a**4).subs(
        Z**2, D*t*t+2*496*c*t*n-31*c*c).subs(n**2, A*t*t-31*P)
    require(expand(red) == 0, "fourth power")


def binvec(F0, Y):
    u, v = Y
    f = Poly(F0, u, v)
    return Matrix([f.coeff_monomial(m) for m in (u*u, u*v, v*v)])


def check_interpolation():
    x, y, a, b, u, v, w = symbols("x y a b u v w")
    f, w0 = 496, F(496**2, 3264)
    A, H, L = symbols("A H L")
    D = f**2*(A+625*H)/3264+2639*L
    require(expand(A*w*w-D*w+f**2*L -
                   (w*(w-w0)*A-625*w0*w*H+(f**2-2639*w)*L)) == 0,
            "multiplier change")
    require(Matrix([[1, -w0, 0], [0, 625*w0, 0], [0, 2639, -f*f]]).det()
            != 0, "Veronese coordinates")
    Y = u, v
    hvec = binvec((a*u+b*v)**2, Y)
    lvec = binvec((x*u+y*v)**2, Y)
    wedge = hvec.cross(lvec)
    product = Matrix([2*b*y, -(a*y+b*x), 2*a*x])*(a*y-b*x)
    require(all(expand(q) == 0 for q in wedge-product), "wedge identity")
    examples = [((x*u-y*v)**2, 2), ((x*u+y*(u+v))**2, 2),
                ((x+y)**2*u*u, 3), (y*y*u*u, 3), (x*x*(u*u+v*v), 2)]
    for H0, e in examples:
        entries = [Poly(q, x, y) for q in binvec(H0, Y).cross(lvec)]
        d = entries[0].gcd(entries[1]).gcd(entries[2])
        require(d.total_degree() == e, "pole divisor")
    # Rank-one cancellation at Y=(0,1).
    mat = Matrix([[0, a/2], [a/2, b]])
    require(factor(mat.det()) == -a*a/4, "rank-one cancellation")
    J = Matrix([[0, -1], [1, 0]])
    T = Matrix([[x, y], [u, v]])
    require(all(expand(q) == 0 for q in T*J*T.T-J*T.det()), "dual covariance")
    # Exact Cramer elimination on a test set of six independent rows.
    pairs = [(1, 2), (2, 5), (3, 3), (-1, 4), (0, 6), (4, 1)]
    rows = Matrix([[r*t for r in (w*w, -w, f*f) for t in (1, a, a*a)]
                   for a, w in pairs])
    E = rows[:, :6]
    require(E.det() != 0, "test interpolation")
    free = Matrix([u*u, 2*u*v, v*v])
    X = (-E.inv()*rows[:, 6:]*free).col_join(free)
    require(all(expand(q) == 0 for q in rows*X), "interpolation identity")
    cramer = -E.adjugate()*rows[:, 6:]*free
    require(all(expand(X[i]*E.det()-cramer[i]) == 0 for i in range(6)),
            "Cramer numerators")


def check_pencil():
    x, y, k, t, X, w = symbols("x y k t X w")
    f = 496
    C, h = 2976*t*t/5, 25*t
    c = 5*k*y/(6*t)
    mu = ((C-h*k)*x+X*y)/(k*h)
    P = x*x+y*y
    form = (3264*P-625*mu**2)*w*w-(f*f*P+2639*c*c)*w+f*f*c*c
    lhs = rem(discriminant(form, x), X**2-(3264*t*t-31)*k*k+(C-h*k)**2, X)
    rhs = w*y*y*(25*((2639*k+14880*t)*w-f*f*k)**2 +
                 1116*w*w*(f*f-3264*w))/(9*t*t)
    require(expand(lhs-rhs) == 0, "pencil discriminant")
    require(1116*(f*f+3264) < 3*10**8, "factor size")
    require(2*(2639+f*f)*6*10**7 < 7440*f*f*10**5 and 9*5 < 2418706,
            "parameter separation")


def check_reduced_models(p, P, c, mu, A, D):
    """Check the leading quartic by excluding roots in the quadratic field."""
    # Use i^2 = -1 at the inert prime 43. A quartic is irreducible iff
    # it has no root in degree one or two. The variable is L at t=1.
    f = 496
    coeff = (c*c*A-mu*mu*D) % p
    offset = f*mu*mu % p
    scale = 4*c*c*A % p
    for x in range(p):
        for y in range(p):
            a, b = (x*x-y*y+coeff) % p, 2*x*y % p
            if (a*a-b*b-scale*((x+offset)**2-y*y)) % p:
                continue
            require((a*b-scale*(x+offset)*y) % p, "root in quadratic field")


def check_local_directions():
    """Check every allowed residue, including both roots for X."""
    for p, wanted, count, low in ((11, 1, 14, 2), (19, -1, 162, 2), (43, -1, 462, 1)):
        squares = {x*x % p for x in range(p)}

        def legendre(x):
            return 0 if x % p == 0 else (1 if x % p in squares else -1)

        totals = {}
        models = set()
        for z in {pow(10, i, p) for i in range(p-1)}:
            t = z*pow(2, -1, p) % p
            h, C = 25*t, 2976*t*t*pow(5, -1, p)
            require(75*z % p and 225*z % p and p % 4 == 3, "basis")
            for k in range(1, p):
                rhs = ((3264*t*t-31)*k*k-(C-h*k)**2) % p
                for X in range(p):
                    if X*X % p != rhs:
                        continue
                    good = 0
                    for x in range(p):
                        P = (x*x+1) % p
                        mu = ((C-h*k)*x+X)*pow(k*h, -1, p) % p
                        c = 5*k*pow(6*t, -1, p) % p
                        A = (3264*P-625*mu*mu) % p
                        D = (2639*c*c+496**2*P) % p
                        delta = D*D-4*496**2*c*c*A
                        if p == 43 and (not mu or legendre(P) != -1):
                            continue
                        if (P*c*(P-mu*mu) % p and legendre(A) == wanted
                                and legendre(delta) == -1):
                            good += 1
                            if p == 43:
                                models.add((P, c, mu, A, D))
                    require(totals.setdefault((z, k), good) == good, "X signs")
        require(len(totals) == count and min(totals.values()) == low, "local counts")
        if p == 43:
            require(bool(models), "missing marked curves")
            for model in models:
                check_reduced_models(p, *model)
            print(f"Checked {len(models)} normalized leading quartics at 43")


def check_models():
    P, a, c, t, mu, n, Z, k = symbols("P A c t mu n Z k")
    f = 496
    A = 3264*P-625*mu**2
    D = 2639*c*c+f*f*P
    L = 125*(P-mu**2)*k/6-f*P*t
    B = L**2+(c*c*A-mu**2*D)*t*t-31*c*c*(P-mu**2)
    nrel = n*n-A*t*t+31*P
    Zrel = Z*Z-D*t*t-2*f*c*t*n+31*c*c
    ident = B-2*c*(L+f*mu**2*t)*n
    require(expand(ident-mu**2*Zrel.subs(Z, (c*n-L)/mu)+c*c*nrel) == 0,
            "inverse of the quartic")
    require(expand(P*Z*Z-(f*P*t+c*n)**2+625*c*c*t*t*(P-mu**2)
                   -P*Zrel+c*c*nrel) == 0, "restoring the norm")
    Delta = D**2-4*f*f*c*c*A
    branch = Delta*a*a-62*c*c*(D-2*f*f*P)*a+31**2*c**4
    require(expand(branch.subs(a, t*t) -
                   4*f*f*c*c*t*t*nrel.subs(n, (31*c*c-D*t*t)/(2*f*c*t))) == 0,
            "branch polynomial")
    require(expand(discriminant(branch, a)-62**2*c**4*4*f*f*c*c*(A-2639*P)) == 0,
            "branch discriminant")


def good_parameters(P, c, mu):
    A, D = 3264*P-625*mu**2, 2639*c*c+496**2*P
    if P <= 0 or A <= 0 or pow(P, 21, 43) != 42 or mu % 43 == 0:
        return False
    delta = D*D-4*496**2*c*c*A
    for p, wanted in ((11, 1), (43, -1)):
        if not P*c*(P-mu**2) % p:
            return False
        if pow(A, (p-1)//2, p) != wanted % p or pow(delta, (p-1)//2, p) != p-1:
            return False
    return True


def check_forced_curve(z, root_basis, lifts, k, X):
    # For the out-of-window witness use the exact, uncentred lifts.
    for order in ((0, 1), (1, 0)):
        i, j = order
        for step in range(-236, 237):
            row = tuple(x+step*y for x, y in zip(root_basis[j], root_basis[i]))
            u = lifts[j]+step*lifts[i]
            _, P, n0, mu2 = invariants(z, row, u)
            mu, c, f = isqrt(mu2), 125*u, 496
            require(mu*mu == mu2, "square for the witness")
            if not good_parameters(P, c, mu):
                continue
            A, D = 3264*P-625*mu2, 2639*c*c+f*f*P
            t = z//2
            L = exact(125*(P-mu2)*k, 6)-f*P*t
            B = L*L+(c*c*A-mu2*D)*t*t-31*c*c*(P-mu2)
            n = exact(B, 2*c*(L+f*mu2*t))
            Z = exact(c*n-L, mu)
            require(n == n0 and n*n == A*t*t-31*P and
                    Z*Z == D*t*t+2*f*c*t*n-31*c*c, "point on both quadrics")
            R, I = exact(6*Z, 125)-mu*k, exact(6*c*t, 5)
            require(R*R+I*I == P*k*k and abs(25*t*mu*I+n*R) == P*abs(X),
                    "integer recovery")
            x = symbols("x")
            r = (125*pow(6, -1, 43)*(P-mu2) % 43)*x - f*(P % 43)
            leading = ((r*r+c*c*A % 43-mu2*D % 43)**2
                       -4*(c*c*A % 43)*(r+f*(mu2 % 43))**2)
            require(Poly(leading, x, modulus=43).is_irreducible, "infinity fibre")
            return
    raise ArithmeticError("no forced curve found")


def check_witness():
    z = 1000
    d, h, C, H, G, _ = parameters(z)
    a, b = E3_ORBIT2_A0, -E3_ORBIT2_B0
    U, W = a*a-b*b, 2*a*b
    M, N = 7712, -27505
    k = a*a+b*b
    T, X = gaussian_mul((M, N), (U, W))
    require(T == C-h*k and gcd(U, W) == 1, "conic witness")
    R0, = [r for r in branches(3) if (r*X-d*k-3*G) % H == 0]
    vectors, cs, mus = [], [], []
    root_basis = gauss(R0, d, H)
    for r, b1 in root_basis:
        p = exact((-k*N+h*W)*r+(C*M-d*U)*b1, H)
        q = exact((k*M+h*U)*r+(C*N+d*W)*b1, H)
        mu, u = exact(M*p+N*q, h), exact(W*p+U*q, 6*h)
        P, A, c, D = data(p, q, u, mu)
        _, I, R, _ = forms(a, b, p, q, mu)
        Z = exact(125*(R+mu*k), 6)
        require(I == u*6*h and Z == 375*b1, "Z on the full root image")
        require(Z**2 == D*(z//2)**2+496*c*z*(N*p-M*q)-31*c**2, "double square")
        require(A > 0 and isqrt(A)**2 != A, "nonsquare")
        vectors.append((p, q))
        cs.append(c)
        mus.append(mu)
    check_forced_curve(z, root_basis, [exact(c, 125) for c in cs], k, X)
    Bdet = det(*vectors)
    require(abs(Bdet) == 18*h, "index")
    scale = F(125*Bdet, 6*h)
    x, y = -cs[1], cs[0]
    PJ = sum((x*i+y*j)**2 for i, j in zip(*vectors))
    muJ = x*mus[0]+y*mus[1]
    require(PJ == scale**2*k**2 and muJ == -scale*F(T, h), "perpendicular")
    require((PJ+muJ**2-F(496, 25)**2*Bdet**2)**2 == 4*PJ*muJ**2,
            "homogeneous identity")


def check_bounds():
    require(28**2 < 816-F(31, 10**6) and F(125, 6)*5*(F(56, 25)-1) > 100,
            "strip normals")
    require(125*549 < 92*750 and 92**2 < 8500 and 124*(715**2+85*3264) < 10**8, "product")
    require(62*(715**2+100) < 10**8, "denominator")
    require(4*715**2*10**16 < 10**23 and 496**2*10**46 < 10**52, "row")
    require((3264*(1+2639)+496**2)*2 < 10**10 and 625*496**2 < 10**14,
            "coefficient bounds")
    require(10**24*(720*10**312)**2 < 10**654 and
            10**16*(10**14*720*10**312)**4 < 10**1332, "height exponents")
    require((4*625*(18+F(496, 25)**2*12))**2+4*(4*625*9)**2 < 10**16,
            "kernel relation")
    for exp, power in [(654, 433), (1332, 865)]:
        require(2000*exp < (1000-power)*2418706, "real height margin")
    require(3*700**2 > (2*75*8)**2 and 10**8*700**2 == 49*10**12, "minima")


if __name__ == "__main__":
    check_bounds()
    check_split()
    check_interpolation()
    check_pencil()
    check_local_directions()
    check_models()
    check_witness()
    print("Angular directions: identities, interpolation, bounds and E=3 witness verified")
