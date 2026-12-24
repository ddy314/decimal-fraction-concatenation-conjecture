"""Exact flag ranks, compound-box constants and gap bounds for the r=24 ray.

Run from the repository root with python3 checks/ray24/exterior_gap.py.
The rank calculation involves arbitrary exterior vectors, not just pure wedges.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial

from sympy import Matrix, eye

ARCH = (1, 2, 3, 3, 4, 5)
FINITE = (0, 4, 2, 3, 6, 4)


def frame(sign):
    matrix = eye(6)
    matrix[1, :] = Matrix([[1, sign, -1, -1, 0, 0]])
    matrix[4, :] = Matrix([[0, 0, 1, 0, sign, -1]])
    assert abs(matrix.det()) == 1
    return matrix


def weights(indices, values):
    return [sum(values[i] for i in ix) for ix in indices]


def exterior(matrix, indices):
    return Matrix([[matrix.extract(i, j).det() for j in indices] for i in indices])


def flag_minimum(rank):
    indices = list(combinations(range(6), rank))
    n = len(indices)
    a, b = weights(indices, ARCH), weights(indices, FINITE)
    plus, minus = (exterior(frame(sign), indices) for sign in (1, -1))
    # Entries of every compound are actually zero or units.
    assert max(map(abs, plus)) == max(map(abs, minus)) == 1
    best = None
    for m in sorted(set(a)):
        cols = [j for j in range(n) if a[j] >= m]
        # For a vector supported on cols, constrain the two transformed supports
        # from above. Full column rank excludes the proposed three cutoffs.
        def above(matrix, cutoff):
            return matrix.extract([i for i in range(n) if b[i] > cutoff], cols)

        for u in sorted(set(b)):
            for v in sorted(set(b)):
                cost = u + v - 2*m
                if best is not None and cost >= best:
                    continue
                equations = above(plus, u).col_join(above(minus, v))
                if equations.rank() < len(cols):
                    best = cost
    return best, max(b) - min(a)


def threshold_exponent(n, x):
    # Exponent of 2 in Sernau, AuxiliaryParameters.heightThreshold, q=f=3.
    return 2**48 * 20*n*n * x**4 * max(4*n, x).bit_length()**3


def main():
    total, upper, error, upper_error = Q(0), Q(0), 7, 5
    assert sum(FINITE) - sum(ARCH) == 1
    assert 400 * 10**9 < Q(27, 10)**27
    for r in range(1, 7):
        cost, shift = flag_minimum(r)
        assert cost == 2
        n = comb(6, r)
        if r == 6:
            assert shift == 1
            break
        assert shift == (5, 7, 8, 8, 6)[r-1]
        scale = Q(n*shift, 2)
        # -5L <= lambda_i <= 5L, 0 <= arch sides <= 4r L.
        assert scale >= min(5*r, 5*(6-r)+1) + shift
        assert scale >= min(5*r, 5*(6-r)+2) - shift + 1
        assert factorial(r)**n * 10**50 < 27**50
        assert 8*scale >= 10*r + 1
        assert factorial(r)*(n*factorial(r))**2 < 2**30
        charge = (2*n + Q(1, 8))*scale
        total += (6-r)*charge
        upper += r*charge
        assert Q(r*(6-r), 6) * charge > 2*scale
        assert Q(r*(6-r), 6) * 48 > 35
        error += (6-r)*(5*comb(5, r-1)+100)
        upper_error += r*(5*comb(5, r-1)+100)
        print(f"r={r} N={n:2} min={cost} shift={shift} J/L={scale} gap charge={charge}")
    assert total == Q(165591, 8) and total < 20700
    assert upper == Q(85185, 4) and upper < 21300
    assert error == 1907 and upper_error == 2035
    # E >= 225001 implies L > 500000. Check the strict inequalities using
    # rational bounds also valid at the bottom of the unverified range.
    for x, fraction, bits in ((21000, Q(1), 131), (42000, Q(1, 2), 135)):
        assert threshold_exponent(20, x) < 2**bits
        assert (fraction - Q(20700, x + 1))*500000 > error + 6*27
        print(f"X={x} threshold exponent has {threshold_exponent(20, x).bit_length()} bits")
    print(f"All exterior ranks passed. Weighted cost {total}, additive bound {error}.")


if __name__ == "__main__":
    main()
