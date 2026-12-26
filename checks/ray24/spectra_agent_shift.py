"""Exact stability, contact and radical checks for a2-ray24-spectra-shift.md."""
from fractions import Fraction as Q
from math import comb

from sympy import Matrix, Rational, eye, zeros, symbols

from spectra_agent import log_bounds


def flags():
    k, x, z = symbols("k X z")
    y = Matrix([-2639 * (-1)**j for j in range(5)] + [0]*4
               + [2391 * (-1)**j for j in range(3)])
    a = Rational(2639, 248)
    K, X, Z = [list(eye(12)[i, :] for i in r) for r in
               (range(5), range(5, 9), range(9, 12))]
    Y = Matrix([248*2639*k*z**j for j in range(5)]
               + [-8*2639*x*z**j for j in range(4)]
               + [248*14880*z**(3+j) for j in range(3)])
    data = []
    for sign in (1, -1):
        rows = list(enumerate(K)) + list(enumerate(Z, 3))
        for j in range(3):
            f = sign*X[j] - K[j] + a*(K[j+2] + Z[j])
            g = 248*k + 8*sign*x - z**2*(2639*k + 14880*z)
            assert ((f*Y)[0] + 2639*z**j*g).expand() == 0
            rows.append((j+4, f))
        rows.append((5, sign*X[3] - K[3]))
        data.append(rows)
    shift = []
    for block in (K, X, Z):
        for j in range(len(block)):
            f = sum((comb(j, i)*block[i] for i in range(j+1)), zeros(1, 12))
            assert ((f*Y)[0] - (z+1)**j*(block[0]*Y)[0]).expand() == 0
            shift.append((j, f))
    data.append(shift)
    basis = Matrix.vstack(*(eye(12)[i, :] - y[i]/y[0]*K[0] for i in range(1, 12)))
    result = []
    for n, rows in enumerate(data):
        rows.sort(key=lambda pair: pair[0])
        b, forms = zip(*rows)
        m = Matrix.vstack(*forms)
        p = m*y
        i = max(j for j in range(12) if p[j])
        assert b[i] == (5 if n < 2 else 0)
        r = m - p*m[i, :]/p[i]
        r.row_del(i)
        if n == 2:
            r[0, :] *= Rational(2391, 2639)
        w = list(b[:i] + b[i+1:])
        f = r[:, 1:]
        assert f*basis == r and abs(f.det()) == 1
        assert sum(w) == (37 if n < 2 else 19)
        if n < 2:
            assert 248*f[-1, :] == (248*f[-1, :]).applyfunc(int)
            assert (r[0, :]*Y)[0].subs(z, 0) == 248*2639*k
        else:
            assert f == f.applyfunc(int)
            for h, th in ((X[0], X[0]+X[1]),
                          (2639*Z[0] + 2391*K[0],
                           2639*(Z[0]+Z[1]) + 2391*(K[0]+K[1])),
                          (Z[0]+Z[1], Z[0]+2*Z[1]+Z[2])):
                for j, row in enumerate((h, th)):
                    assert (row*y)[0] == 0
                    coeff = row[:, 1:]*f.inv()
                    assert coeff == coeff.applyfunc(int)
                    assert all(not c or weight >= j for c, weight in zip(coeff, w))
                assert ((th*Y)[0] - (z+1)*(h*Y)[0]).expand() == 0
        result.append((w, f))
    return result


def stability(data):
    # A common change of coordinates for proving the rank inequalities only.
    d = Matrix([
        [318840,-415270,189281,-199654,0,0,0,0,181832,-134508,143772],
        [-278731,564814,-271268,280069,0,0,0,0,-261153,179047,-198981],
        [268910,-551770,317419,-317888,0,0,0,0,286770,-198090,221044],
        [-261963,544146,-310438,351819,0,0,0,0,-294846,208479,-233800],
        [0,0,0,0,889005,-90536,-88007,10635,0,0,0],
        [0,0,0,0,-204494,219743,-24117,5865,0,0,0],
        [0,0,0,0,22417,-59512,103548,-41258,0,0,0],
        [0,0,0,0,-3410,9790,-41245,99693,0,0,0],
        [246210,-501092,268801,-283264,0,0,0,0,310374,-189540,190254],
        [-237890,495260,-282131,299624,0,0,0,0,-279510,202790,-206342],
        [235913,-490137,279872,-316930,0,0,0,0,271233,-195210,222785],
    ])
    assert d.det()
    s = zeros(11)
    for (w, f), c in zip(data, [1, 1, 2]):
        for j in range(1, max(w)+1):
            m = f[[i for i, b in enumerate(w) if b >= j], :]*d
            s += Rational(c, 2)*m.T*(m*m.T).inv()*m
    assert s.trace() == 56
    h = s - Rational(56, 11)*eye(11)
    err = max(sum(abs(x) for x in h[i, :]) for i in range(11))
    assert err < Rational(1, 242)
    assert all((112*i) % 22 for i in range(1, 11))
    print("rank 11, total order 56, projection error < 1/242")


def estimates():
    # The conic specialized at z=-1, X=0, 2391*k=14880.
    m = (25*(2639-124)*14880**2 - 100*3720*14880*2391
         - 4*744**2*2391**2)
    assert m and abs(m)*248*14880*8*31*2639*248*2639 < 2**150
    log2 = log_bounds(Q(2))[1]
    assert log2 < Q(694, 1000)
    # Bounds for the twelfth-root inequality (2) of a2-ray24-layers.md.
    endpoints = (Q(9, 50), Q(1, 2), Q(37, 50))
    r = [1/a - 1/(2-a) for a in endpoints]
    j = sum(1 - 1/(2-a) + log_bounds(1/(a*(2-a)))[0]/2 for a in endpoints)
    beta = 11*r[1]/12 + r[2]
    L = 4600000
    assert (j-log2)*(L-10) > sum(r)*(L+1)/12 + beta*L/4 + 10000
    assert (j-log2) > sum(r)/12 + beta/4
    assert Q(1, 4)*L - (L+1)/101 - 100*7 > Q(239, 1000)*L
    assert Q(1, 4)-Q(1, 101) > Q(239, 1000)
    assert Q(239, 2000) > Q(1, 11) + Q(201, L)
    assert 5-Q(56, 11)*Q(9, 10) > Q(201, L)
    assert 5-Q(56, 11)*Q(6, 5)+6*Q(1, 5) > Q(201, L)
    assert (Q(1, 11)+Q(201, L))*(Q(10, 9)-Q(5, 6))/2 < Q(1, 50)
    print("twelfth-root comparison implies derivative weight > 0.239 L")


if __name__ == "__main__":
    stability(flags())
    estimates()
