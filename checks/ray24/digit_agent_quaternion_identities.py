"""Independent identities for the curve, plane and line arguments."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd

from sympy import Matrix, expand, symbols

from digit_agent_quaternion_templates import rows
from digit_agent_quaternion_lines import (
    MOD, TWO, WORK, coefficients, exponent_recovery, lines, roots5, unit_root,
)
from window_gap import require


def identities():
    a, b, c, d, x, y, f, h, A, m, T = symbols("a b c d x y f h A m T")
    D, G, J = h*a*c-f*b*d, h*x*c-f*b*y, a*y-x*d
    e, ep = A*c-m*f*T*b, A*y-m*h*T*x
    for term in (G*a+J*f*b-D*x, G*d+J*h*c-D*y,
                 A*G-h*x*e+f*b*ep, A*J-a*ep+x*(A*d-m*h*T*a)):
        require(expand(term) == 0, "quaternion identities")
    require((-1581) % 13 not in {(j*j) % 13 for j in range(13)}, "inert prime")
    require(154000*16*17**2*(2005*100+1402*231) < 40000000000*10000, "constant")
    require(154000*16*17**2*(4*8+10) < 40000000*100*8, "slope")
    for p in (2, 5):
        require(10**136 < p**(500 if p == 2 else 200), "local valuation bound")


def wedge(row, s, modulus):
    """Compute the wedge by multiplication in (Z/modulus)[r]/(r^2-51)."""
    e, h2, h5, _, _, f, fr, t, ts = row
    lam = int(-128*s*(t+ts*s))
    eta = F(1-(2*h2-1)*s, 16) if e != 1 else F(1+2*(2*h5-1)*s)
    mu = int(16*2639*f*eta), int(16*2639*fr*eta)

    def times(z, w):
        return z[0]*w[0]+51*z[1]*w[1], z[0]*w[1]+z[1]*w[0]

    def bar(z):
        return z[0], -z[1]

    b = [(1, 0), (s, 0), (0, -1), (0, -s)]
    c = [(1, 0), (-s, 0), (0, 1), (0, -s)]
    c0, c1, c2 = coefficients(row, s, modulus)
    for T in (0, 1, 2, 37):
        row1 = []
        for w, z in zip(b, c):
            y = times(mu, w)
            row1.append((lam*z[0]-T*y[0], lam*z[1]-T*y[1]))
        for l, (i, j) in enumerate(combinations(range(4), 2)):
            lhs = times(row1[i], bar(row1[j]))
            rhs = times(row1[j], bar(row1[i]))
            require(lhs[0] == rhs[0] and (lhs[1]-rhs[1]) % 2 == 0, "divisible by 2r")
            expected = (lhs[1]-rhs[1])//2
            require((expected-c0[l]-T*c1[l]-T*T*c2[l]) % modulus == 0, "wedge")


def local_cases():
    for h2 in (0, 1):
        for h5 in (0, 1):
            s = unit_root(5, h5, 302)
            pi2 = (1+(2*h2-1)*s)*pow(2, -1, MOD)
            pi5 = 1+2*(2*h5-1)*s
            omega = (pi2*pi5)**2 % MOD
            lookup = exponent_recovery(omega)
            for n in (0, 1, 2, 3, 806235, 2**32-1, 2**33, 5**34-7):
                u = pow(omega, n, MOD)
                require(lookup(u) == n, "round trip for exponent residue")
                for k in (0, 1, 7, 18, 35, 36, 45):
                    v = u+5**k
                    roots = roots5(1, -u-v, u*v)
                    require(u in roots and v % MOD in roots, "multiple roots")
                require(u in roots5(5, 7, -5*u*u-7*u), "linear reduction")
    require(roots5(1, 0, -5) == () and roots5(1, 0, -2) == (), "impossible squares")
    require(roots5(25, 5, 1) == (), "constant reduction")


def count_lines():
    vectors = set(lines(4))
    require(len(vectors) == 11738, "line count")
    for a, b, c, d, e, f in vectors:
        require(a*f-b*e+c*d == 0 and gcd(a, b, c, d, e, f) == 1, "primitive wedge")
    # Independently count all solutions by convolving the three product distributions.
    def count(bound):
        vals = range(-bound, bound+1)
        dist = {}
        for i in vals:
            for j in vals:
                dist[i*j] = dist.get(i*j, 0)+1
        return (sum(dist.get(-u-v, 0)*i*j for u, i in dist.items() for v, j in dist.items())-1)//2
    require(len(vectors) == count(4)-count(2)-count(1), "independent primitive count")


if __name__ == "__main__":
    identities()
    count_lines()
    local_cases()
    for tpl in rows():
        wedge(tpl, unit_root(2, tpl[1], 64), TWO)
        wedge(tpl, unit_root(5, tpl[2], 302), WORK)
    print("Plane identities, primitive line count, singular roots and exponent recovery verified")
    print("Independent wedge computations agree at 2 and 5 for all 480 templates")
