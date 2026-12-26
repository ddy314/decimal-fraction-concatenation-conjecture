"""Tripling on the determinant curve and recovery of the degree-twelve section."""

from sympy import Poly, cancel, symbols

from window_gap import require


def tripling_factors(x, a, b):
    H = x**4-6*b*x**2-4*a*b*x-3*b**2
    J = 3*x**4+4*a*x**3+6*b*x**2-b**2
    D = (x**8+4*a*x**7+28*b*x**6+28*a*b*x**5+
         (16*a*a*b+6*b*b)*x**4+28*a*b*b*x**3+28*b**3*x*x+4*a*b**3*x+b**4)
    return H, J, D


def check_formulas():
    x, a, b = symbols("x a b")
    F = x*(x*x+a*x+b)
    tangent_y = (3*x*x+2*a*x+b)/2
    x2 = (x*x-b)**2/(4*F)
    slope_y = (2*F-tangent_y*(x-x2))/(x-x2)
    x3 = cancel(slope_y**2/F-a-x-x2)
    H, J, D = tripling_factors(x, a, b)
    require(cancel(x3-x*H**2/J**2) == 0, "abscissa of the triple")
    require(cancel(slope_y*(x-x3)/F-1-H*D/J**3) == 0, "ordinate of the triple")
    U, V, N, P, A, c, f, d = symbols("U V N P A c f D")
    W2 = d*U*U+2*f*c*N*U-31*c*c*V*V
    Delta = d*d-4*f*f*c*c*A
    M = d*(W2+31*c*c*V*V)-62*f*f*c*c*P*V*V
    G = d*N*U+f*c*(N*N+A*U*U)
    require(cancel(M-Delta*U*U-2*f*c*G+
                   2*f*f*c*c*(N*N-A*U*U+31*P*V*V)) == 0, "recovering U squared")


def square_polynomial(poly, p):
    """Exact square root from descending coefficients in odd characteristic."""
    if poly.is_zero:
        return poly
    if poly.degree() % 2:
        return None
    n = poly.degree()//2
    a = next((x for x in range(1, p) if (x*x-int(poly.LC())) % p == 0), None)
    if a is None:
        return None
    inv = pow(2*a, -1, p)
    coeffs = [a]
    for j in range(1, n+1):
        q = sum(coeffs[k]*coeffs[j-k] for k in range(1, j))
        coeffs.append((int(poly.nth(2*n-j))-q)*inv % p)
    root = Poly.from_list(coeffs, *poly.gens, modulus=p)
    return root if root*root == poly else None


def finite_tripling():
    p, f, t = 1009, 496, 500
    C, h, S = 2976*t*t*pow(5, -1, p), 25*t, 3264*t*t-31
    r = symbols("r")
    pol = lambda g: Poly(g, r, modulus=p)
    for k in range(1, p):
        rhs = (S*k*k-(C-h*k)**2) % p
        X = next((i for i in range(1, p) if i*i % p == rhs), None)
        if not X or (C-h*k) % p == 0:
            continue
        P = pol(r*r+1)
        c = 5*k*pow(6*t, -1, p) % p
        mu = pol(((C-h*k)*r+X)*pow(k*h, -1, p))
        n = pol((X*r-(C-h*k))*pow(k, -1, p))
        Z = pol(f*t*r+5*X*pow(6*t, -1, p))
        A, B, D = 3264*P-625*mu**2, P-mu**2, 2639*c*c+f*f*P
        a, b0 = -31*(P*D-2*A*c*c), 775**2*c**4*B
        b = A*b0
        Delta = D**2-4*f*f*c*c*A
        support = A*B*P*Delta*Z
        if support.degree() != 11 or not support.is_sqf:
            continue
        G = D*n*t+f*c*(n*n+A*t*t)
        # Replacing x by b0/Z^2 means the integral model has a Z^2 and b Z^4.
        H, J, L = tripling_factors(b0, a*Z**2, b*Z**4)
        W, V, G3 = Z*J, H, G*L
        common = W.gcd(V)
        W, V = W.exquo(common), V.exquo(common)
        G3 = G3.exquo(common**2)
        require(G3*G3 == A*W**4+a*W*W*V*V+b0*V**4, "homogeneous triple")
        M = D*(W*W+31*c*c*V*V)-62*f*f*c*c*P*V*V
        U2 = (M-2*f*c*G3).exquo(Delta)
        U = square_polynomial(U2, p)
        require(U is not None and U.gcd(V).degree() == 0, "reduced parameter")
        N = (W*W+31*c*c*V*V-D*U*U).exquo(2*f*c*U)
        require(N*N == A*U*U-31*P*V*V, "first square")
        require(W*W == D*U*U+2*f*c*U*N-31*c*c*V*V, "second square")
        require(max(U.degree(), V.degree()) == 12, "first moving degree")
        require(max((b0*V**2).degree(), (W**2).degree()+4) == 30,
                "height of the triple")
        print(f"Triple lifted in characteristic {p}, k={k}, X={X}, parameter degree 12")
        return
    raise ArithmeticError("no smooth finite pencil")


if __name__ == "__main__":
    check_formulas()
    finite_tripling()
