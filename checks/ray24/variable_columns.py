"""Check the elimination identities and filtered examples for auxiliary columns."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb

import sympy as sp

from joint_contacts import A, D, P, root_terms


def identities():
    z, k, X, t = sp.symbols("z k X t")
    a, b, c = sp.Rational(2639, 4), 3720, sp.Rational(744, 5)
    F = (a*z**2-31)*k**2+b*z**3*k-c**2*z**4
    lam = -b*sp.Rational(31, 816)/(2*(a*sp.Rational(31, 816)-31))
    f0 = F.subs(k, lam*z).expand()
    nonzero = z*z-sp.Rational(31, 816)
    assert sp.rem(f0, nonzero, z) == 0 and sp.degree(f0, z) == 4
    assert sp.rem(sp.diff(F, k).subs(k, lam*z), nonzero, z) == 0
    assert sp.gcd(nonzero, sp.diff(F, z).subs(k, lam*z)) == 1
    assert sp.expand(sp.discriminant(F, k)-4*c**2*z**4*(816*z**2-31)) == 0
    r, s, h, j = sp.symbols("r s h j")
    matrix = sp.Matrix(2, 2, sp.symbols("m:4"))
    left = sp.Matrix([[1, r], [0, h]])
    right = sp.Matrix([[1, 0], [s, j]])
    assert sp.expand((left*matrix*right).det()-h*j*matrix.det()) == 0
    for m in range(2, 5):
        poly = sum(x*t**i for i, x in enumerate(sp.symbols("c:%d" % (m+1))))
        assert sp.expand(sp.discriminant(poly.subs(t, r+h*t), t) -
                         h**(m*(m-1))*sp.discriminant(poly, t)) == 0


@lru_cache(None)
def terms(m, model, limit):
    # Divide both t and X by the chosen global s. The negative sign flips both.
    out = []
    for j in range(m+1):
        coeff = comb(m, j)
        x = (m-j)*pow(2, -1, P) % P
        for i in range(limit//2+1):
            if not coeff:
                break
            out.append((j, 2*i, coeff % P))
            if model == 0:  # constant
                break
            if model == 1:  # quadratic Taylor polynomial
                coeff = coeff*D*(m-j-i)*pow(i+1, -1, P) % P
            else:  # full square root
                coeff = coeff*A*(x-i)*pow(i+1, -1, P) % P
    return out


def filtered(m, model, h, g, limit=9, fibre_degree=2):
    # Test simultaneous orders strictly greater than the homogeneous weight.
    assert abs(g) <= h
    cols = []
    for j, k, x in product(range(m+1), range(fibre_degree+1), range(2)):
        if x+k > fibre_degree:
            continue
        expansion = defaultdict(int)
        for l, a, coeff in (root_terms(limit+1) if x else [(0, 0, 1)]):
            for i, b, v in terms(j, model, limit):
                if l+b+i*h < limit:
                    expansion[l+b, k+a, i, (x+j) % 2] += coeff*v
        for z in range(limit):
            cost = k+2*x+z+j*g+m*(h-g)/2
            if cost >= limit:
                break
            col = {(z+l+i*h, i, a, y): v % P for (l, a, i, y), v in expansion.items()
                   if v % P and z+l+i*h < limit}
            cols.append((cost, col))
    basis = {}
    for cost, col in sorted(cols, key=lambda x: x[0]):
        while col:
            first = min(col)
            assert first[0] <= cost, (m, model, h, g, first, cost)
            if first not in basis:
                scale = pow(col[first], -1, P)
                basis[first] = {r: v*scale % P for r, v in col.items()}
                break
            scale = col[first]
            for r, v in basis[first].items():
                val = (col.get(r, 0)-scale*v) % P
                if val:
                    col[r] = val
                else:
                    col.pop(r, None)
        else:
            raise AssertionError((m, model, h, g, cost))


if __name__ == "__main__":
    identities()
    count = 0
    for m, model, h in product(range(1, 5), range(3), map(Q, (1, 2, "5/2", 3, 4, "9/2", 6))):
        for g in (-h, -h/2, Q(0), Q(1), h):
            filtered(m, model, h, g)
            count += 1
    print(f"Checked the two singular fibres, elimination identities and {count} filtered examples.")
