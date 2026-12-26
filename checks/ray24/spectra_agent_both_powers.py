"""Exact checks for the tensor jet grading and moment in the all-bidegree proof."""
from collections import Counter
from itertools import product
from math import comb, prod

from sympy import Matrix, Poly, symbols


def weights(degrees):
    r = prod(d+1 for d in degrees)
    D = sum(degrees)
    counts = Counter(map(sum, product(*(range(d+1) for d in degrees))))
    assert sum(counts.values()) == r
    assert sum((D-2*d)*m for d, m in counts.items()) == 0
    jet = sum(sum(m*(D-2*d) for d, m in counts.items() if d <= k) for k in range(D))
    assert jet == sum((D-d)*(D-2*d)*m for d, m in counts.items())
    assert jet*6 == r*sum(a*(a+2) for a in degrees)
    assert sum(sum(m for d, m in counts.items() if d <= k) for k in range(D))*2 == r*D
    return jet


def matrices(a):
    # The coefficient c in the companion's first coordinate is arbitrary.
    # Higher-order terms must disappear from the graded matrix.
    t, y, c, d = symbols('t y c d')
    x = 1+2*t+(d*t+5*t**2)*y
    xp = c+3*t+(1+7*t)*y
    source = []
    graded = []
    for i in range(a+1):
        row = Poly(x**(a-i)*xp**i, y, t)
        leading = []
        for j in range(a+1):
            gap = max(j-i, 0)
            assert all(row.nth(j, k) == 0 for k in range(gap))
            symbol = row.nth(j, gap) if j >= i else 0
            assert symbol == (comb(a-i, j-i)*d**(j-i) if j >= i else 0)
            leading.append(symbol)
        source.append(row)
        graded.append(leading)
    assert Matrix(graded).det() == 1
    return source, graded


def two_factors(a, b, data):
    rows_a, ga = data[a]
    rows_b, gb = data[b]
    indices = sorted(product(range(a+1), range(b+1)), key=sum)
    # Contribution from the input of degree h+l to the row of degree i+j.
    for i, j in indices:
        for h, l in indices:
            gap = h+l-i-j
            if gap < 0:
                continue
            coeff = sum(rows_a[i].nth(h, k)*rows_b[j].nth(l, gap-k)
                        for k in range(gap+1))
            assert coeff == ga[i][h]*gb[j][l]
            if gap == 0:
                assert coeff == int(i == h and j == l)


if __name__ == "__main__":
    assert weights((1, 1)) == 4
    for a, b in product(range(1, 21), repeat=2):
        weights((a, b))
    for ds in [(1,)*9, (1, 2, 3), (3, 1, 4, 1, 5), (2, 2, 2, 2)]:
        weights(ds)
    data = {a: matrices(a) for a in range(1, 6)}
    for a, b in product(data, repeat=2):
        two_factors(a, b, data)
    print("Tensor leading matrices, diagonal determinants and jet weight sums OK")
