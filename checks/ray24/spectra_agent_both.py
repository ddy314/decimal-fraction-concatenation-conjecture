"""Exact finite checks for the two harmonic coordinates and tensor comparison."""
from itertools import product

from sympy import Matrix, Rational, Symbol, diag, eye, kronecker_product, log, simplify, symbols


def coordinates():
    a, b, c = Rational(2639, 4), 3720, Rational(744, 5)
    disc = b*b + 4*a*c*c
    assert disc == 4*c*c*816 and 816 == 16*51
    # The negative root is negative and the positive root exceeds 1/4.
    assert a+b/4-c*c/16 > 0 and a > 0
    # Reduce in Q(i,s,k,z,X,r_+,r_-) modulo the four defining relations.
    from sympy import groebner, fraction, cancel
    k, z, X, s, i, rp, rm = symbols('k z X s i rp rm')
    H = a*k*k+b*k*z-c*c*z*z
    G = groebner([s*s+31, i*i+1, X*X+31*k*k-z*z*H,
                  rp+rm-b/c**2, rp*rm+a/c**2],
                 s, i, X, rp, rm, k, z)
    B = (X+s*k)/(i*c*z*(z-rp*k))
    C = (X+s*k)/(i*c*z*(z-rm*k))
    lam = i*c*(rp-rm)/(2*s)
    for f in [H+c*c*(z-rp*k)*(z-rm*k),
              31*lam**2-816,
              B*C-(X+s*k)/(X-s*k),
              B/C-(z-rm*k)/(z-rp*k),
              B-C-lam*z*(B*C-1),
              (B-1)*(C+1)-(1+lam*z)*(B*C-1),
              (B+1)*(C-1)-(1-lam*z)*(B*C-1),
              B.subs(s, -s)-1/C]:
        assert G.reduce(fraction(cancel(f))[0])[1] == 0


def comm(A, B):
    return A*B - B*A


def stability():
    a, b, d = symbols('a b d', positive=True)
    Z, R, I = diag(1, -1), Matrix([[0, 1], [1, 0]]), eye(2)
    left_z, right_z = kronecker_product(Z, I), kronecker_product(I, Z)
    left_r, right_r = kronecker_product(R, I), kronecker_product(I, R)
    D = left_z+right_z
    J = left_z+d*right_r
    K = a*left_r+b*right_r
    assert J-comm(D, comm(D, J))/4 == left_z
    assert comm(left_z, comm(left_z, K)) == 4*a*left_r
    rows = [list(kronecker_product(x, y)) for x, y in product((I, Z, R, Z*R), repeat=2)]
    assert Matrix(rows).rank() == 16


def wedge(A, B):
    return Matrix([A[l]*B[h]-A[h]*B[l] for h in range(4) for l in range(h)])


def tensor():
    # Coordinate order 00, 10, 01, 11.
    a, b, x, y, dx, dy, da, db = symbols('a b x y dx dy da db')
    line = Matrix([1, x, y, x*y])
    left, right = line.diff(x), line.diff(y)
    tangent = a*left+b*right
    q = wedge(line, tangent).applyfunc(simplify)
    assert q == Matrix([a, b, -a*y+b*x, a*y+b*x, b*x**2, a*y**2])
    # Extract the two binary squares, with the middle entry undoubled.
    assert simplify(
        q[0]*q[5]-((q[3]-q[2])/2)**2) == 0
    assert simplify(q[1]*q[4]-((q[3]+q[2])/2)**2) == 0
    t = Symbol('t')
    sub = {x: dx*t, y: dy*t, a: a+da*t, b: b+db*t}
    dl = line.subs(sub).diff(t).subs(t, 0)
    dw = tangent.subs(sub).diff(t).subs(t, 0)
    columns = Matrix([[0, 0], [b, 0], [-a, 0], [0, 1]])
    assert Matrix.vstack(dl.T, dw.T)*columns == Matrix(
        [[b*dx-a*dy, 0], [b*da-a*db, b*dx+a*dy]])
    assert dl[3] == 0
    for n3, n2, n1 in product(range(9), repeat=3):
        savings = sum(max(q-1, 0) for q in (n3, n2, n1)) + int(min(n3, n2, n1) > 0)
        assert n3+n2+n1-savings <= 2


def bands():
    m = Symbol('m', positive=True)
    u = Symbol('u', positive=True)
    lo, hi = m-Rational(1, 2), m+Rational(1, 2)
    f1 = 2*log(u)+(2*m-1)/u
    f2 = -2*log(u)-(2*m+1)/u
    assert simplify(f1.diff(u)-(1-2*(m-u))/u**2) == 0
    assert simplify(f2.diff(u)-(1-2*(u-m))/u**2) == 0
    area = f1.subs(u, m)-f1.subs(u, lo)+f2.subs(u, hi)-f2.subs(u, m)
    assert simplify(area+2*log(lo)-4*log(m)+2*log(hi)) == 0
    # The four harmonic targets under (t+i)/(t-i).
    from sympy import I
    assert {simplify((t+I)/(t-I)) for t in (0, 1, -1)} | {1} == {1, -1, I, -I}


if __name__ == '__main__':
    for check in (coordinates, stability, tensor, bands):
        check()
        print(check.__name__, 'OK')
