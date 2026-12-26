"""Exact ternary enumeration for the compact region of the r=24 ray."""

from collections import Counter
from itertools import product
from math import gcd, isqrt

from cypari2 import Pari

from fourth_root import branches, exact, in_window, parameters
from window_gap import require

A = 2639
D = 3264
METRIC = (31*A, A, 1)
CAP = 2*74**2-D
pari = Pari()


def det(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def combine(values, rows):
    return tuple(sum(x*y for x, y in zip(values, col)) for col in zip(*rows))


def gram(rows):
    return [[sum(m*a*b for m, a, b in zip(METRIC, u, v)) for v in rows]
            for u in rows]


def reduced(z, R):
    _, _, C, H, G, _ = parameters(z)
    rows = [(1, R, -A*z//2), (0, -3*G*pow(R, -1, H) % H, 25*C), (0, H, 0)]
    g = pari.matrix(3, 3, sum(gram(rows), []))
    matrix = g.qflllgram(1).mattranspose().python()
    require(abs(det(matrix)) == 1, "basis change")
    result = [combine(row, rows) for row in matrix]
    require(abs(det(result))*18 == 25*C**3, "covolume")
    return result


def interval(scale, shift, limit):
    """All integers t for which (scale*t+shift)^2 <= limit."""
    r = isqrt(limit)
    return range(-((r+shift)//scale), (r-shift)//scale+1)


def sphere(rows, bound):
    """LDL decomposition with integer numerators, including both signs."""
    g = gram(rows)
    a, b, c = g[0]
    e = a*g[1][1]-b*b
    f = a*g[1][2]-b*c
    d = det(g)
    for k in interval(1, 0, (bound*e)//d):
        rest = a*(bound*e-d*k*k)
        for j in interval(e, f*k, rest):
            lim = (rest-(e*j+f*k)**2)//e
            for i in interval(a, b*j+c*k, lim):
                yield combine((i, j, k), rows)


def rectangular(rows, bound):
    """Independent check using the diagonal of the inverse Gram matrix."""
    g = gram(rows)
    ranges = []
    for i, j in ((1, 2), (2, 0), (0, 1)):
        r = isqrt(bound*(g[i][i]*g[j][j]-g[i][j]**2)//det(g))
        ranges.append(range(-r, r+1))
    for point in product(*ranges):
        w = combine(point, rows)
        if sum(m*x*x for m, x in zip(METRIC, w)) <= bound:
            yield w


def inspect(z, R, compare=False):
    d, _, C, H, G, _ = parameters(z)
    rows = reduced(z, R)
    bound = CAP*C*C
    points = list(sphere(rows, bound))
    if compare:
        other = set(rectangular(rows, bound))
        require(len(other) == len(points) and other == set(points), "LDL enumeration")
    cnt = Counter()
    hits = []
    for k, X, T in points:
        j = exact(T+A*z*k//2, 25*C)
        require((R*X-d*k+3*G*j) % H == 0, "root congruence")
        q = 31*A*k*k+A*X*X-T*T
        require(q+2*T*T <= bound, "sphere")
        n = exact(X*X-d*k*k+6*G*k*j, 2*H)
        require(exact(9*q, C*C) == A*n-5625*j*j, "norm")
        if not any((k, X, T)):
            continue
        require(q != 0, "isotropy")
        cnt["nonzero"] += 1
        if q != -D*C*C or T >= 0:
            continue
        require(-74*C <= T and (j*j-1) % A == 0, "norm shell")
        cnt["shell"] += 1
        if (j+1) % (2*A) or k % 3 == 0:
            continue
        hits.append((k, X, j))
        cnt["cap"] += 1
        if j == -1:
            require(X*X-d*k*k-6*G*k+C*C == 0, "recovered conic")
            require(not in_window(z, k, X), "new integer solution in test range")
    require(len(hits) <= 1, "two points on the same branch")
    return cnt, hits


def spacing():
    require(9*4*(74**2-D) < 31*A and 13*29*7 == A, "diameter")
    require(all((x*x+31) % 13 for x in range(13)), "anisotropy")
    require(25*2*744*100+5*A*549 < 74*2*744*100, "real bound")
    possible = set(range(1, 32))
    for m, residues in ((16, {0, 4, 12}), (25, {0, 2, 7, 12, 14, 17, 22})):
        actual = {9*(r+pow(r, -1, m)-2) % m for r in range(m) if gcd(r, m) == 1}
        if m == 16:
            actual = {(x-5625*pow(A, -1, m)*j*j) % m for x in actual
                      for j in range(0, 16, 2)}
        require(actual == residues, "ratio classes")
        possible = {t for t in possible if t % m in actual}
    require(possible == {12}, "spacing intersection")
    # Work directly modulo 9 for every d = 1 mod 3 and 3 | 6G, with 3 not dividing k.
    for d, J in product((1, 4, 7), (0, 3, 6)):
        def form(x, k, j):
            return (x*x-d*k*k+J*k*j) % 9

        triples = [(x, k, j) for x, k, j in product(range(9), repeat=3)
                   if k % 3 and not form(x, k, j)]
        diff = {form(x-y, k-l, j-i)
                for (x, k, j), (y, l, i) in product(triples, repeat=2)}
        require(not diff.intersection((3, 6)), "cubic-place separation")


def relaxed_example():
    # The negative choices of both local lifts in fourth_root.branches.
    z = 10**2047
    R = tuple(branches(2047))[3]
    d, _, C, H, G, _ = parameters(z)
    _, hits = inspect(z, R, compare=True)
    (k, X, j), = hits
    require(105*C < 1000*k < 106*C and -118*C < 1000*X < -117*C,
            "relaxed coordinates")
    require(556*z < 100*j < 557*z and j % (4*A) == 4*A-1, "relaxed offset")
    require(31*k > 174*z and k % 4 == 1 and (R*X-d*k+3*G*j) % H == 0,
            "relaxed point versus the original window")


if __name__ == "__main__":
    spacing()
    stats = Counter()
    for e in range(3, 101):
        for R in branches(e):
            data, candidates = inspect(10**e, R, compare=e <= 15)
            stats.update(data)
    print("392 branches, 52 comparisons with rectangular enumeration", dict(stats))
    relaxed_example()
    print("E=2047 passes the relaxed test and misses the original window")
