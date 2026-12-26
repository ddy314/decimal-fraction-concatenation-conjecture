"""Integer and symbolic checks for the rotated Gram coefficient estimate."""
from math import comb, factorial
import sympy as sp


def check():
    U, V, R1, R2, T1, T2, s, t, a = sp.symbols("U V R1 R2 T1 T2 s t a")
    R, T = sp.Matrix([R1, R2]), sp.Matrix([T1, T2])
    D, M, F = R.dot(R), R.dot(T), T.dot(T)
    A, B = V*R+U*T, U*R-31*V*T
    norm = U**2+31*V**2
    assert sp.expand(D*F-M**2-R.row_join(T).det()**2) == 0
    assert sp.expand(A.row_join(B).det()+norm*R.row_join(T).det()) == 0
    assert sp.expand(B.dot(B)+31*A.dot(A)-norm*(D+31*F)) == 0
    assert sp.expand((1-a*V**2)*D-2*a*U*V*M+(31-a*U**2)*F
                     -(D+31*F-a*A.dot(A))) == 0
    eq = (U+s*V)**2*(D-31*F+2*s*M) - (B+s*A).dot(B+s*A)
    assert sp.rem(eq, s**2+31, s) == 0
    assert sp.rem((1+s)*(1-s)*(1+2*s)*(1-2*s), s**2+31, s) == 4000

    d, m, f = (2+t+1/t)/4, (t-1/t)/(4*s), (2-t-1/t)/124
    assert sp.cancel(d+31*f-1) == 0
    assert sp.cancel(d-31*f+2*s*m-t) == 0
    assert sp.cancel((d*f-m*m).subs(s**2, -31)) == 0
    for coord in (d, m, f):
        coeff = sp.Poly(sp.cancel(124*s*t*coord), s, t)
        assert all(x.is_Integer for x in coeff.coeffs())
        assert sum(abs(x)*6**i for (i, j), x in coeff.terms()) < 1000
    for n in range(1, 60):
        for j in range(1, n//2+1):
            assert sum(comb(i+j-1, j-1) for i in range(n//2-j+1)) <= 2**n
    # Normal form on the affine determinant quadric.  Check both parities
    # of the remaining M-degree, including the largest denominator.
    x, y, w, Z = sp.symbols("x y w Z")
    for q in (1, 10, 100):
        c = sp.Rational(744, 5)*q**2
        assert 25*(1+c**2) < 2**46 < sp.Rational(8, 3)**34
        det = y**2-x*w+c**2
        for e in range(14):
            j = e//2
            normal = sp.rem(25**j*y**e, det, y)
            assert sp.expand(normal-(25*x*w-25*c**2)**j*y**(e % 2)) == 0
            assert sp.Poly(normal, x, y, w).domain == sp.ZZ
        elim = sp.resultant(Z**2-x*w, Z-y, Z)
        assert sp.rem(elim, det, y) == -c**2
        assert sp.rem(elim+c**2, det, y) == 0
    assert 62*6+12*139 < 3720
    for r in (2, 3):
        bound = sp.Rational(16, 2*factorial(r))*3**r*(2*r+5)*(r+2)*(4*r+4)**(r+1)*(3*r)**2/4
        assert bound < 10**10
    assert 10**14*10*4*4*4 < 10**20
    assert 3*10**20*4**7 < 10**27
    assert 1+31*3 < 100


if __name__ == "__main__":
    check()
    print("Verified the Gram rotation, conic, coefficient bounds and logarithm constants.")
