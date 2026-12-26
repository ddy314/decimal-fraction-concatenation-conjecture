"""Exact matrix and projection tests for both signed graphs of the ray."""

from itertools import product

from sympy import Matrix, expand, symbols

from digit_agent_biquaternion import Field, s, i, r, T, b0, A, c0, hp, hm
from digit_agent_biquaternion_witness import lift_generator, aa, bb
from digit_agent_quaternion_templates import rows
from window_gap import require


def conj(x, n):
    return x.conj(n)


def mul(l, r):
    a, b, c, d = l
    e, f, g, h = r
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def transpose(m):
    return m[0], m[2], m[1], m[3]


def det(m):
    return m[0]*m[3]-m[1]*m[2]


def adj(m):
    return m[3], -m[1], -m[2], m[0]


def constants(f, t, eta, q):
    a = eta/t
    b = -q*hp/(A*conj(f, 2))
    e = i*a+b
    nu = Field(-31*a.v[1])+T*b.v[2]
    mu = Field(b.v[0])+i*a.v[0]
    t0 = conj(e, 2)/e
    t1 = t0*hp/hm
    require(t1 == conj(e, 1)*conj(f, 2)/(conj(e, 3)*f), "two slopes")
    k0 = -8*r*q/e
    k1 = -8*r/(hm*e)
    j0 = -t0*conj(k1, 1)/conj(f, 2)
    j1 = -t1*conj(k0, 1)/conj(f, 2)
    require(2*b0*k1/j1 == -2*s/(A*a), "agreement of column parameters")
    require(t0/conj(nu, 2)/conj(f, 2) == conj(t0/conj(nu, 2)/conj(f, 2), 4), "iota")
    slope = t0/conj(nu, 2)/conj(f, 2)
    require(conj(slope, 3)/slope == hp/hm, "off-diagonal obstruction")
    return e, nu, mu, t0, t1, k0, k1, j0, j1


def matrix_pair(u, v, f, nu):
    U = u, conj(u, 2), conj(u, 3)/conj(f, 2), conj(u, 1)/f
    V = v, conj(v, 2), conj(nu, 2)*conj(v, 4), nu*conj(v, 6)
    return U, V


def graph(U, V, t):
    return mul((-t*V[1], V[0], -t*V[3], V[2]), transpose(U))


def left(h, l, f, nu):
    M = h, conj(h, 3)*conj(f, 2), conj(h, 2), conj(h, 1)*f
    N = l, conj(l, 4)/conj(nu, 2), conj(l, 2), conj(l, 6)/nu
    return M, N


def table(row):
    residue, h2, h5, _, _, f0, f1, t0raw, t1raw = row
    j = 2*residue % 3
    eta = 2/(1+(2*h2-1)*s) if j != 2 else 1+(2*h5-1)*2*s
    f, t = Field(f0)+r*f1, Field(t0raw)+s*t1raw
    _, nu, _, t0, t1, k0, k1, j0, j1 = constants(f, t, eta, 10**j)
    h, l = 2+s+r, 3+i+T
    M, N = left(h, l, f, nu)
    M2, N2 = left(h+s*r, l+i*T, f, nu)
    B = tuple(x/det(M) for x in mul(M2, adj(M)))
    C = tuple(x/det(N) for x in mul(N2, adj(N)))
    for m, index, k in ((B, 3, conj(f, 2)), (C, 4, 1/conj(nu, 2))):
        require(m[3] == conj(m[0], 2) and m[2] == conj(m[1], 2), "matrix symmetry")
        require(conj(m[0], index) == m[0], "diagonal field")
        require(conj(m[1]/k, index) == m[1]/k, "off-diagonal field")
    require(det(M) != 0 and det(N) != 0, "projection multipliers")
    # Recover the eight rational bilinear forms on the 16 elementary tensors.
    vectors = []
    invk, invj = k1.inv(), j1.inv()
    for u, v in product((Field(1), s, r, s*r), (Field(1), i, T, i*T)):
        U, V = matrix_pair(u, v, f, nu)
        D, E = graph(U, V, t0), graph(U, V, t1)
        X, Y = E[0]*invk, E[1]*invj
        require(X == conj(X, 2) and Y == conj(Y, 2), "two components over K")
        for mat, x, y, a, b in ((E, X, Y, k1, j1), (D, conj(Y, 1), conj(X, 1), k0, j0)):
            require(mat == (a*x, b*y, conj(nu, 2)*conj(a*x, 4), conj(nu, 2)*conj(b*y, 4)),
                    "full graph change of coordinates")
        vectors.append([el.v[j] for el in (X, Y) for j in (0, 1, 4, 5)])
        Dp = mul(mul(N, D), transpose(M))
        Ep = mul(mul(N, E), transpose(M))
        first = hp*(t0*Ep[1]-Ep[2])/t1
        second = hp*(t1*Dp[1]-Dp[2])/t1
        Up, Vp = mul(M, U), mul(N, V)
        require(conj(first, 2) == first == conj(first, 4), "projection form over K")
        require(conj(first, 1) == second, "conjugate projection form")
        require(first-second == 8*r*(Up[0]*Vp[3]-Up[3]*Vp[0]), "projection trace")
    require(Matrix(vectors).rank() == 8, "eight independent rational forms")


