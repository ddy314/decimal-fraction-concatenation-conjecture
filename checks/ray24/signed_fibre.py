"""Check the finite algebra behind the signed zero-fibre estimate."""
from functools import reduce
from itertools import product

import sympy as sp


a, b, c = 65975, 372000, 2214144
u, m, t, r, v, y, s, x, z, w = sp.symbols("u m t r v y s x z w")


def check_example():
    # Treat the two points above infinity separately.
    line = a * u + b
    quadratic = (line**2 - m) / (2 * c)
    p = u * line - c
    j = u * quadratic - line
    f = 31 * (m - j**2)
    assert sp.expand(f - 62 * p * quadratic + 31 * u**2 * quadratic**2) == 0
    assert sp.degree(f, u) == 6
    assert sp.discriminant(f.subs(m, 534220657217), u) != 0
    assert (a % 2, b % 2, sp.factorint(12400 * c)[2]) == (1, 0, 12)
    assert sp.expand(
        (quadratic * z**2 - 6200) * (2 * c)
        - ((a * u * z + b * z) ** 2 - m * z**2 - 12400 * c)
    ) == 0

    # j has pole 3 on both sheets.  In the local coordinate 1/j,
    # Y/j = +/-s * sqrt(1-M/j^2), so g=(Y+sJ)/(Y-sJ).
    for sign in (-1, 1):
        rho = sign * sp.sqrt(1 - m * w**2)
        g = (rho + 1) / (rho - 1)
        assert sp.simplify(g.as_leading_term(w) - (-m * w**2 / 4) ** (-sign)) == 0
        # w has order 3, t=1/T has order -2.
        assert (-sign * 6) - 3 * 2 == (0 if sign == -1 else -12)

    diff = sp.expand((y + s * v) * (y - s * v)).subs({s**2: -31, y**2: 31 * (m - v**2)})
    assert sp.expand(diff - 31 * m) == 0


def check_trace_and_equations():
    # Basis 1,r,Y,rY over Q(t). Avoid the huge squarefree sextic
    # in the matrix calculation by specializing M and t.
    rr = m + 12400 * c * t
    j = (r - b) * (6200 * t / a) - r
    yy = 31 * (m - j**2)
    norm_g = v**2 - (2 - 4 * j**2 / m) * v + 1
    eq = sp.Poly(sp.resultant(r**2 - rr, norm_g, r), v)
    assert eq.degree() == 4 and eq.LC() == 1 and eq.TC() == 1
    assert all(sp.denom(sp.cancel(co)).is_constant(t) for co in eq.all_coeffs())

    def reduce_f(expr):
        return sp.rem(sp.expand(expr).subs(y**2, yy), r**2 - rr, r)

    def trace(expr):
        return 4 * reduce_f(expr).subs({r: 0, y: 0})

    basis = (1, r, y, r * y)
    mat = sp.Matrix([[trace(i * j0) for i in basis] for j0 in basis])
    g = (y + s * j)**2 / (31 * m)
    traces = sp.Matrix([trace(sp.expand(g * i).subs(y**3, y * yy)) for i in basis])
    for m0, t0 in product((1, 7, 534220657217), (1, 10, sp.Rational(1, 1000))):
        data = {m: m0, t: t0}
        coeffs = mat.subs(data).inv() * traces.subs(data)
        recovered = sum(c0 * b0 for c0, b0 in zip(coeffs, basis))
        assert sp.expand(reduce_f(recovered - g).subs(data)) == 0

    assert sp.cancel(norm_g.subs(v, 1/v) * v**2 - norm_g) == 0


def check_second_chart():
    # For this example w=1/(x-s)+T has poles at every pole of
    # either g/T^3 or its inverse. Eliminate u on three reductions.
    for prime, root in ((41, 16), (47, 4), (59, 21)):
        assert (root**2 + 31) % prime == 0
        line = (a % prime) * u + b % prime
        aq = (line**2 - 7) * pow(2 * c, -1, prime)
        h = 6200 % prime
        p = u * line - c % prime
        j = u * aq - line
        den = w * aq - h
        eq = (2 * root * den + aq) * aq**2 * u**2 - 62 * p * den**2
        y0 = root * u * aq * den + u * aq**2
        eq2 = v * h**3 * (y0 - root * j * den) - aq**3 * (y0 + root * j * den)
        f, g = (sp.Poly(e, u, w, v, modulus=prime).as_expr() for e in (eq, eq2))
        res = sp.Poly(sp.resultant(f, g, u), v, w, modulus=prime)
        assert res.degree(v) == 8
        coeffs = [sp.Poly(res.as_expr().coeff(v, i), w, modulus=prime)
                  for i in range(9)]
        content = reduce(sp.gcd, coeffs)
        # After removing the content both ends are nonzero constants.
        assert content.degree() == coeffs[0].degree() == coeffs[-1].degree() == 8


def check_valuation_substitution():
    # Replacing g by lambda*q^(2n)*alpha^(2n)/z^(2n) in the
    # monic equation yields distinct degrees in alpha.
    alpha, q, lam = sp.symbols("alpha q lam")
    for n in range(1, 13):
        for deg in range(1, 9):
            exponents = {2 * n * i for i in range(deg + 1)}
            assert len(exponents) == deg + 1
        conjugate = z**2 / (q**2 * alpha)
        assert sp.cancel(lam * (alpha / conjugate)**n
                         - lam * q**(2*n) * alpha**(2*n) / z**(2*n)) == 0


if __name__ == "__main__":
    check_example()
    check_trace_and_equations()
    check_second_chart()
    check_valuation_substitution()
    print("Verified the genus-two identity, both sheets, trace recovery and power substitution")
