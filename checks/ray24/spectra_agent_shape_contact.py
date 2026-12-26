"""Exact local ranks, coordinate changes and margin for the contact test.

The spectral input and the existence of a solution are not tested here.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import accumulate

from sympy import Poly, cancel, expand, symbols


A, B, C = Q(2639, 4), 3720, Q(744, 5)
S = -31


def rank_sequence(rows):
    pivots = {}
    for row in rows:
        w = {c: x for c, x in row.items() if x}
        while w:
            c = min(w)
            t = w[c]
            if c not in pivots:
                pivots[c] = {j: x/t for j, x in w.items()}
                break
            for j, x in pivots[c].items():
                y = w.get(j, Q(0))-t*x
                if y:
                    w[j] = y
                else:
                    w.pop(j, None)
        yield len(pivots)


def branch(J):
    # X/s with constant term K, stored as Laurent polynomials in K.
    signal = {2: (2, A/S), 3: (1, Q(B, S)), 4: (0, -C*C/S)}
    Y = [{1: Q(1)}]
    for j in range(1, J):
        w = defaultdict(Q)
        if j in signal:
            r, x = signal[j]
            w[r-1] += x/2
        for i in range(1, j):
            for r, a in Y[i].items():
                for t, b in Y[j-i].items():
                    w[r+t-1] -= a*b/2
        Y.append({r: a for r, a in w.items() if a})
    return Y


def rank_bound(N, J):
    phi = min(J//4, N)
    return (N+1)*J-J*J//4+phi*J-2*phi*(phi+1)


def check_ranks():
    Y = branch(25)
    assert Y[1] == {} and Y[2] == {1: A/(2*S)}
    assert Y[3] == {0: Q(B, 2*S)}
    assert Y[4] == {-1: -C**2/(2*S), 1: -A**2/(8*S*S)}
    for N in range(1, 11):
        tests = [(i, j, e) for e in (0, 1)
                 for j in range(N+1-2*e) for i in range(N+1-2*e-j)]
        assert len(tests) == N*N+N+1
        rows = defaultdict(dict)
        for c, (i, j, e) in enumerate(tests):
            if not e:
                rows[j, i][c] = Q(1)
                continue
            for a in range(2*N-j):
                for r, value in Y[a].items():
                    rows[j+a, i+r][c] = value
        for positive in (True, False):
            keys = sorted(k for k in rows if not positive or k[1] >= 0)
            ranks = list(rank_sequence(rows[k] for k in keys))
            for J in range(1, 2*N+1):
                first = sum(min(J, 2*(N-i)+1) for i in range(N+1))
                second = sum(max(0, J-4*i) for i in range(1, N+1))
                assert first+second == rank_bound(N, J)
                idx = sum(j < J for j, _ in keys)-1
                assert 0 <= idx and ranks[idx] <= first+(0 if positive else second)


def changes():
    K, Z, Y, U, t = symbols("K Z Y U t")
    d = S+A*Z**2
    F = d*K**2+B*Z**3*K-C**2*Z**4
    xi2 = Z**2*(1+B/A*Z/K-C**2/A*Z**2/K**2)
    assert cancel(K**2*(S+A*xi2)-F) == 0
    h = K+B*Z**3/(2*d)
    assert cancel(h**2-F/d-Z**4*(C**2/d+B**2*Z**2/(4*d**2))) == 0
    M = Poly(4*S*C**2+A**2*K**2, K)
    assert M.nth(0) and M.gcd(M.diff()).degree() == 0
    # A pole in K, a root at zero and a ramified double group away from zero.
    P = (Z*K-1)*K**3*((K-2)**2-Z)
    H = Poly(cancel(Y**6*P.subs(K, 1+1/Y)), Y)
    assert expand(H.LC()-P.subs(K, 1)) == 0
    assert expand(H.as_expr().subs(Z, 0)+(Y+1)**3*(Y-1)**2*Y) == 0
    for root in (t**2/(1-t**2), -1, 1/(1+t), 1/(1-t)):
        assert cancel(H.as_expr().subs({Z: t**2, Y: root})) == 0
    # Residue blocks after a power substitution and their product.
    R = K+t*U+2*t**2
    P3 = expand(R*R.subs(t, -t)).subs(U**2, F).subs(t**2, Z)
    assert expand(P3-((K+2*Z)**2-Z*F)) == 0


def marked_roots():
    K, Z, T, H = symbols("K Z T H")
    # A degree-four relation in the first variable, with three terms
    # attaining the initial order and a double root at each of K=+/-1.
    Y = Z/K
    x = T/K
    G = (T**2+31)**2-2*A*(T**2+31)*H**2+A**2*H**4+H**6*(1+T)
    value = G.subs({T: x, H: Y})
    F = (S+A*Z**2)*K**2+B*Z**3*K-C**2*Z**4
    rem = Poly(value, T).rem(Poly(T**2-F, T)).as_expr()
    leading = expand(rem).coeff(Z, 4)
    assert cancel(leading-A**2*(1-1/K**2)**2) == 0
    assert all(expand(rem).coeff(Z, j) == 0 for j in range(4))
    P = Poly(cancel(leading*K**4), K)
    assert P.gcd(P.diff()).degree() == 2
    assert P.gcd(P.diff()).gcd(P.diff().diff()).degree() == 0


def margin():
    p, q = 543, 500
    gamma, a = Q(p, q), Q(793, 500)
    m = a-(a**3-(a-gamma)**3/(1-gamma/4))/(6*gamma)
    assert m == Q(2185682257, 2185500000) > 1+Q(1, 20000)
    assert (a-gamma)/(1-gamma/4) < 1
    assert 8*gamma < 9
    # Number of integer pairs l,h >= 0 with l+gamma*h < x.
    sums = [0]+list(accumulate(p*i//q for i in range(q)))

    def triangle(x):
        if x <= 0:
            return 0
        n = (x*q-1)//p+1
        b, r = divmod(n, q)
        return x*n-(b*sums[-1]+p*q*b*(b-1)//2+p*b*r+sums[r])

    for x in list(range(51))+[501, 1000, 5420]:
        assert triangle(x) == sum(x-p*i//q for i in range((x*q+p-1)//p))
    # A finite instance for ell=1. The polynomial coefficient lift has
    # h_(i+delta)/h_i <= 1+1/N, already included in this calculation.
    N = 100000
    D = N*N+N+1
    count = 0
    for w in range(1, 793*N//500+1):
        J = max(0, 4*(w*q-p*N)//(4*q-p))
        assert J <= min(w, N)
        bound = N*rank_bound(N, J)+(N+1)*triangle(w-J)
        count += max(0, (N+1)*D-bound)
    assert (N+7)*(N+1)*D < count < (N+8)*(N+1)*D


if __name__ == "__main__":
    check_ranks()
    changes()
    marked_roots()
    margin()
    print("Free branch ranks, conic and tangent changes, multiplicities and margin verified")
