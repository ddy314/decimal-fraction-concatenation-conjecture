"""Exact checks for the fixed flags obtained from moving Taylor coefficients.

These computations exercise the linear quotients, local ranks and slope
formulas. They do not check Chen's conditional spectral inequality.
"""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb

from sympy import Matrix, Poly, Symbol, expand, symbols


def sparse_rank(rows):
    basis = {}
    for row in rows:
        w = {i: Q(x) for i, x in row.items() if x}
        while w:
            pivot = min(w)
            x = w[pivot]
            if pivot not in basis:
                basis[pivot] = {i: a/x for i, a in w.items()}
                break
            for i, a in basis[pivot].items():
                y = w.get(i, 0) - x*a
                if y:
                    w[i] = y
                else:
                    w.pop(i, None)
        yield len(basis)


def quotient(restarts, jmax):
    # Use only the listed relations u^(j+2)-2*u^j. There is no
    # assumption that they generate an ideal in the truncated space.
    image = []
    for j in range(jmax+1):
        if 2 <= j < restarts+2:
            idx, c = image[j-2]
            image.append((idx, 2*c))
        else:
            image.append((j, 1))
    return image


def check_quotient():
    Y, u, t = symbols("Y u t")
    r, N = 6, 2
    family = [(i, j) for i in range(3) for j in range(N-i+1)]
    assert len(family) == r
    J = 1
    while Q(2*r+1, 2*r)**J <= comb(1+2*J, 1):
        J += 1
    for restarts in (0, 1, 2, 8, 26, 2*J-1):
        image = quotient(restarts, 2*J)
        if restarts == 1:
            assert image[2] == (0, 2) and image[3] == (3, 1)
        h = lambda k: len({j for j, _ in image[:k+1]})
        deg = next(i for i in range(0, 2*J, 2)
                   if 2*r*h(i+2) <= (2*r+1)*h(i))
        mon = sorted({j for j, _ in image[:deg+1]})
        assert len(mon) == h(deg)
        # A possible annihilator before and after adjoining u^2-2.
        if restarts in (0, 1):
            j = restarts
            assert j in mon and j+2 in mon
            assert (Poly(u**(j+2)-2*u**j, u) % Poly(u**2-2, u)).is_zero
            assert image[j+2][0] != image[j][0]
            nxt = quotient(restarts+1, 2*J)
            assert nxt[j+2] == (nxt[j][0], 2*nxt[j][1])
        for sign in (-1, 1):
            f = u+sign*(u+1)*t+(2*u-3)*t**2+(u-4)*t**3+sign*u*t**5
            # Each affine coefficient can also be represented by a
            # separate formal variable and the corresponding linear relation.
            rules = {ij: Poly((f**ij[0])*t**ij[1], t, u).terms() for ij in family}
            rows = defaultdict(lambda: defaultdict(int))
            for k, m in enumerate(mon):
                for index, ij in enumerate(family):
                    col = k*r+index
                    for (j, a), c in rules[ij]:
                        idx, multiplier = image[m+a]
                        rows[j, idx][col] += int(c)*multiplier
            columns = len(mon)*r
            assert max(idx for j, idx in rows) <= deg+2
            # Reconstruct all columns modulo u^2-2 after reduction.
            recovered = defaultdict(lambda: defaultdict(int))
            for (j, a), row in rows.items():
                for col, c in row.items():
                    recovered[col][j, a % 2] += c*2**(a//2)
            for k, m in enumerate(mon):
                for index, ij in enumerate(family):
                    expected = defaultdict(int)
                    for (j, a), c in rules[ij]:
                        expected[j, (m+a) % 2] += int(c)*2**((m+a)//2)
                    actual = recovered[k*r+index]
                    assert all(expected[i] == actual[i] for i in set(expected) | set(actual))
            active = sorted((j, idx) for j, idx in rows if j < r-1)
            ranks = list(sparse_rank(rows[k] for k in active))
            total = 0
            for j in range(1, r):
                count = sum(1 for k in active if k[0] < j)
                rank = ranks[count-1] if count else 0
                assert rank <= j*h(deg+2)
                total += columns-rank
            assert Q(total, columns) >= N+Q(1, 4)+Q(1, 4*r)
    # Surviving algebraic coefficients are normalized before tracing.
    a = u+1
    relation = a*(Y**2+t+1)+(u-1)*t**2
    scaled = expand(relation*(u-1))  # 1/a = u-1 at sqrt(2)
    tr = expand((scaled+scaled.subs(u, -u))/2).subs(u**2, 2)
    assert expand(tr - (Y**2+t+1+3*t**2)) == 0


def slope():
    w = Symbol("w")
    N, r = 3*w-1, 6*w
    assert expand(sum(N-i*w+1 for i in range(3))-r) == 0
    assert expand(4*r*((r-1)/2-N-Q(1, 4))-(r-1)) == 1
    # Restrict the prefixes to a subspace, using nontrivial repetitions.
    A = Matrix([[1, 2, 0, 3], [0, 1, 1, 4], [1, 0, 2, 4], [0, 0, 1, 2]])
    assert A.det() != 0
    orders = [0, 1, 1, 5]
    for U in [Matrix([[1], [0], [1], [-1]]), Matrix([[1, 2], [0, 1], [0, 0], [1, 0]]),
              A.inv()[:, 1:]]:
        h = U.cols
        m = sum(h-A[:sum(o < j for o in orders), :].multiply(U).rank()
                for j in range(1, 6))
        mass = 0
        dim = 0
        mean = Q(sum(orders), 4)
        for i, o in enumerate(orders):
            new_dim = i+1-(A[:i+1, :]*U).rank()
            mass += (mean-o)*(new_dim-dim)
            dim = new_dim
        assert mass == m-h*mean
    for a in range(1, 200):
        r = 6*a
        tau = Q(1, 16*r)
        assert tau*(r-1) < Q(1, 16)
        assert 1+tau < 2*(1-tau)


def marked_relation():
    x, k, z, X = symbols("x k z X")
    p = 65975+372000*x-2214144*x*x
    F = (Q(2639, 4)*z*z-31)*k*k+3720*z**3*k-Q(744, 5)**2*z**4
    assert expand((100*(F+31*k*k)-k*k*z*z*p.subs(x, z/k))) == 0
    # An actual form in bidegree (4,8) with a nonzero X*C_1 term.
    y = Symbol("y")
    j = y*y*p.subs(x, y)
    P = j**2 + (x*x+31)*j*(1+y+x*(1+2*y))+(x*x+31)**2*(1+y**4)
    assert Poly(P, x, y).degree_list() == (4, 8)
    specialized = expand(P.subs({x: X/k, y: z/k})*k**8)
    remainder = Poly(specialized, X).rem(Poly(X**2-F, X)).as_expr()
    assert Poly(remainder, X).degree() == 1 and remainder != 0


if __name__ == "__main__":
    check_quotient()
    slope()
    marked_relation()
    print("Moving coefficients, restarts, specialized rows, slope and shape identities verified")
