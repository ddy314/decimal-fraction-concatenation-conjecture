"""Checks for proofs/a2-ray24-digit-single-chain.md."""

from fractions import Fraction as F
from itertools import permutations
from math import factorial

from sympy import Matrix, Rational, cancel, eye, floor, sqrt, symbols, trace

from window_gap import require


def rows():
    x, y, xi, t, a, b, Z = symbols("x y xi t a b Z")
    u, v, w, r, s, l = symbols("u v w r s l")
    U, W = Matrix([[u, v], [v, w]]), Matrix([[r, s], [s, l]])
    C = Matrix([[t*x, t**2*xi], [t**2*xi, t**3*y]])
    row = trace(C*W)-a*t**2*trace(C*U)-b*t**3*Z
    rhs = -x*u+(x*r/t**2+2*xi*s/t+y*l-b*Z)/a
    require(cancel(row/(a*t**3)-(rhs-2*t*xi*v-t*t*y*w)) == 0, "normalized rows")
    losses = []
    for perm in permutations(range(5)):
        inversions = sum(u > v for i, u in enumerate(perm) for v in perm[i+1:])
        loss = sum(i*(i-perm[i]) for i in range(5))
        require(loss >= inversions, "swap bound")
        losses.append(inversions)
    require(sum(F(1, 10**i) for i in losses) < F(10, 9)**4, "inversion product")
    require(F("1.1")**5*(F(10, 9)**4-1) < 1, "rank five")
    require(factorial(5)*10**30 < 10**33 and factorial(6)*10**36 < 10**39,
            "minor heights")
    require(4*F("5.5")+(4*(F("5.5")+272+7450)+3720)/F(2639, 4) < 100,
            "last two right sides")
    require(2*(129*7150-136*745) > 1600000 > 100*(7450+745), "Cramer estimate")
    require(4*F(30000, 10**6)+2*F(30000, 10**6)**2 < 1, "rank-one projection")
    require(100**2*3 == 30000, "congruence transformation")


def construction():
    c = Rational(744, 5)
    require(87*10**8+2 < 10**10, "common denominator")
    require(F("2.4")*174/(10**8*F(744, 5)-5)+87*F(10**20, 10**34) < F(1, 10**7),
            "column accuracy")
    x = Matrix([Rational(7, 5), Rational(28, 15)])
    z = 10**3
    ysq = (Rational(2639, 4)-Rational(31, z*z))*x.dot(x)+3720
    xi = -sqrt(x.dot(x)*ysq-c*c)
    y = (xi*x+c*Matrix([-x[1], x[0]]))/x.dot(x)
    v = y.applyfunc(lambda u: floor(u*10**8))
    L = 10**34
    K = L*v.dot(v)
    w = (x.row_join(v).T).inv()[:, 1]
    perp = Matrix([-v[1], v[0]])
    require(0 < K < 10**54, "construction denominator")
    # The last two scales here also meet the height condition of (2).
    S = 10**33*K**10*(10*100*1000*10000)**5
    h6 = 1252
    require(S <= 10**623 and 10**6*S**2 <= 10**h6, "explicit gap")
    require(36+8*54+5*6 == 498 and 39+12*54+5*(10+h6+h6+1) == 13262,
            "explicit error exponents")
    rotation = Matrix([[1, -3], [3, 1]])
    for h in [0, 1, 2, 3, 4, h6, h6+1]:
        t = 10**h
        D = rotation**h
        require(D.T*D == t*eye(2) and D.det() == t, "integer similarity")
        base = (t-1)*v/v.dot(v)
        m = floor(L*perp.dot((t-1)*w-base)/v.dot(v))
        q = base+m*perp/L
        M = D*(eye(2)+v*q.T)
        require(M.det() == t*t and all(h.is_integer for h in K*M), "integrality and scale")
        a, b = D.T*M*x/t, D.T*M*y/t**2
        require(Rational("5.38") <= a.dot(a) <= Rational("5.50"), "first column")
        require(7150 <= b.dot(b).expand() <= 7450 and 129 <= abs(a.dot(b).expand()) <= 136,
                "second column and dot product")


def control():
    a, b, c = Rational(2639, 4), 3720, Rational(744, 5)
    d, k = 1270754, Rational(592, 109)
    require(1127**2 < d < 1128**2 and 25**2+1127**2 == d, "real quadratic field")
    xi = -64*sqrt(d)/545
    require(xi**2 == k*(a*k+b)-c*c, "limiting conic")
    require(Rational("132.37")**2 < xi**2-31*k*k/10**6 < xi**2 < Rational("132.38")**2,
            "dot-product window")
    require(Rational(".98") < (30*k-Rational("132.38"))/31
            < (30*k-Rational("132.37"))/31 < Rational(".99"), "second numerator")
    require(Rational("1.01") < (120+60*Rational(".98")-(Rational(31, 2)+Rational(1, 10**6))*k)/93
            < (120+60*Rational(".99")-Rational(31, 2)*k)/93 < Rational("1.03"),
            "third numerator")
    U = k/2*(eye(2)+Matrix([[25, 1127], [1127, -25]])/sqrt(d))
    rot = Matrix([[0, -1], [1, 0]])
    W = ((xi*eye(2)+c*rot)*U*(xi*eye(2)-c*rot)/k**2).applyfunc(lambda e: e.expand())
    require(U.det() == 0 and W.det() == 0 and trace(W) == a*k+b, "frame identities")
    require(U+U.subs(sqrt(d), -sqrt(d)) == k*eye(2), "conjugate trace")
    D = 8*109*592*545**2*d
    require(D < 10**18 and (a*D).is_integer, "control denominator")
    for u in list(D*U)+list(D*W):
        z = u.expand()
        require(z.coeff(sqrt(d)).is_integer and (z-z.coeff(sqrt(d))*sqrt(d)).is_integer,
                "integral quadratic entry")
    require(2*(a*k+b) < 100*a*k and 100*((a*k+b)/100+a*k)+b/100 < 10**6,
            "nonzero norm estimate")
    require(31*k*k/264 < 4 and 100*(2*174+31*k) < 10**5, "finite-scale correction")


if __name__ == "__main__":
    rows()
    construction()
    control()
    print("Five-row rank and seven-row projection margins verified")
    print("A rational family at seven scales including both large scales verified")
    print("Real control, conjugate norm and all arc margins verified")
