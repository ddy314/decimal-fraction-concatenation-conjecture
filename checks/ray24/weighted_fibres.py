"""Exact checks for split homogeneous quartics at the decimal place."""
from fractions import Fraction as Q
from math import factorial
from sympy import Matrix, Poly, expand, symbols, sqrt

# i, N, r, pigeonhole exponent, lower share, exponent for |A|, final bound
CASES = (
    (1, 7, 13, 228, Q(30102, 100000), Q(52, 100), 1000),
    (2, 6, 5, 20, Q(69896, 100000), Q(52, 100), 101),
    (3, 5, 3, 12, Q(1), Q(52, 100), 66),
    (2, 5, 4, 12, Q(69896, 100000), Q(1, 2), 75),
)


def margins():
    assert 2**100000 > 10**30102 and 5**100000 > 10**69896
    for i, n, r, u, alpha, upper, bound in CASES:
        assert r > n//2
        eqs = inp = 0
        free = 4-i
        size = u*free
        for j in range(1, r):
            w = (j+1)//2
            d = n+(2-i)*j
            m = min(4, max(n-2*j+1, 0))
            eqs += d+1
            inp += (u+1+w)*(d+1)
            free += d+1-i+m
            size += (u+w)*(d+1-i) + (u+w+1-j)*m
        assert free-eqs == 2*n-i*r > 0
        assert size > inp and 10**(12*(size-inp)) > 9**eqs
        # The bound for the nonzero case absorbs the factor 3^N at the exact centre.
        assert 2*n*3**n <= 10**12
        assert (u+2 + r*max(i, 4-i)) < bound*(r*alpha-n*upper)
        assert 3*factorial(2+n//2)*(2*n)**2 < 10**12
        assert n//2 + 2*(u+1)+1 < bound*(1-upper)
    assert 16 * max(20, 10**4) < 10**12
    for b, target in ((1000, 1100), (101, 102), (75, 80)):
        # z < (10^12 h)^b implies h > z^(1/target).
        assert 2418706*(target-b) > 12*b*target


def forms(x, y, degree):
    return [x**j*y**(degree-j) for j in range(degree+1)]


def complement(f, x, y, degree):
    """A coordinate complement to the multiples of f in binary degree degree."""
    full = forms(x, y, degree)
    sub = [f*t for t in forms(x, y, degree-Poly(f, x, y).total_degree())]
    if not sub:
        return full
    piv = Matrix([[Poly(v, x, y).coeff_monomial(w) for w in full] for v in sub]).rref()[1]
    return [v for j, v in enumerate(full) if j not in piv]


def recurrences():
    x, y, z = symbols("x y z")
    for i, n, r, *_ in CASES:
        # Include non-squarefree special fibres, with a zero at infinity.
        f, g = y**i, (x-y)**(4-i)
        G, c = 3*x**2 - x*y + 5*y**2, -11
        P = f*g + z*G + c*z**2
        U = [0]*r
        T = [0]*r
        unknowns = []

        def new(vec):
            t = symbols("u%d:%d" % (len(unknowns), len(unknowns)+len(vec)))
            unknowns.extend(t)
            return sum(a*b for a, b in zip(t, vec))

        U[0] = new(complement(g, x, y, n-i))
        T[0] = f*U[0]
        rows = []
        for j in range(1, r):
            U[j] = new(forms(x, y, n-i+(2-i)*j))
            T[j] = new(complement(f*g, x, y, n-2*j))
            rel = g**j*T[j] - f*U[j] - G*U[j-1]
            if j >= 2:
                rel -= c*g*U[j-2]
            rows.extend(Poly(rel, x, y).coeffs())
        assert len(unknowns)-len(rows) >= 2*n-i*r
        # Evaluate at integers to check the triangular identity economically.
        val = {t: (-1)**j*(j+1) for j, t in enumerate(unknowns)}
        for a, b in [(1, 1), (3, -4), (0, 1), (1, 0)]:
            val.update({x: a, y: b})
            U0 = [v.xreplace(val) if v != 0 else 0 for v in U]
            T0 = [v.xreplace(val) if v != 0 else 0 for v in T]
            g0, f0, G0 = [v.subs({x: a, y: b}) for v in (g, f, G)]
            R = g0**r*sum(z**j*T0[j] for j in range(r))
            R -= P.subs({x:a,y:b})*sum(g0**(r-1-j)*U0[j]*z**j for j in range(r))
            for j in range(1, r):
                R -= z**j*g0**(r-j)*(g0**j*T0[j]-f0*U0[j]-G0*U0[j-1]
                                      -(c*g0*U0[j-2] if j>1 else 0))
            assert all(Poly(expand(R), z).nth(j)==0 for j in range(r))


def angular_cases():
    a, b, z, u, v = symbols("a b z u v")
    k = a**2+b**2
    U = Matrix([a**2-b**2, 2*a*b])
    assert expand(U.dot(U)-k**2)==0
    # det((u,v),L(u,v))=u^2-3v^2 is irreducible, but its pullback splits.
    L = Matrix([[0,3],[1,0]])
    H = U.row_join(L*U).det()
    assert expand(H-(a*a+4*a*b+b*b)*(a*a-4*a*b+b*b))==0
    for L in (L, Matrix([[1,-1],[0,1]])):
        H = U.row_join(L*U).det()
        P = 10*H+125*z*k-1488*z*z
        assert Poly(P,a,b,z).is_irreducible
    # The first projection criterion in the example uses sqrt(1+3)=2.
    assert sqrt(1+3)==2


if __name__ == "__main__":
    margins()
    recurrences()
    angular_cases()
    print("weighted fibres: all four integer budgets, contact recurrences and angular tests verified")
