"""Algebra and rank inequalities for the minimal positive constant frame."""
import sympy as sp


def check():
    t, x, Y = sp.symbols("t x Y")
    A, b, c = sp.Rational(2639, 4), 3720, sp.Rational(744, 5)
    d = A*t*t-31
    g = b/(2*A)
    h = (5*g**2+c**2/A)/2
    z = t-g*t**2*x+h*t**3*x**2
    diff = sp.Poly(A*z**2+b*z**3*x-c**2*z**4*x**2-A*t**2, x)
    assert all(diff.nth(i) == 0 for i in range(3))
    assert 2639 % 13 == 0 and 2639 % 169 != 0
    assert all((i*i+31) % 13 != 0 for i in range(13))

    # Coefficients of the successive derivatives of a mixed column.
    for j in range(6):
        co = sp.symbols("c0:6")
        v = sp.Matrix([co[i] if i <= j else 0 for i in range(6)])
        columns = list(sp.eye(6).columnspace()[:j])
        for a in range(6-j):
            columns.append(v)
            # Derivatives of all existing coefficients enter at order <= j+a.
            lower = sp.Matrix([sp.Symbol(f"d{a}_{i}") if i <= j+a else 0
                               for i in range(6)])
            v = sp.Matrix([0, *v[:-1]]) + lower
        assert sp.Matrix.hstack(*columns).det() == co[j]**(6-j)
        for index in (1, 2):
            if j > index:
                assert 2+(index-j)*(6-j) < 0
            else:
                assert 2*(6-j) > 4

    P, Q, P1, Q0, P0 = [sp.Function(f)(t) for f in ("P", "Q", "P1", "Q0", "P0")]
    H = P+Y*Q
    G = P1+Y*Q0
    R = sp.expand((H+x*G+x*x*P0).subs(t, z).series(x, 0, 3).removeO().doit())
    assert sp.expand(R.coeff(x, 1)-G+g*t**2*sp.diff(H, t)) == 0
    assert sp.expand(R.coeff(x, 2)-P0+g*t**2*sp.diff(G, t)
                     -h*t**3*sp.diff(H, t)-g*g/2*t**4*sp.diff(H, t, 2)) == 0

    def reduce_y(f):
        return sp.rem(f, Y*Y-d, Y)

    def derivative(f):
        return reduce_y(Y*sp.diff(f, t)+A*t*sp.diff(f, Y))

    a0, a1, a2, lam = sp.symbols("a0 a1 a2 lam")
    L1 = reduce_y((a0+a1*t+a2*Y)*H+lam*t*derivative(H))
    # Expand the product involving Y before extracting its coefficient.
    q0 = sp.expand(L1+g*t**2*sp.diff(H, t)).coeff(Y, 1)
    assert sp.expand(q0-(a0+a1*t)*Q-a2*P-lam*t*sp.diff(P,t)-g*t**2*sp.diff(Q,t)) == 0
    u0, u1, u2, u3, u4, l0, l1, l2, mu = sp.symbols("u0:5 l0:3 mu")
    L2 = reduce_y((u0+u1*t+u2*t*t+Y*(u3+u4*t))*H
                  + t*(l0+l1*t+l2*Y)*derivative(H)
                  + mu*t*t*derivative(derivative(H)))
    odd = sp.expand(R.coeff(x, 2).coeff(Y, 1).subs(Q0, q0).doit()
                    -sp.expand(L2).coeff(Y, 1))
    assert sp.expand(odd.coeff(sp.diff(Q, t, 2))+g**2*t**4/2+mu*t*t*d) == 0
    for f in (P, Q):
        for i in range(3):
            assert not sp.denom(sp.cancel(odd.coeff(sp.diff(f, t, i))/t**i)).has(t)

    p = b*t**3/(2*Y)
    r = (-c*c*t**4-p*p)/(2*Y)
    u = -p*r/Y
    v = -(r*r+2*p*u)/(2*Y)
    residue = sp.Poly((Y+p*x+r*x**2+u*x**3+v*x**4)**2
                      -Y**2-b*t**3*x+c*c*t**4*x*x, x)
    assert all(sp.cancel(residue.nth(i)) == 0 for i in range(5))
    assert [min(i[0] for i in sp.Poly(f, t).monoms())
            for f in (p, r, u, v)] == [3, 4, 7, 8]
    assert max(a+b for a in range(9) for b in range(9) if min(a, b) <= 5) == 13


if __name__ == "__main__":
    check()
    print("Verified the conic change of parameter, Wronskians, jets and order bounds.")
