"""Exact checks for the pivot comparison in a2-ray24-spectra-pivots.md."""
from fractions import Fraction as Q
from sympy import Matrix, diag

from exterior_gap import ARCH, FINITE, frame

BETA = sorted(FINITE)
B = Q(sum(BETA), 6)


def check_flags():
    upper = Matrix([
        [1, -1, 0, 0, 0, 0],
        [0, 1, 1, 0, -1, 0],
        [0, 0, 1, -1, -1, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 1],
        [0, 0, 0, 0, 0, 1],
    ])
    for sign in (1, -1):
        change = diag(1, sign, 1, 1, sign, 1)
        t = change * upper * change
        u = frame(sign).inv().T
        assert t.det() == 1 and t.is_upper
        for cutoff in set(BETA):
            f = u[[i for i, w in enumerate(FINITE) if w <= cutoff], :]
            assert f.col_join(t[:f.rows, :]).rank() == f.rows
    assert B == Q(19, 6) and sum(ARCH) == 18
    assert BETA[1] < B and BETA[0] == 0
    assert 2639 * 14880 > 6 * 248**2
    assert 2639 > 248
    # The term independent of q in the large-order estimate.
    assert 248**2 < 2**16 and Q(16, 4600000) < Q(1, 1000)


def log_bounds(x):
    """Rational bounds on log x for rational x >= 1."""
    assert x >= 1

    def small(y):
        t = (y - 1) / (y + 1)
        assert 0 <= t <= Q(1, 3)
        a = 2 * sum(t ** (2 * i + 1) / (2 * i + 1) for i in range(8))
        return a, a + 2 * t**17 / (17 * (1 - t * t))

    k = 0
    while x >= 2:
        x /= 2
        k += 1
    return tuple(k * a + b for a, b in zip(small(Q(2)), small(x)))


def energy():
    # H_n - log n - gamma > 1/(2(n+1)), by the tangent
    # at the right endpoint of each unit interval and summation.
    n = 64
    gamma_upper = (sum(Q(1, j) for j in range(1, n+1))
                   - log_bounds(Q(n))[0] - Q(1, 2*(n+1)))
    # Machin's formula and the alternating arctangent series.
    pi_upper = 16 * (Q(1, 5) - Q(1, 3*5**3) + Q(1, 5*5**5))
    pi_upper -= 4 * (Q(1, 239) - Q(1, 3*239**3))
    assert gamma_upper + log_bounds(2*pi_upper)[1] < Q(2416, 1000)
    assert log_bounds(Q(31))[0] / 4 > Q(858, 1000)

    k = Q(5, 24)
    a = Q(5, 4)
    n = 256
    moments = [Q(0)] * 3
    for i in range(n):
        lo = Q(n+i, 2*n)
        hi = lo + Q(1, 2*n)
        x = min(hi, max(lo, Q(2, 3)))
        r = x*x / ((x - Q(1, 2)) * (1 - x))
        assert r >= 8
        c = Q(5, 6) * (Q(858, 1000) - Q(2416, 2000)
                       + log_bounds(r)[0] / 4)
        assert c > 0
        f = (B + a) / lo - Q(2999, 1000)
        for j in range(3):
            # Round up before adding to keep denominators small.
            moments[j] += -((-f**j * 10**6) // (c + k)) / Q(n * 10**6)
    bounds = (Q(224, 100), Q(725, 100), Q(263, 10))
    assert all(x < y for x, y in zip(moments, bounds))
    m0, m1, m2 = bounds
    assert k*m0 < 1
    cost = (m2 + k*m1*m1 / (1 - k*m0)) / 8
    assert cost < Q(59, 10) < a * Q(24, 5)
    print("upper bounds on moments:", *moments)
    print("quadratic cost below", cost, "< 5.9")


if __name__ == "__main__":
    check_flags()
    energy()
