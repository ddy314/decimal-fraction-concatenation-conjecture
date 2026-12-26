"""Angular quartics, their splitting test, and the uniform split estimate."""

from fractions import Fraction as Fr
from math import gcd, isqrt

from sympy import Poly, expand, symbols

from fourth_root import branches, exact, gauss, parameters
from quaternion_lifts import E3_ORBIT2_A0, E3_ORBIT2_B0, gaussian_mul
from window_gap import require

F = 496
A0 = 2639


def data(p, q, u, mu):
    P = p*p+q*q
    A, c = 3264*P-625*mu*mu, 125*u
    return P, A, c, A0*c*c+F*F*P


def forms(a, b, p, q, mu):
    k = a*a+b*b
    U, W = a*a-b*b, 2*a*b
    I, R = p*W+q*U, p*U-q*W
    J = (p*p+q*q)*k+mu*R
    return k, I, R, J


def quartic(a, b, p, q, u, mu):
    """Return the primitive-in-P equation after cancelling p^2+q^2."""
    P, _, c, _ = data(p, q, u, mu)
    k, I, R, J = forms(a, b, p, q, mu)
    value = ((25*c)**2*((P+mu**2)*k*k+2*mu*k*R)
             - 50*c*F*J*I+(F*F*P-3264*c*c)*I*I)
    return value, -1116*3125**2*u**4


def split(p, q, u, mu):
    """Square test in Q(sqrt(A)) with rational certificates r,s."""
    P, A, c, D = data(p, q, u, mu)
    require(P and c and A > 0 and isqrt(A)**2 != A and mu*mu != P, "domain")
    norm = D*D-4*F*F*c*c*A
    if norm < 0 or isqrt(norm)**2 != norm:
        return None
    for h in {isqrt(norm), -isqrt(norm)}:
        square = 2*(D+h)
        t = isqrt(square)
        if t*t == square and t:
            r, s = Fr(t, 2), Fr(2*F*c, t)
            require(r*r+A*s*s == D and r*s == F*c, "square certificate")
            return r, s
    return None


def algebra():
    a, b, p, q, u, mu, v = symbols("a b p q u mu v")
    k, I, R, J = forms(a, b, p, q, mu)
    P, A, c, D = data(p, q, u, mu)
    left, right = quartic(a, b, p, q, u, mu)
    require(expand(R*R+I*I-P*k*k) == 0, "angular norm")
    require(expand(P*left-(25*c*J-F*P*I)**2+c*c*A*I*I) == 0, "cancellation")
    require(expand(P*right+31*18750**2*u**4*P) == 0, "target")
    require(expand((mu*q+v*p)**2-(P+mu*p-v*q)*(P-mu*p+v*q)
                   - P*(mu*mu+v*v-P)) == 0, "quadratic discriminant")
    require(expand(P*((25*c)**2*(mu*mu-P)+F**2*P**2+2*F*P*c*v+c*c*A)
                   - P**2*(D+2*F*c*v)) == 0, "square criterion")
    require(expand(J*J+I*I*(mu*mu-P)-P*(R+mu*k)**2) == 0, "third square")
    r, s, t, n = symbols("r s t n")
    require(expand((r*r+A*s*s)*t*t+2*r*s*t*n-31*c*c
                   - (r*t+s*n)**2-31*(s*s*P-c*c)-s*s*(A*t*t-31*P-n*n))
            == 0, "split identity")


def factor_checks():
    a, b = symbols("a b")
    cases = [(3750, 9625, 496, 10000), (17, 4, 1, 2), (1, 1, 1, 0)]
    counts = [0, 0]
    for p, q, u, mu in cases:
        value, _ = quartic(a, b, p, q, u, mu)
        degrees = sorted(f.total_degree() for f, m in Poly(value, a, b).factor_list()[1]
                         for _ in range(m))
        certificate = split(p, q, u, mu)
        require(degrees == ([2, 2] if certificate else [4]), "factorization")
        counts[bool(certificate)] += 1
    require(min(counts), "missing factorization case")
    require(split(*cases[0]) == (Fr(125*496*52), Fr(124, 13)), "split example")


def witness():
    z = 1000
    d, h, C, H, G, _ = parameters(z)
    a, b = E3_ORBIT2_A0, -E3_ORBIT2_B0
    sigma = 7712, -27505
    k, g2 = a*a+b*b, (a*a-b*b, 2*a*b)
    T, X = gaussian_mul(sigma, g2)
    require(T == C-h*k and gcd(k, h) == 1, "global conic point")
    R0, = [r for r in branches(3) if (r*X-d*k-3*G) % H == 0]
    for r, b1 in gauss(R0, d, H):
        x, y = sigma
        U, W = g2
        p = exact((-k*y+h*W)*r+(C*x-d*U)*b1, H)
        q = exact((k*x+h*U)*r+(C*y+d*W)*b1, H)
        mu = exact(x*p+y*q, h)
        u = exact(W*p+U*q, 6*h)
        k1, I, R, J = forms(a, b, p, q, mu)
        P, A, c, D = data(p, q, u, mu)
        left, right = quartic(a, b, p, q, u, mu)
        require(k1 == k and left == right and exact(I, 75*u) == z, "quartic")
        n = exact(25*c*J-F*P*I, 18750*u*u)
        require(n == y*p-x*q and n*n == A*(z//2)**2-31*P, "Pell recovery")
        require(gaussian_mul((p, q), (h*mu, n)) == (P*x, P*y), "sigma recovery")
        Z = 125*exact(R+mu*k, 6)
        require(Z == 375*b1 and Z*Z == D*(z//2)**2+F*c*z*n-31*c*c,
                "second square")


def margins():
    require(125*549 < 10*7500 and 100*A0+F*F < 715**2, "D")
    require(62*(715**2+100*3264) < 52*10**6, "linear factor")
    require(F*F-2*F*10*10 > 10**5, "norm in small A")
    require(2*715*52*10**6+31*715**2 < 10**5*10**6, "small A")
    require(2*715*52*10**5+31*715**2 < 10**10, "large A")


if __name__ == "__main__":
    margins()
    algebra()
    factor_checks()
    witness()
    print("Quartic identities, both factorization types, split constants and witness verified")
