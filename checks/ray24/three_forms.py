"""Checks for the Wronskian and the incompatible coefficients at rank three."""
import sympy as sp


def check():
    z, k, X, t, u, v, s, r = sp.symbols("z k X t u v s r")
    a, b, c = sp.Rational(2639, 4), 3720, sp.Rational(744, 5)
    d, S = a*z*z-31, 816*z*z-31
    F = d*k*k+b*z**3*k-c*c*z**4
    derivative = lambda f: 2*X*sp.diff(f, k)+sp.diff(F, k)*sp.diff(f, X)
    basis = sp.Matrix([1, k, X])
    first = basis.applyfunc(derivative)
    wr = basis.row_join(first).row_join(first.applyfunc(derivative)).det()
    assert sp.expand(wr.subs(X**2, F)+8*c*c*z**4*S) == 0
    shift = b*z**3/(2*d)
    for sign in (-1, 1):
        h = X+sign*r*(k+shift)
        assert sp.cancel(sp.expand(derivative(h)-2*sign*r*h).subs(r**2, d)) == 0
    assert sp.cancel(F-d*(k+shift)**2+c*c*z**4*S/d) == 0
    zero = sp.sqrt(sp.Rational(31, 816))
    for z0 in (-zero, zero):
        k0 = -shift.subs(z, z0)
        assert sp.expand(F.subs({k: t+k0, z: z0})-d.subs(z, z0)*t**2) == 0
    root = s*k+a/(2*s)*z**2*k+b/(2*s)*z**3
    err = sp.cancel(sp.expand(F-root**2).subs(s**2, -31))
    assert sp.Poly(err, z).nth(4).subs(k, 0) == -c*c
    assert sp.Poly(err, z).terms()[-1][0] == (4,)
    for m in range(1, 12):
        det = sp.Matrix([[1, 0, 0], [u**m, m*u**m, m*m*u**m],
                         [v**m, -m*v**m, m*m*v**m]]).det()
        assert det == 2*m**3*(u*v)**m
    for j in range(8):
        row = sp.Poly(2*z**j*sp.diff(root, k), z)
        assert row.monoms() == [(j+2,), (j,)]
    # The lower rank formula is the vector of minors = det(coefficient pair).
    P, Q = sp.symbols("P Q")
    h = sp.Matrix([P*k, Q*X, k+X])
    minors = h.cross(h.applyfunc(derivative))
    assert all(
        sp.expand(x) == 0 for x in
        minors-(k*sp.diff(F, k)-2*X**2)*sp.Matrix([-Q, -P, P*Q]))


if __name__ == "__main__":
    check()
    print("Checked the rank-three Wronskian, special fibres and two distinct powers.")
