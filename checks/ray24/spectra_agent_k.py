"""Rational certificates for the seven forms in a2-ray24-spectra-k.md."""
from fractions import Fraction as Q
from math import prod

from sympy import Matrix, Rational, diag, eye, zeros

from spectra_agent import log_bounds


def flags():
    e = eye(7)
    for sign in (1, -1):
        z = eye(7)
        z[5, :] -= sign*e[0, :]
        z[6, :] -= sign*e[1, :]
        k = eye(7)
        k[5, :] -= sign*(e[2, :] + e[3, :])
        k[6, :] -= sign*(e[3, :] + e[4, :])
        yield [1, 0, 3, 2, 1, 3, 2], z
        yield [1, 2, 0, 1, 2, 2, 3], k


def check_frames():
    c, d, D = Q(744, 5), Q(-25, 2), 14880
    alpha = d/c
    assert 2*c*d == -3720 and alpha*c == d
    assert all((D*x).denominator == 1 for x in (alpha, c, d, alpha*d))
    assert D*(6*6 + 6*36 + c + abs(d)*6 + abs(alpha*d)*36 + 139 + 139*6) < 10**8
    assert log_bounds(Q(2*10**8))[1] < 20
    # Integer matrix for a common change in the rank proof.
    a = Matrix([
        [136087,1468,0,0,0,0,0],
        [908,199357,0,0,0,0,0],
        [0,0,44379,-3120,244,0,0],
        [0,0,-2720,51392,-6889,0,0],
        [0,0,267,-1187,102020,0,0],
        [0,0,0,0,0,101334,5901],
        [0,0,0,0,0,3562,148890],
    ])
    assert a.det()
    s = zeros(7)
    # Height calculation uses the inverse of this diagonal as row metric.
    h = diag(2, 4, 1, 1, 2, 2, 3)/2
    assert h.det() > 0
    factors = []
    for w, f in flags():
        assert f.det() == 1
        g = []
        for j in range(1, 4):
            m = f[[i for i, b in enumerate(w) if b >= j], :]
            n = m*a
            s += n.T*(n*n.T).inv()*n/2
            t = m*h
            u = Q((t*t.T).det())
            g.append(u)
        factors.append(prod(g))
    assert s.trace() == 23
    r = s - Rational(23, 7)*eye(7)
    assert max(sum(abs(x) for x in r[i, :]) for i in range(7)) < Rational(1, 100)
    assert all((46*i) % 14 for i in range(1, 7))
    assert factors[:2] == factors[2:]
    # exp(14 times the centered sum of the two flag costs).
    ratio = prod(factors[:2])**7/Q(h.det())**46
    assert 28 < log_bounds(ratio)[0] < log_bounds(ratio)[1] < 35
    print("projection error < 1/100, centered flag height < 5/2")


def check_orders():
    left = [270, 237, 203, 168, 133, 96, 59, 20]
    right = [267, 229, 191, 155, 119, 84, 50, 17]
    q = left + right
    mass = Q(sum(q), 84)
    penalty = Q(sum(m*(m-1) for m in q), 168)
    gain = Q(0)
    for i, (lo, hi) in enumerate(zip(left, right)):
        gain += lo*(Q(3, 84) - Q(19, 7)*log_bounds(Q(84-i, 83-i))[1])
        gain += hi*(Q(23, 7)*log_bounds(Q(85+i, 84+i))[0] - Q(3, 84))
    assert max(q) == 270 and mass == Q(383, 14) and 93*mass < penalty < 2591
    assert gain > Q(5192, 1000)
    assert log_bounds(Q(92))[1] + 1 < 6
    assert log_bounds(Q(124))[1] < 5 and log_bounds(Q(10))[1] < 3
    # The successive jet, field and archimedean costs plus the line height.
    L = 4600000
    extra = 3*penalty + (3 + 5*270 + 7*270 + 20)*mass
    assert 14*mass < L and extra < L/40
    assert gain - Q(5, 2) - Q(1, 40) > penalty/1000
    def four_groups(n):
        h = n//4
        return sum(max(j-h, 0) + 3*max(h-j, 0) for j in range(n))
    p4 = Q(sum(four_groups(n) for n in q), 84)
    assert p4 == Q(164069, 84) and p4 > 3*23*mass
    assert gain - Q(5, 2) - Q(1, 40) > p4/750
    # The converse for arbitrary orders bounded by L/300.
    assert max(q)*300 < L
    assert Q(2416, 2000)-log_bounds(Q(8))[0]/4 < Q(7, 10)
    assert Q(23, 7)*Q(4, 5) + Q(1, 5) + Q(7, 3000) + Q(100, L) < 3
    assert Q(29, 100) - Q(2, 7) - Q(100, L) - Q(7, 3000) > 0
    assert Q(5, 4)*(L+2) < 2*L
    assert log_bounds(Q(14880*149*14880*6))[1] + 4 < 100
    print("mass", mass, "penalty", penalty, "four groups", p4, "gain > 5.192")
    print("conditional lower bounds L/1000 and L/750, converse above 0.29 L")


def check_quadratic():
    a, b, c, m = 65975, 372000, 2214144, 119040
    assert b*b + 4*a*c == 51*m*m
    assert a == 25*7*13*29 and m == 2**8*3*5*31
    assert 12*a+b+8*m < 3000000 and log_bounds(Q(3000000))[1] < 15
    endpoints = (Q(9, 50), Q(1, 2), Q(37, 50))
    r = [1/x - 1/(2-x) for x in endpoints]
    j = sum(1 - 1/(2-x) + log_bounds(1/(x*(2-x)))[0]/2 for x in endpoints)
    beta = 11*r[1]/12 + r[2]
    log2 = log_bounds(Q(2))[1]
    assert log_bounds(Q(13*17*29*31))[1] < 13
    assert 3*log_bounds(Q(10))[1] + log_bounds(Q(5))[1] < 10
    L = 4600000
    assert (j-log2)*(L-10) > sum(r)*(L+15)/12 + beta*(L/4+13) + 10000
    assert j-log2 > sum(r)/12 + beta/4
    print("quadratic factor, conditional log radical away from twelfth powers > L/4")


if __name__ == "__main__":
    check_frames()
    check_orders()
    check_quadratic()
