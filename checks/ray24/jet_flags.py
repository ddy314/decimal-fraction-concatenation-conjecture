"""Exact checks for the simple-fibre jet comparison (not its spectral input)."""
from fractions import Fraction as F
from math import factorial

import sympy as sp


def log_bounds(x):
    """Bounds from the geometric series for 2 atanh, for x >= 1."""
    x = F(x)
    assert x >= 1
    y = (x - 1) / (x + 1)
    n = 72
    lo = 2 * sum(y ** (2*i + 1) / (2*i + 1) for i in range(n))
    return lo, lo + 2 * y ** (2*n + 1) / ((2*n + 1) * (1-y*y))


def formal():
    a, b, c, d, u, v, z = sp.symbols("a b c d u v z")
    k = a + b*z + c*z**2 + d*z**3
    y = sp.Matrix([[1, k, k*k, z, z*k, z*z]]).applyfunc(sp.expand)
    rows = sp.Matrix([
        [1, a, a*a, 0, 0, 0], [0, b, 2*a*b, 1, a, 0],
        [0, c, 2*a*c+b*b, 0, b, 1], [0, d, 2*a*d+2*b*c, 0, c, 0],
    ])
    for j in range(4):
        assert y.applyfunc(lambda x: x.coeff(z, j)) == rows[j, :]
    assert rows[:, [0, 3, 5, 4]].det() == c
    assert rows[1:4, 3:6].det() == -c

    D, Q = 1+v*z, k.subs(b, u+v*a)-u*z
    y = sp.Matrix([D*D, D*Q, Q*Q, z*z])
    t0, t2, t3 = sp.Matrix([1, a, a*a, 0]), sp.Matrix([0, c, 2*a*c, 1]), sp.Matrix([0, 1, 2*a, 0])
    diff = y-D*D*t0-z*z*t2-(d+v*c)*z**3*t3
    assert all(sp.expand(f).coeff(z, j) == 0 for f in diff for j in range(4))
    assert sp.expand((Q-a*D).subs(c, 0)) == d*z**3

    A, B, C, D1, G, H = sp.symbols("A B C D1 G H")
    beta = (A+B*a)*a-C-D1*a
    assert sp.expand(2*a*beta+G+H*a-(A+B*a)*a*a) == sp.expand(B*a**3+(A-2*D1)*a*a+(H-2*C)*a+G)
    assert sp.expand(2*a*(A*a-B)+C-A*a*a) == A*a*a-2*B*a+C

    # Denominators for the first three implicit derivatives.
    t = sp.Symbol("t")
    index = [(i, j) for i in range(4) for j in range(4-i) if i+j]
    coeff = {s: sp.Symbol("h%d%d" % s) for s in index}
    polynomial = sum(cc*t**i*z**j for (i, j), cc in coeff.items())
    branch = 0
    for j, bound in enumerate([1, 3, 13], 1):
        value = -sp.expand(polynomial.subs(t, branch)).coeff(z, j) / coeff[(1, 0)]
        numerator = sp.Poly(sp.cancel(value*coeff[(1, 0)]**(2*j-1)), *coeff.values())
        assert numerator.total_degree() == 2*j-1
        assert sum(map(abs, numerator.coeffs())) == bound
        branch += z**j*value


def numerical():
    ranks = [
        (1, [0, 0, 1, 1]), (2, [0, 1, 2, 2]), (2, [1, 1, 1, 1]),
        (3, [0, 1, 2, 3]), (3, [1, 1, 2, 2]),
        (4, [1, 2, 2, 2]), (5, [1, 2, 3, 3]),
    ]
    bounds = [4*t-sum(rr) for t, rr in ranks]
    assert bounds == [2, 3, 4, 6, 6, 9, 11]
    for orders, h, maxima in [
        ([0, 1, 2, 3, 4, 4], 2, [2, 4, 6, 9, 11]),
        ([0, 1, 3], 1, [1, 1]),
        ([0, 2, 3, 4], 2, [2, 4, 6]),
        ([0, 3], 1, [0]),
    ]:
        C, B = max(orders), F(sum(orders), len(orders))
        assert all(t*B-m >= F(1, 4) for t, m in enumerate(maxima, 1))
        lo, hi = h/B, (C-h)/(C-B)
        R = 1/lo-1/hi
        assert hi <= 2*lo and F(1, 4) <= R <= F(3, 4)
        assert B*log_bounds(1/lo)[0] - (C-B)*log_bounds(hi)[1] > F(1, 32)
        assert 1+log_bounds(1/(lo*R))[1] < 3

    log2, log3, log6, log10, log12, log50 = [log_bounds(x)[1] for x in (2, 3, 6, 10, 12, 50)]
    assert 28+F(14, 4)+(2*log3+3*log6+2*log12+log50)/4 < 36
    assert F(1, 32)-F(36, 2500) > F(16, 1000)
    assert F(3, 4)*(F(34, 16)+4 + 2501*(F(3, 2)+(3+log10)/16)) < 6000
    assert F(16, 1000)*400000 > 6000
    assert 8 + 8*log10 < 27
    assert 100*9**2 + 4*2655219 < sum(F(17**n, factorial(n)) for n in range(31))
    assert log2 < 1


if __name__ == "__main__":
    formal()
    numerical()
    print("Jet expansions, four stability margins and spectral constants checked.")
