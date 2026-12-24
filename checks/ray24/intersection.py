"""Exact checks of the joint residue bound, with no floating point lattices."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd

from sympy import Matrix, expand, symbols

from dual_returns import centred, decimal_roots
from window_gap import require


def algebra():
    a, b, c, d, Z, D, x, y, z, p, q, r, s = symbols("a b c d Z D x y z p q r s")
    A, B = Matrix([a, b]), Matrix([c, d])
    U = A*A.T
    W = 4*(B*B.T+31*U)/Z
    J = Matrix([[0, -1], [1, 0]])
    det = a*d-b*c
    assert expand((J*A).dot(W*J*A)*Z - 4*det**2) == 0
    assert expand(W.det()*Z**2 - 496*det**2) == 0
    assert (Z*W*J*A-4*det*B).applyfunc(expand) == Matrix.zeros(2, 1)
    S, M = Matrix([[x,y],[y,z]]), Matrix([[p,q],[r,s]])
    F = A.dot(S*A)
    L = (4*F*S.adjugate() + (M*A)*A.T + A*(M*A).T)/D
    assert expand(D*(J*A).dot(L*J*A) - 4*F**2) == 0
    assert 7*128 == 896 and 2*896 == 1792 and 6*896 == 5376
    assert 6**2 >= 2*16 and 16*5376 == 86016
    assert [Fraction(a, 4)-d*Fraction(3, 16) for d, a in [(1,2), (2,3), (3,4)]] == [
        Fraction(5, 16), Fraction(3, 8), Fraction(7, 16)]


def height(rows):
    """Pluecker height after saturation, from any independent integral rows."""
    m = Matrix(rows)
    minors = [abs(int(m[:, cols].det()))
              for cols in combinations(range(m.cols), m.rows)]
    return max(minors)//gcd(*minors)


def independent(rows):
    basis = []
    for row in rows:
        if Matrix(basis+[row]).rank() > len(basis):
            basis.append(row)
        if len(basis) == 6:
            break
    return basis


def reduced_data(z, s):
    Z = z*z
    # Reduce (z*A, B) with exact dot products.
    a, b = Matrix([z, s % Z]), Matrix([0, Z])
    while True:
        if a.dot(a) > b.dot(b):
            a, b = b, a
        if 2*abs(a.dot(b)) <= a.dot(a):
            break
        b -= ((2*a.dot(b)+a.dot(a))//(2*a.dot(a)))*a
    x, c = int(a[0]//z), int(a[1])
    y, d = int(b[0]//z), int(b[1])
    if x*d-y*c < 0:
        y, d = -y, -d
    assert x*d-y*c == Z and gcd(x,y) == 1
    r = [x*x,x*y,y*y] + [4*(v+31*u)//Z
                          for v,u in zip([c*c,c*d,d*d],[x*x,x*y,y*y])]
    assert r[0]*r[5]+r[2]*r[3]-2*r[1]*r[4] == 4*Z
    assert r[3]*r[5]-r[4]**2 == 496
    return r


def check_box(z, r, bound, counts):
    # Exercise the geometric bound independently of the way the hits are found.
    hits = {}
    for h in range(z):
        row = [centred(2639*h*i,z) for i in r]
        if max(map(abs,row)) <= bound:
            hits[h] = row
    assert len({tuple(v) for v in hits.values()}) == len(hits)
    basis = independent(list(hits.values()))
    d = len(basis)
    counts[d] += 1
    if not d:
        assert len(hits) == 1
        return
    g = gcd(z,*hits)
    q, H = z//g, height(basis)
    assert len(hits)*H*z**d <= (d+2)**d*q*bound**d
    lifted = [row+[0] for row in basis]+[r+[z]]
    Hp = height(lifted)
    assert Hp*q <= (d+1)*max([z]+list(map(abs,r)))*H
    # The cyclic subgroup of the centred fractional parts has exactly q elements.
    assert len({(i*h)%z for i in range(z) for h in [g]}) == q
    if d == 2:
        V = Matrix(lifted)
        D = V[:,:3].det()
        if D:
            L = V[:,:3].adjugate()*V[:,3:]
            assert Matrix([r[:3]])*L == D*Matrix([r[3:]+[z]])


def check():
    algebra()
    counts = Counter()
    for e in range(1,5):
        z = 10**e
        for s in decimal_roots(e):
            r = reduced_data(z, s)
            for n in (1,2,4,6,8,9,10,11,12,13,14,15,16,18,20,25,32,45):
                check_box(z, r, z*n//100, counts)
    require(set(counts) == set(range(7)), f"untested rank: {counts}")
    print("joint boxes per rank", sorted(counts.items()))


if __name__ == "__main__":
    check()
