"""Exact elimination and filtered identities in a2-ray24-digit-transport.md."""

from sympy import I, Matrix, Poly, QQ, Rational, expand, groebner, symbols

from window_gap import require


A, j, c = Rational(2639, 4), 1860, Rational(744, 5)


def elimination():
    inv, r, T, x, y, B, L, V, W, D, G = symbols("i r T x y B L V W D G")
    variables = (T, x, y, B, L, V, W, D, G)
    weights = (1, 1, 2, 0, 1, -1, -1, -2, 0)
    degrees = (0, 0, 0, 1, 1, 1, 1, 2, 1)
    b = c*c
    source = [inv*x*T*B-1, r**2-T**2, y-r*x, L-r*B, r*V-j*B,
              x**2*D-2*x*B*W-b*B**2, B*G-L*W+D*y]
    lifts = [
        (L*W-y*D-B*G, 0),
        (V*G-j*(B*W-x*D), W**2+b*D),
        (y*W+x*G+b*L, -j*V),
        (j*B**2-L*V, -B*W+x*D),
        (y*B-x*L, V),
        (j*x*B-y*V, x*W+b*B),
        (y**2*D+2*y*B*G+b*L**2, -j*L*V+V*G),
        (x*y*D+2*x*B*G+b*B*L, -j*B*V-V*W),
        (x**2*D-2*x*B*W-b*B**2, V**2),
        (T**2*V-j*L, G-A*V),
        (j*x**2*L-y**2*V, -x**2*G-2*j*x*V+b*V),
        (T**2*W**2+b*T**2*D-G**2, -j**2*D-A*(W**2+b*D)),
        (T**2*x*W+b*T**2*B+y*G, -j*W-j**2*B-A*(x*W+b*B)),
        (T**2*x**2-y**2, -A*x**2-2*j*x+b),
    ]
    full = groebner(source, inv, r, *variables, order="lex", domain=QQ)
    target = groebner([f for f, _ in lifts], *variables, order="lex", domain=QQ)
    small = [f for f in full if not f.has(inv) and not f.has(r)]
    require(len(small) == 13, "elimination basis")
    for f in small:
        require(target.reduce(f)[1] == 0, "generators contain the elimination ideal")
    d = T*T+A
    exact = groebner([V-y*B+x*L, W-y*L+(d*x+j)*B, D-L**2+d*B**2,
                      G-d*V+j*L, y*y-d*x*x-2*j*x+b],
                     G, D, W, V, y, L, B, x, T, order="lex", domain=QQ)

    def grades(f, w):
        return {sum(a*b for a, b in zip(row, w))
                for row in Poly(f, *variables).monoms()}

    for i, (f, g) in enumerate(lifts):
        require(full.reduce(f)[1] == 0, f"leading relation {i}")
        require(exact.reduce(f-g)[1] == 0, f"exact lift {i}")
        require(len(grades(f, weights)) == len(grades(f, degrees)) == 1, "bigrading")
        if g != 0:
            require(grades(g, degrees) == grades(f, degrees), "row degree")
            require(max(grades(g, weights)) < min(grades(f, weights)), "strict drop")
    print("Both ideal inclusions, 13 elimination rows and 14 strict lifts verified")


def charts():
    z, k, X, t, u, v, nu, a, b, s = symbols("z k X t u v nu a b s")
    d = A*z*z-31
    F = d*k*k+2*j*z**3*k-c*c*z**4

    def zero(f):
        require(expand(f).subs(X**2, F).expand() == 0, "chart identity")

    p = nu*X/(c*c*z)+t*k
    q = nu*(d*k+2*j*z**3)/(c*c*z)+t*X
    zero(k*q-X*p-nu*z**3)
    require(Matrix([[1, u], [v, 1+v*u]]).det() == 1, "determinant action")
    g, gb = a+I*b, a-I*b
    h, hb = (X+I*c*z*z)/gb, (X-I*c*z*z)/g
    zero((h*hb*(a*a+b*b)-k*(d*k+2*j*z**3)).cancel())
    zero((h*gb-X-I*c*z*z).cancel())
    zero((hb*g-X+I*c*z*z).cancel())
    rho = s+A*z*z/(2*s)
    trial = rho*k+j*z**3/s
    require(Poly(expand(trial**2-F), z).as_expr().subs(s**2, -31).expand().coeff(z, 0) == 0,
            "central branch")
    for n in range(4):
        require(expand(trial**2-F).coeff(z, n).subs(s**2, -31) == 0, "precision four")
    print("Gaussian, affine, determinant and fourth-precision charts verified")


if __name__ == "__main__":
    elimination()
    charts()
