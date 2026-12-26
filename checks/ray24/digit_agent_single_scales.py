"""Exact checks for proofs/a2-ray24-digit-single-scales.md."""

from fractions import Fraction as F

from sympy import Matrix, Poly, Rational, cancel, diag, expand, eye, symbols

from window_gap import require


def zero(x, label):
    require(cancel(x) == 0, label)


def discrepancy():
    t, a, z = symbols("t a z")
    x, e, f, xe, yf = symbols("x e f xe yf")
    # Here x, e, f are squared lengths and xe, yf are dot products.
    xt = x+2*(t-1)*xe+(t-1)**2*e
    yt_change = 2*(1/t-1)*yf+(1/t-1)**2*f
    normalized = yt_change-a*(xt-x)+31*(xt/t**2-x)/z**2
    cubic = -a*e*t**3+a*(e-2*xe)*t**2+(-2*yf+f+31*(e-x)/z**2)*t-f-31*(x-2*xe+e)/z**2
    zero(cubic-t**2*normalized/(t-1), "cubic discrepancy")
    a0 = F(2639, 4)
    require(3*F(10, 9)*F(11, 9)**2 < 5 and 5*(1+F(11, 10)**3) < 12, "interpolation")
    eps, eta = F(".001"), F(".41")
    require(5*F(1, 30)/(a0*10**6) < eps**2 and 5*F(1, 30) < eta**2, "line errors")
    require((129-F("2.4")*eta)/(87+eta) > F("1.4"), "image line")
    require((129-87*eps)/(F("2.4")+eps) > 50, "kernel line")
    require(31*(F("2.4")**2+eps**2) < 180 and 17+F(180, 1000) < 100,
            "linear coefficient")
    require(17 < 2*a0*F("1.4") and eps*87+(87+eta)*F("2.4") < 2*F(744, 5),
            "projection bounds")
    require(30**2 < 1000 and 2**12 < 10**4, "large errors and denominator")


def directions():
    a, b, c, z, d, u, m, w, l, P, Q, J = symbols("a b c z d u m w l P Q J")
    f = (w**2+31*u**2)/z**2
    N = Q*u**2-2*J*u*m+P*m**2
    L = Q*w**2-2*J*w*l+P*l**2
    central = (L+31*N)/z**2-a*N-b*d**2*z
    C = c*d
    rhs = (f-a*u**2)*N+2*C*w*(P*m-J*u)+P*C**2*z**2-b*d**2*z*u**2
    zero(u**2*central-rhs-(u*l-C*z**2-m*w)*(P*(u*l+C*z**2+m*w)-2*J*u*w)/z**2,
         "trace after clearing the mixed determinant")
    # The polynomial before and after the substitution at the unit place.
    X, s, D, h, beta, B = symbols("X s D h beta B")
    Y = beta*X/D
    fixed = {f: h/B, a: Rational(2639, 4), c: Rational(744, 5)}
    residual = rhs.subs(fixed).subs({u: Y, w: s*Y, z: 0})
    poly = Poly(cancel(20*B*D**4*residual), X, s, D, h, beta, B, P, Q, J, d, m)
    require(poly.domain.is_ZZ, "integral coefficients")
    p = poly.as_expr()
    zero(p.coeff(X, 4)+5*B*2639*Q*beta**4, "quartic leading term")
    product = Poly(expand(p*p.subs(X, -X)), X)
    require(product.degree() == 8 and all(j % 2 == 0 for (j,) in product.monoms()),
            "polynomial at the squared power")
    for t in range(3):
        require(6-1 >= 3+t, "unit-place precision")
    require(31*F("2.4")**2 < 1000 and 160**2*31 < 900**2
            and 2*6400*100**2 < 56000**2, "field coefficient heights")
    bound = ((2*900**2+660*56000**2)*(56000+900)**2
             +1800*56000*900**2*(56000+900))
    require(20*6400*100**2*bound < 10**32, "polynomial height")


def metrics():
    t, a, b, u, v, w = symbols("t a b u v w")
    G = diag(a, b*t*t)+t*Matrix([[u, v], [v, w]])
    f = expand(G.det())
    zero(f.coeff(t, 1)-a*w, "linear coefficient")
    zero(f.coeff(t, 3)-b*u, "cubic coefficient")
    G = G.subs({u: 0, w: 0})
    require(G == diag(1, t)*G.subs(t, 1)*diag(1, t), "coordinate scaling")
    C = Matrix([[a, b], [u, v]])
    P = C*diag(0, 1)*C.inv()
    L = eye(2)+(t-1)*P
    for entry in L*C-C*diag(1, t):
        zero(entry, "projection conjugation")


if __name__ == "__main__":
    discrepancy()
    directions()
    metrics()
    print("Cubic interpolation and projection inequalities verified")
    print("Two-direction trace, quartic at the unit place and metric criterion verified")
