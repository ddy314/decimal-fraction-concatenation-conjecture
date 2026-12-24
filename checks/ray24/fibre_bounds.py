"""Integer checks for the two split-fibre bounds in a2-ray24-fibres.md."""
from fractions import Fraction
from math import factorial

from sympy import Matrix, Poly, ZZ, expand, symbols

# (degree, size of selected group): (N_zero,r_zero,N_infinity,r_infinity)
PARAMETERS = {
    (4, 2): (8, 12, 5, 6),
    (6, 2): (8, 12, 7, 8),
    (6, 4): (76, 109, 14, 15),
    (8, 2): (32, 107, 8, 9),
    (8, 4): (20, 29, 13, 14),
    (8, 6): (27, 28, 27, 28),
}


ODD_INFINITY = {(2, 1): (1, 2), (4, 1): (3, 4), (4, 3): (11, 12),
                (6, 1): (5, 6), (6, 3): (9, 10), (6, 5): (29, 30)}


def margins():
    # Exact strict lower bounds on log_10(2), log_10(5).
    assert 2**100000 > 10**30102
    assert 5**100000 > 10**69896
    assert factorial(16) < 256**6
    assert set(PARAMETERS) == {(d, i) for d in range(2, 9, 2)
                               for i in range(2, d, 2)}
    assert set(ODD_INFINITY) == {(d, i) for d in range(2, 8, 2)
                                 for i in range(1, d, 2)}
    tables = PARAMETERS | {k: (0, 0, *v) for k, v in ODD_INFINITY.items()}
    for (d, i), params in tables.items():
        for infinity in ((True,) if i % 2 else (False, True)):
            n, r = params[2*infinity:2*infinity+2]
            m = d*(n+1)-d*(d-1)//2
            assert n >= d-1 and m > i*r
            assert 2*m+1 < 256**2
            q = 2 + Fraction((2+r*(d-i+1))*i*r, m-i*r)
            vanish = d-1+6+d*q
            if infinity:
                assert r > n
                size = (q+n+r*(d+5+2*(d-i)))/(r-n)
                limit = 4157
            else:
                alpha = next(Fraction(a, 100000) for a in (30102, 69896, 100000)
                             if a*d > 100000*i)
                assert r*alpha > n
                size = (q+n+r*(2*d-i))/(r*alpha-n)
                limit = 78266 if d == 6 else 58471
            assert max(size, vanish) <= limit
    h = 100*9**2 + 4*(65975+372000+2214144+3100)
    assert 256*h < 10**10 and 256*2**16*h < 10**15
    for e, b, a in [(78266, 15, 7), (4157, 15, 283),
                    (58471, 10, 15), (4157, 10, 285)]:
        assert e*(b+2*a) < 2418706


def truncated_map():
    """Check rank and integral remainders, including ramified examples."""
    x, t = symbols("x t")
    for f, g in [((2*x-1)**2, (3*x+2)**2),
                 (4*x*x+1, 5*x*x+x-1),
                 ((x-3)**3, 2*x+5)]:
        d = 4
        h = Poly(f*g + t*(2*x**3-7*t*x+1) - 5*t**4, x, domain=ZZ[t])
        a = h.LC()
        for r in range(1, 5):
            j = r*Poly(g, x).degree()
            cols = []
            for u in range(d):
                for v in range(r):
                    b = Poly(g**r*x**u*t**v, x, domain=ZZ[t])
                    rem = b
                    for k in range(d+j-1, d-1, -1):
                        rem = rem.mul_ground(a)-h*Poly(rem.nth(k)*x**(k-d),
                                                       x, domain=ZZ[t])
                    assert rem.degree() < d
                    assert (b.mul_ground(a**j)-rem).rem(h).is_zero
                    coeffs = Poly(rem.as_expr(), x, t)
                    cols.append([coeffs.nth(i, j0) for i in range(d)
                                 for j0 in range(r)])
            matrix = Matrix(cols).T
            assert matrix.rank() == r*Poly(f, x).degree()
            assert all((matrix*w).is_zero_matrix for w in matrix.nullspace())


def ray_identities():
    k, z, X = symbols("k z X")
    p = 65975*k**2 + 372000*k*z - 2214144*z**2
    P = z**2*p-3100*k**2
    assert expand(P - (100*(816*z**2-31)*k**2
                       - (1488*z**2-125*z*k)**2)) == 0
    a, b, c, d = symbols("a b c d")
    A = a*k**4+b*k**2+c
    H0 = A**2+31*d**2*k**4
    assert expand(H0-(A+X*d*k**2)*(A-X*d*k**2)).subs(X**2, -31) == 0


if __name__ == "__main__":
    margins()
    truncated_map()
    ray_identities()
    print("split fibres: exact height margins, truncated multiplication and ray identities verified")