def exterior():
    z = 1000
    g, sigma = Field(aa)-i*bb, 7712-27505*i
    k = aa*aa+bb*bb
    X = -(7712*2*aa*bb+27505*(aa*aa-bb*bb))
    delta = X-s*k
    theta = (1-s)/2*(1+2*s)
    W, eta = theta*theta, 2/(1-s)
    u = lift_generator(X, k)
    f = u*conj(u, 1)/(A*k+c0*hp*z)
    t = u*conj(u, 2)*eta*W/delta
    e, nu, mu, t0, t1, k0, k1, j0, j1 = constants(f, t, eta, 1)
    v = (i*W*eta*u/t-hp*z*conj(u, 3)/(A*conj(f, 2)))/(e*theta*g)
    H = (c0*z*z+i*delta)/(W*g)
    rotation = W*conj(delta, 1)/(z*z)
    require(80 % rotation.den() == 0, "fixed rotation denominator")
    for sign, divisor in ((1, g), (-1, conj(g, 4))):
        quotient = (rotation-sign*i*c0*W)/divisor
        require(80 % quotient.den() == 0, "Gaussian interpolation denominator")
    require(H*conj(H, 1) == 2*c0*sigma-A*conj(g, 4)*conj(g, 4), "Gaussian norm")
    require(H*conj(H, 5) == A*k+3720*z+2*c0*b0, "real norm")
    require(W*i*H-conj(W*i*H, 1) == 2*s*conj(g, 4), "rotated vector")
    U, V = matrix_pair(u, v, f, nu)
    D, E = graph(U, V, t0), graph(U, V, t1)
    require(E[0] == k1*theta*H and E[1] == j1*theta*conj(g, 4), "unit graph")
    require(D[0] == k0*conj(theta, 1)*conj(g, 4)
            and D[1] == j0*conj(theta, 1)*conj(H, 1), "conjugate graph")
    for c in (0, 1):
        h, l = (c+s+r)/u, (c+i+2*T)/v
        M, N = left(h, l, f, nu)
        Up, Vp = mul(M, U), mul(N, V)
        require(Up[0] == Up[3] == Vp[0] == Vp[3] == 2*c, "coincident projections")
        E1, E0 = graph(Up, Vp, t1), graph(Up, Vp, t0)
        require(E1 == mul(mul(N, E), transpose(M)), "base change")
        x = hp/t1*(t0*E1[1]-E1[2])
        y = hp/t1*(t1*E0[1]-E0[2])
        require(x == y and not any(x.v[1:]), "rational quotient, with and without planes")


def interpolation():
    # Verify (9) before any numerical specialization or choice of the cone.
    w, wc, k, z, h, a, b, s, q, u, x = symbols("w wc k z h a b s q u x")
    D, diff = w*a+wc*b, w*a-wc*b
    polynomial = (z*z*q-s*k*diff)**2+31*k*k*D*D-z*z*h*D*D
    scaled = polynomial.subs({w: w*u**2, wc: wc*u**2, k: k*u**2,
                              z: z*u**2, q: q*u**2, h: h*u**4})
    small = expand(scaled).subs(s**2, -31).expand()
    require(small.coeff(u, 8) == 124*a*b*k*k*w*wc, "nonzero lowest term")
    require(all(small.coeff(u, j) == 0 for j in range(8)), "no lower term")
    require(expand(polynomial.subs(q, (D*x+s*k*diff)/z**2)
                   - D**2*(x*x+31*k*k-z*z*h)) == 0, "original conic recovered")


if __name__ == "__main__":
    data = list(rows())
    require(len(data) == 480, "all templates")
    for record in data:
        table(record)
    print("480 templates: both matrix spaces, both signed graphs and rank eight verified")
    exterior()
    print("Exterior E=3 point: both norms, rotation and both projection coincidences verified")
    interpolation()
    print("Gaussian interpolation: both Gaussian ideals, degree-eight term and conic verified")
