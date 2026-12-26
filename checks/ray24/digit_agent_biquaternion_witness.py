"""Construct both quaternion lifts of the unrestricted E=3 conic witness."""

from cypari2 import Pari
from gmpy2 import mpq

from digit_agent_biquaternion import Field, s, r, i, T, A, hp, hm, c0, b0, template
from digit_agent_quaternion_templates import rows, prime
from quaternion_lifts import E3_ORBIT2_A0 as aa, E3_ORBIT2_B0 as bb
from window_gap import require


def lift_generator(X, k):
    pari = Pari()
    pari.allocatemem(128000000, silent=True)
    pari.set_real_precision(1800)
    L = pari("bnfinit(x^4-40*x^2+6724)")
    S = pari("Mod((x-82/x)/2,x^4-40*x^2+6724)")
    R = pari("Mod((x+82/x)/2,x^4-40*x^2+6724)")
    gamma = (1-S)/2*(1+2*S)**2
    I = pari.idealadd(L, 13195*k+(37200+11904*R)*1000, (X-S*k)/gamma)
    P5 = prime(pari, L, 5, [(S, 2), (R, 1)])
    P2 = prime(pari, L, 2, [((S-1)/2, 0)])
    J = pari.idealmul(L, pari.idealpow(L, P5, 56), P2)
    target = pari.idealmul(L, I, J)
    cl, vec = pari.bnfisprincipal(L, target, 1)
    require(not any(cl) and len(vec) == 4, "principal correction")
    w = pari.nfbasistoalg(L, vec)
    require(pari.idealhnf(L, w) == target, "verified generator")
    u = Field(0)
    for j in range(3, -1, -1):
        u = u*(s+r)+Field(mpq(str(pari.polcoef(pari.lift(w), j))))
    return u


def witness():
    z = 1000
    k = aa*aa+bb*bb
    X = -(7712*2*aa*bb+27505*(aa*aa-bb*bb))
    g = Field(aa)-i*bb
    sigma = 7712-27505*i
    V = c0*z*z-12500*k+i*X
    delta = X-s*k
    require(g*g.conj(4) == k and sigma*g*g == V, "Gaussian orientation")
    theta = (1-s)/2*(1+2*s)
    eta = 2/(1-s)
    gamma = eta*theta*theta
    lp, lm = A*k+c0*hp*z, A*k+c0*hm*z
    w = lift_generator(X, k)
    raw = w*w.conj(1)/lp
    t = w*w.conj(2)*gamma/delta
    unit = 50+7*r
    match = None
    for row in rows():
        if row[:5] != (0, 0, 1, 56, 1):
            continue
        f0, f1, t0, t1 = row[5:]
        if Field(t0)+Field(t1)*s != t:
            continue
        f = Field(f0)+Field(f1)*r
        for step in (unit, unit.conj(2)):
            y = Field(1)
            for _ in range(100):
                if raw*y*y == f:
                    match = row, w*y, f
                    break
                y = y*step
    require(match is not None, "unit orbit in table")
    row, u, f = match
    require(u*u.conj(1) == f*lp and u*u.conj(2) == t*delta/gamma, "lift norms")
    a, b = eta/t, -hp/(A*f.conj(2))
    e = i*a+b
    m, eps = -31*a.v[1], b.v[2]
    mu, nu = Field(b.v[0])+a.v[0]*i, Field(m)+eps*T
    d = i*gamma*u/t-hp*z*u.conj(3)/(A*f.conj(2))
    v = d/(e*theta*g)
    ell = 31-4*T*z
    require(d*u.conj(2) == V+ell*k/b0, "orientation")
    require(v == v.conj(3), "descent")
    require(mu*v*v.conj(2) == sigma and nu*v*v.conj(6) == ell, "two norms")
    den, _ = template(row)
    P, Q = (v+v.conj(2))/2, (v-v.conj(2))/(2*T)
    require(den % P.den() == den % Q.den() == 0, "uniform denominator")
    L, R = P+1581*eps*Q/m, 31*mu*Q/m
    require(L*L.conj(4)-51*R*R.conj(4) == 31/m, "B6 reduced norm")
    height = -(eps*(P*P.conj(4)+1581*Q*Q.conj(4))+m*(P*Q.conj(4)+Q*P.conj(4)))/4
    require(height == z, "positive definite norm")
    chi = 2*A*a*f*s/(hm*(b*b+a*a))
    image = (v*v.conj(4))*(u*u.conj(3)).conj(2)
    require(image == chi*(c0*z-Field(mpq(25, 2))*k+4*s*r*X/31), "mixed product")
    require(e*v*u.conj(2)-e.conj(2)*v.conj(2)*u == -8*r*theta.conj(1)*g.conj(4),
            "first graph identity")
    # Make a plane through this lift with all three coordinates nonzero.
    plane = (i+T*(2+3*i))/v
    H = plane.den()
    plane = plane*H
    J, plane_P = 3*H, 2*H
    require(plane*v == i*H+T*(plane_P+i*J), "trace plane")
    ratio = plane*plane.conj(6)/nu
    alpha, beta = ratio.v[0], -ratio.v[7]
    require(alpha and beta and ratio == Field(alpha)+beta*T, "plane parameters")
    eta_l = plane*plane.conj(2)
    z0 = 31*beta/(4*alpha)
    sig0 = eta_l/(alpha*mu)
    require(sig0*sig0.conj(4) == 816*z0*z0-31, "shift is a Gaussian norm")
    Az, Bz = 31*alpha-4*1581*beta*z, 31*beta-4*alpha*z
    require(2*H*J == Bz and H*H+1581*(J*J+plane_P*plane_P) == Az, "two factors and square")
    C = eta_l*sigma/mu
    F = plane*plane.conj(4)*v*v.conj(4)
    require(C+Az == 2*1581*J*(J-i*plane_P), "Gaussian factor")
    require(F+Az == 2*H*(H-i*T*plane_P), "second imaginary factor")
    require(C.v[4]*F.v[3]+Bz*(C.v[0]+F.v[0]) == 0, "mixed plane equation")
    print("E=3 exterior witness, template flags 0,0,1 and correction exponents 56,1")
    print("Exact Gaussian factor, principal generator, both lifts, norms and plane identities verified")
    print("Actual denominators of P,Q:", P.den(), Q.den())


if __name__ == "__main__":
    witness()
