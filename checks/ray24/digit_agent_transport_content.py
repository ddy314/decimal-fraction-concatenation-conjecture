"""Exact substitutions and degree budgets for the variable common divisor."""

from sympy import Matrix, Poly, Rational, cancel, degree, fraction, symbols

from window_gap import require


def charts():
    A, j, c = Rational(2639, 4), 1860, Rational(744, 5)
    h = j/c
    xi = c*c/j
    x, alpha, b, l = symbols("x alpha b l")
    u = x-xi
    y = alpha*u
    T2 = (y*y-2*j*x+c*c-A*x*x)/x**2
    d = T2+A
    B, L = x*b, y*b+l
    V = y*B-x*L
    W = y*L-(d*x+j)*B
    D = L*L-d*B*B
    G = d*V-j*L
    require(A+h*h == 816 and T2.subs(x, xi) == -816, "intersection points")
    require(cancel(y*y-(T2+816)*x*x+h*h*u*u) == 0, "shifted variables")
    for f, target in zip((V, W, D, G),
                         (-x*l, j*u*b+y*l, l*l+2*y*l*b+(2*j*x-c*c)*b*b,
                          -(y*y-j*u)/x*l-j*y*b)):
        require(cancel(f-target) == 0, "row substitution")
    weights = [2, 1, 2, 0, 1, -1, -1, -2, 0]
    rows = [0, 0, 0, 1, 1, 1, 1, 2, 1]
    extra = [4, 2, 4, 2, 4, 0, 0, 0, 2]
    denom = [2, 0, 0, 0, 0, 0, 0, 0, 1]
    growth = [0, 1, 1, 1, 1, 1, 1, 1, 1]
    for i, f in enumerate((T2, x, y, B, L, V, W, D, G)):
        num, den = fraction(cancel(f))
        require(2*(weights[i]+rows[i]) == extra[i], "cost after subtracting row degree")
        require(degree(den, x) <= denom[i] and len(Poly(den, x).terms()) == 1,
                "only a power of x in the denominator")
        require(degree(num, x)-degree(den, x) <= growth[i], "growth at infinity")
        require(2*denom[i] <= extra[i] and 2*(growth[i]-rows[i]) <= extra[i],
                "uniform budget")


def content():
    z, k, X, g = symbols("z k X g")
    c, h = Rational(744, 5)*z*z, Rational(25, 2)*z
    d = Rational(2639, 4)*z*z-31
    S, H, G = d+h*h, c*c/18, h*c/3
    m = H/G
    Y = d*k+h*c
    F = d*k*k+2*h*c*k-c*c
    T = Matrix([[Y, -X], [d*X, -Y]])/(g*G)
    delta = T*Matrix([k, X])-3*Matrix([6*m-k, -X])/g
    for t in [*delta, Y*Y-d*X*X-c*c*S]:
        require(cancel(t).expand().subs(X**2, F).expand() == 0, "transport identity")
    require(135**2+Rational(5500**2, 659) < 259**2, "linear form margin")
    require(5500**2+660*135**2 < 6600**2, "parallel length margin")
    require(cancel(c/h-6*m) == 0, "intersection k")


if __name__ == "__main__":
    charts()
    content()
    print("Intersection charts, nine degree budgets and transport identities verified")
