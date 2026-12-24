"""Exact budgets, multiplication, and rank tests for the second fibre."""
from fractions import Fraction as Q
from sympy import Matrix, Poly, expand, resultant, symbols

CASES = [(1, 4, 394, 1660), (2, 2, 102, 560), (3, 1, 50, 260), (4, 1, 28, 220)]


def margins():
    for j, r, u, target in CASES:
        m, k = j*r-1, 8*r-2
        assert 2 <= m <= 3 and u > 2*r
        assert k == 2*(m+4*r-j*r)
        h = (j*r-2)*u - 4*r*j*r - 6*r*k
        assert h >= 0 and 10**(12*h) > 15**(k+j*r)
        assert Q(48,100)*target > 2*u+3
        assert (Q(48,100)*j*r-Q(52,100)*m)*target > 47*r+u+2
    assert 160*(5*Q(48,100)-Q(208,100)) > 51
    for b, target in ((1660,1700), (560,570), (220,230)):
        assert (target-b)*2418706 > 12*b*target
    assert 10**12 > 3**8


def identities():
    Z, c, d, G, H, M, N, t = symbols("Z c d G H M N t")
    P, R = c*Z**2+G*Z+H, d*Z**2+N*Z+M
    a, b = c*M-d*H, c*N-d*G
    F = a**2-b*(M*G-N*H)
    L = Matrix([[c*a, -b*H], [c*b, c*a-b*G]])
    assert expand(resultant(P,R,Z)-F)==0
    assert expand(resultant(P,R-t,Z)-F+t*(2*a*c-b*G-c**2*t))==0
    assert expand(L.det()-c**2*F)==0
    assert expand(c**2*R-L[0,0]-Z*L[1,0]-c*d*P)==0
    assert expand(c**2*R*Z-L[0,1]-Z*L[1,1]-(c*d*Z+b)*P)==0


def rank_trials():
    # P = Z^2 - (x^4 + y^4), specialized at y=1. Both examples allow
    # arbitrarily repeated factors of the octic in the divisibility test.
    x = symbols("x")
    base = x**4+1
    for j, r, _, _ in CASES:
        m = j*r-1
        for N, M, g in ((0, x**4, x**j), (x**2, x**2, x**j)):
            # Q = NZ + M, F = M^2 - N^2 base is x^8 or -x^8.
            F = M**2-N**2*base
            assert Poly(F,x).rem(Poly(g,x)).is_zero
            L = Matrix([[M, N*base], [N, M]])**r
            cols = []
            for k, degree in [(0, m), (1, m-2)]:
                for i in range(degree+1):
                    col = []
                    for v in L[:, k]:
                        f = Poly(v*x**i,x).rem(Poly(g**r,x))
                        col += [f.nth(t) for t in range(j*r)]
                    cols.append(col)
            assert len(cols)==2*m
            assert Matrix(cols).rank() <= j*r
        # Rank-one reduction at a repeated root.
        # Choose P = Z^2 - (x^4 + 1), Q = Z + 1. Its resultant is -x^4.
        for g in [x**j]:
            L = Matrix([[1,base],[1,1]])**r
            cols = []
            for k, degree in [(0, m), (1, m-2)]:
                for i in range(degree+1):
                    cols.append([Poly(v*x**i, x).nth(t) for v in L[:,k]
                                 for t in range(j*r)])
            assert Matrix(cols).rank() == j*r


def angular():
    x, y, Z = symbols("x y Z")
    U = Matrix([x*x-y*y,2*x*y])
    D, L, C = 2976, Matrix([[0,1],[13195,0]]), Matrix([0,37200])
    V = L*U+Z*C
    P = 10*U.row_join(V).det()+125*D*Z*(x*x+y*y)-1488*D*Z**2
    R = V.dot(V)-816*D**2*Z**2
    assert L.det()!=0
    assert Poly(P.subs(Z,0),x,y).is_irreducible
    assert Poly(P,x,y,Z).is_irreducible
    F = Poly(resultant(P,R,Z),x,y)
    assert F.total_degree()==8
    assert min(m[1] for m in F.monoms())==4


if __name__=="__main__":
    margins()
    identities()
    rank_trials()
    angular()
    print("octic: budgets, resultant, multiplication, repeated-factor ranks and angular example verified")
