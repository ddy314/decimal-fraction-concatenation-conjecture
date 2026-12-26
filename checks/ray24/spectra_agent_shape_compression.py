"""Exact checks for the compression of unlimited second-variable degree."""
from fractions import Fraction as Q
from math import factorial, gcd

from sympy import Matrix, Poly, Rational, expand, eye, symbols, zeros
from sympy.polys.matrices import DomainMatrix


def coefficient_matrix(P, T, Y, a, shifts):
    p = Poly(P, T, Y)
    M = p.degree(Y)
    return Matrix(M+shifts, (a+1)*shifts, lambda i, u:
                  p.nth(u//shifts, i-u % shifts) if i >= u % shifts else 0)


def check_case(P, T, Y, a, X, k, z, expected_s):
    p = Poly(P, T, Y)
    c, n = 2*a, (a+1)*(2*a+1)
    H = max(map(abs, p.coeffs()))
    M = p.degree(Y)
    mstar = 2**(a+a*c)*(a+1)*(c+1)**a*(n*H)**n
    assert z > max((a+1)*139**a*(n*H)**n, mstar**(2*a))
    assert 5*z < k < 6*z and gcd(k, z) == 1 and abs(X) < 139*z**2
    x, y = Rational(X, k), Rational(z, k)
    C = Poly(P.subs(T, x)*k**a, Y, domain="ZZ")
    D = C.exquo(Poly(k*Y-z, Y, domain="ZZ"))
    assert p.eval({T: x, Y: y}) == 0
    carry = Matrix([D.nth(i) for i in range(M+c)])
    for i in range(M+c):
        old = D.nth(i-c) if i >= c else 0
        assert z**c*D.nth(i) == k**c*old-sum(
            k**h*z**(c-1-h)*C.nth(i-h) for h in range(min(i+1, c)))
    A = coefficient_matrix(P, T, Y, a, c)
    assert A.row_join(carry).rank() == A.rank()
    coeff = A.gauss_jordan_solve(carry)
    coeff = coeff[0].subs({p: 0 for p in coeff[1]})
    S = []
    for j in range(a+1):
        A_j = sum(coeff[j*c+h]*Y**h for h in range(c))
        S.append(expand(k**a*x**j-(k*Y-z)*A_j))
    assert sum(S[j].subs(Y, y)*T**j for j in range(a+1)) == \
        sum(k**a*x**j*T**j for j in range(a+1))
    L = coefficient_matrix(P, T, Y, a, c+1)
    assert L*Matrix([Poly(f, Y).nth(h) for f in S for h in range(c+1)]) == zeros(L.rows, 1)
    B = L.extract(list(L.T.rref()[1]), range(n))
    E = zeros(a+1, n)
    for j in range(a+1):
        for h in range(c+1):
            E[j, j*(c+1)+h] = Y**h
    # Pick a row basis over Q(Y); first retain the numerical pivot rows.
    pivots = DomainMatrix.from_Matrix(Matrix.vstack(B, E, eye(n)).T).rref(method="FF")[1]
    I = [i-B.rows for i in pivots if B.rows <= i < B.rows+a+1]
    s = len(I)
    assert 1 <= s <= a and s == expected_s
    extras = [i-B.rows-a-1 for i in pivots if i >= B.rows+a+1]
    Stack = Matrix.vstack(B, E.extract(I, range(n)), eye(n).extract(extras, range(n)))
    sub = [i for i in range(n) if i not in extras]
    # Delete the coordinate rows and their pivot columns. All determinants
    # have the same orientation change, so this cancels in the identities.
    Stack = Stack.extract(range(B.rows+s), sub)
    delta = expand(Stack.det(method="domain-ge"))
    assert delta != 0
    total = 0
    for j in range(a+1):
        if j in I:
            continue
        G = delta*T**j
        for b, h in enumerate(I):
            A1 = Stack.copy()
            A1[B.rows+b, :] = E.extract([j], sub)
            G -= A1.det(method="domain-ge")*T**h
        g = Poly(G, T, Y)
        assert g.degree(Y) <= c*s and not g.is_zero
        assert sum(map(abs, g.coeffs())) <= (a+1)*(c+1)**a*(n*H)**n
        assert g.eval({T: x, Y: y}) == 0
        assert g.rem(Poly(T-2-Y, T, Y)).is_zero
        total += Poly(P, T).nth(j)*g.as_expr()
    assert expand(delta*P-total) == 0


def examples():
    T, Y = symbols("T Y")
    z = 10**1300
    k = 5*z+1
    X = 2*k+z
    low = T-2-Y
    for a, extra, s in (
        (1, 1-Y**14+Y**101, 1),
        (2, 1+T*Y**22-Y**67, 1),
        (2, (1+T+Y**2)*(1-Y**47), 2),
        (3, 1+Y**18*T+Y**48*T**2, 1),
        (3, (1+T*Y**31)*(1-Y-T), 2),
    ):
        check_case(low*extra, T, Y, a, X, k, z, s)


def exp_lower(t):
    return sum(Q(t**j, factorial(j)) for j in range(90))


def thresholds():
    assert 139 < exp_lower(5) and 28 < exp_lower(4)
    assert 2 < exp_lower(Q(7, 10)) and 7 < exp_lower(2)
    assert 12000000 < exp_lower(Q(82, 5))
    # Compare constant and log H coefficients separately.
    for a, b, c0, c1, digits in [(2, 12, 60000, 2200, 1087),
                                  (3, 20, 2937*90, 2937*2, 392)]:
        c = 2*a
        d, n = a*c, (a+1)*(c+1)
        s = 2*a*a-a
        R = 4*s*(s+1)
        assert 2+5*a+4*n < c0 and n < c1
        assert 2*a*((a+d)*Q(7, 10)+2+2*a+4*n) < c0 and 2*a*n < c1
        assert 3*(a+1)*(d+1)*2**(a+d) < exp_lower(b)
        assert (a*(R+4)+3*s)*(2*b+a*Q(82, 5)) < c0
        assert 2*(a*(R+4)+3*s) <= c1
        assert 64**2*60 < exp_lower(13)
        assert 45000+2200*Q(13, 2) < c0 and 2200 <= c1
        log10lower = sum(2*Q(9, 11)**j/j for j in range(1, 80, 2))
        assert (2418706-c1*digits)*log10lower > c0
    for degree in range(1, 500):
        assert (degree+1)**degree < 3*degree**degree


if __name__ == "__main__":
    examples()
    thresholds()
    print("Carry relations, polynomial kernel minors, factor transfer and thresholds verified")
