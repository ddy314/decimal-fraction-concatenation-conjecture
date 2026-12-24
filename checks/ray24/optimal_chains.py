"""Exact flag ranks and equality cases for the conic-linear chain bound."""
from collections import defaultdict
from functools import reduce
from math import gcd
from random import Random


def flag(rows, increasing):
    """Reduce sparse columns in flag order, returning the sorted pivot rows."""
    pivots = {}
    for row in rows:
        while row:
            key = min(row) if increasing else max(row)
            if key not in pivots:
                pivots[key] = row
                break
            other = pivots[key]
            x, y = row[key], other[key]
            diff = {k: y*row.get(k, 0)-x*other.get(k, 0)
                    for k in row.keys() | other.keys()}
            c = reduce(gcd, diff.values())
            row = {k: v//c for k, v in diff.items() if v}
    return pivots


def orders(f):
    # K = Q(s), s^2 = -31.  Restrict scalars to Q on each row and
    # its multiple by s. Multiply all three order coordinates by 248.
    row = defaultdict(int)
    for (i, h), a in f.items():
        if h == 2:
            row[i, 1, 1] += 248*a
            row[i+2, 1, 1] -= 2639*a
            row[i+3, 0, 1] -= 14880*a
            row[i+4, 2, 0] += 248*a
        else:
            row[i, h, 0] += 248*a
    row = {k: v for k, v in row.items() if v}
    return row, {(i, h, 1-b): (-31 if b else 1)*a
                 for (i, h, b), a in row.items()}


def sums(U):
    aw = flag(({(i+h, h): a for (i, h), a in f.items() if a}
               for f in U), False)
    vo = flag((v for f in U for v in orders(f)), True)
    assert len(vo) == 2*len(aw)
    V2 = sum(i for i, h, b in vo)
    assert V2 % 2 == 0
    return len(aw), V2//2, sum(i for i, h in aw)


def chain(j, n):
    return ([{(j+2*i, h): 1} for i in range(n) for h in (1, 2)]
            + [{(j+2*i+3, 0): 1} for i in range(n-1)]
            + [{(j+2*n, 1): 2639, (j+2*n+1, 0): 14880}])


def verify(U):
    r, V, W = sums(U)
    if V > W:
        assert r >= 3*(V-W+1)
        if r == 3*(V-W+1):
            j = min(i for f in U for (i, h), a in f.items() if a)
            assert sums(U+chain(j, r//3))[0] == r


def check():
    rng = Random(7424)
    for n in range(1, 17):
        for j in (0, 1, 27):
            U = chain(j, n)
            r, V, W = sums(U)
            assert (r, V-W) == (3*n, n-1)
            verify(U)
        for i in range(3*n):
            verify(U[:i]+U[i+1:])
        # Include a nonsplit graph and an altered terminal correction.
        U[-1][2*n+28, 0] += 1
        assert sums(U)[1]-sums(U)[2] == n-2
        U[0][27, 2] = 1
        verify(U[::2])
    for _ in range(500):
        U = [{(rng.randrange(10), rng.randrange(3)): rng.choice([-1, 1, 3])
              for _ in range(rng.randrange(1, 5))} for _ in range(rng.randrange(1, 18))]
        verify(U)
    # Enumerate the integer possibilities at the two low defect cutoffs.
    for P in range(3):
        for m in range(7):
            for e in range(m+1):
                for extra in range(2*(m-e)+1):
                    for delta in range(4):
                        for eta in range(3):
                            lower = 3*P+6*e+m+3*extra+2*delta+3*eta
                            if lower <= 6:
                                assert e == 0
                            if lower <= 3:
                                if P:
                                    assert P == 1 and lower == 3
                                else:
                                    assert extra == 0 and delta <= 1
                                    assert eta == 0 or (m == delta == 0 and eta == 1)


if __name__ == "__main__":
    check()
    print("Verified both flags, sharp chains, perturbations and low defect cases.")
