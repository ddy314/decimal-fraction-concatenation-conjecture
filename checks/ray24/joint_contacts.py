"""Test the sharp two-basis bound by linear algebra over a split prime.

Use x=X/s, t=T/s, u=U/s so the two specializations are +/-1.
Sparse column elimination works in the independent variables k,z and
the two indeterminates for the errors of order two and three.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb

import sympy as sp


def symbolic():
    z, k, t, u, x, s, h, a, b = sp.symbols("z k t u x s h a b")
    d = s**2 + a*z**2
    f = d*k*k + b*z**3*k-h**2*z**4
    p = k*t*t - 2*x*t + d*k + b*z**3
    assert sp.expand(k*p-(k*t-x)**2-h*h*z**4) == sp.expand(f-x*x)
    for sign in (-1, 1):
        j = sign*sp.I*h
        den = t*t-d
        K = z*z*(b*z-2*j*t)
        X = K*t+j*z*z*den
        assert sp.expand(X*X-(d*K*K+b*z**3*K*den-h**2*z**4*den**2)) == 0
        assert sp.expand(K*t*t-2*X*t+d*K+b*z**3*den) == 0
    y = sp.symbols("y")
    x0 = s*k + a*k*z*z/(2*s) + b*z**3/(2*s)
    assert all(sp.expand(x0*x0-f).coeff(z, j) == 0 for j in range(4))
    q = sp.expand(x0*(s+a*z*z/(2*s)+z**3*y)-d*k-b*z**3/2)
    assert q.coeff(z, 3) == s*k*y and all(q.coeff(z, j) == 0 for j in range(3))


P = 1000003
A = -2639*pow(124, -1, P) % P
B = -120 % P
C = 744**2*pow(775, -1, P) % P
D = A*pow(2, -1, P) % P


@lru_cache(None)
def root_terms(N):
    # x=k sqrt(1+z^2(A+Bz/k+Cz^2/k^2)).
    half, coef = pow(2, -1, P), 1
    res = []
    for j in range((N-1)//2+1):
        if j:
            coef = coef*(half-j+1)*pow(j, -1, P) % P
        for b in range(j+1):
            for c in range(j-b+1):
                h = b+2*c
                if 2*j+h < N:
                    val = coef*comb(j, b)*comb(j-b, c)*pow(A, j-b-c, P)*pow(B, b, P)*pow(C, c, P)
                    res.append((2*j+h, 1-h, val % P))
    return res


@lru_cache(None)
def aux_terms(m, n):
    # Powers of 1+z^2 v and 1+D z^2+z^3 w, respectively.
    res = []
    for i, j in product(range(m+1), range(n+1)):
        for k in range(n-j+1):
            coeff = comb(m, i)*comb(n, j)*comb(n-j, k)*pow(D, k, P)
            res.append((2*i+3*j+2*k, i, j, coeff % P))
    return res


def column(K, Z, X, m, n, threshold):
    terms = root_terms(threshold-Z) if X else [(0, 0, 1)]
    out = defaultdict(int)
    for z1, k1, a in terms:
        for z2, i, j, b in aux_terms(m, n):
            q = Z + z1 + z2
            if q < threshold:
                # Even and odd columns decouple on the two branches.
                out[(q, K+k1, i, j, (X+m+n) % 2)] += a*b
    return {key: v % P for key, v in out.items() if v % P}


def dimension(W, m, n, threshold):
    basis = {}
    nullity = 0
    for i, j, X in product(range(m+1), range(n+1), range(2)):
        d = W-i-j-2*X
        for k in range(d+1):
            for z in reversed(range(d-k+1)):
                col = column(k, z, X, i, j, threshold)
                while col:
                    h = min(col)
                    if h not in basis:
                        a = pow(col[h], -1, P)
                        basis[h] = {r: v*a % P for r, v in col.items()}
                        break
                    a = col[h]
                    for r, v in basis[h].items():
                        w = (col.get(r, 0)-a*v) % P
                        if w:
                            col[r] = w
                        else:
                            col.pop(r, None)
                else:
                    nullity += 1
    return nullity


def check():
    symbolic()
    systems = 0
    for W in range(9):
        for m, n in product(range(min(W, 4)+1), range(min(W, 3)+1)):
            h = W+n+(m+1)//2
            expected = int(m % 2 == 0 and W >= 3*(m//2)+2*n)
            assert dimension(W, m, n, h) == expected, (W, m, n)
            assert dimension(W, m, n, h+1) == 0, (W, m, n)
            systems += 2
    print(f"Checked the graph identities and {systems} joint contact matrices.")


if __name__ == "__main__":
    check()
