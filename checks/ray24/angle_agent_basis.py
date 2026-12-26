"""Exact identities and arithmetic for the two angular basis notes.

Run from the repository root with python3 -B checks/ray24/angle_agent_basis.py.
The E=3 example is an integral point outside the real window.
"""

from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd, lcm, prod

from sympy import expand, symbols

from quaternion_lifts import E3_ORBIT2_A0, E3_ORBIT2_B0, gaussian_mul


def require(test, msg):
    if not test:
        raise ArithmeticError(msg)


def exact(a, b):
    q, r = divmod(a, b)
    require(r == 0, "inexact division")
    return q


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def identities():
    r, b, k, X, d, G, m, R, lam, A = symbols("r b k X d G m R lam A")
    H, Y = m*G, d*k+3*G
    residual = X**2-d*k**2-6*G*k+18*H
    mu, q = (r*X+b*Y)/H, (r**2-d*b**2)/(2*H)
    u, J = (r*k+b*X)/G, 6*m-k
    changed = residual.subs({k: k+lam*b, X: X-lam*r})
    require(expand(changed-residual-2*H*lam*(q*lam-mu)) == 0, "conic chord")
    f = 9*b*b+4*u*(3*r+d*u)
    form = k**2*f-(3*k*b-2*X*u)**2-12*G*J*u**2
    require(expand(form+4*u**2*residual) == 0, "opposite norm")
    B = 3*b-A
    congruence = (A-R*u)*(B-R*u)-u*(-3*(r+R*b)+(R**2-d)*u)
    require(expand(congruence-(f-(A-B)**2)/4) == 0, "two signed lifts")
    r1, b1, r2, b2, u1, u2, Z = symbols("r1 b1 r2 b2 u1 u2 Z")
    q1, q2 = [(x**2-d*y**2)/(2*H) for x, y in [(r1, b1), (r2, b2)]]
    e = (r1*r2-d*b1*b2)/H
    mu1, mu2 = [(x*X+y*Z)/H for x, y in [(r1, b1), (r2, b2)]]
    delta = (r1*b2-r2*b1)/H
    require(expand(e**2-4*q1*q2-d*delta**2) == 0, "discriminant")
    norm = q2*mu1**2-e*mu1*mu2+q1*mu2**2
    require(expand(norm-(Z**2-d*X**2)*delta**2/(2*H)) == 0, "dual norm")
    l1, l2 = 3*k*b1-2*X*u1, 3*k*b2-2*X*u2
    D = 12*G*J
    disc = (l1*l1+D*u1*u1)*(l2*l2+D*u2*u2)-(l1*l2+D*u1*u2)**2
    require(expand(disc-9*k**2*D*(u1*b2-u2*b1)**2) == 0, "Gram determinant")


def three_points():
    z, d, S, x, y = symbols("z d S x y", positive=True)

    def chord(t):
        return 9*S*(t-1)**2/(d*t)

    delta_sq = (9*S*(x-1)*(y-1)*(x*y-1)/(x*y))**2/d**3
    require(expand(chord(x)*chord(y)*chord(x*y)-9*S*delta_sq) == 0, "three chords")
    require(128*Fr(256, 10)**3 > 290*9*816, "sheet gap")
    require(2*660 < Fr(319, 1000)*148*28 and 2*1860 < Fr(9, 10)*148*28,
            "sheet height")
    require(Fr(319, 1000)*50+Fr(9, 1000) < 16
            and Fr(319, 1000)*900+Fr(9, 10) < 290, "two boxes")
    for k in product(range(1, 64, 4), repeat=3):
        chords = [9*(a-b)**2*pow(a*b, -1, 64) % 64 for a, b in combinations(k, 2)]
        require(all(n % 16 == 0 for n in chords) and 0 in chords, "dyadic gap")


def constants():
    M = 9*31**2*7*11
    B, W = 4*M**3, 10**20*M
    require(M == 665973 and B < 10**19 and W < 10**26, "modulus")
    require(24*B*W < 10**48 and W > 100*B, "shear lengths")
    require(3**58*(W*B**2)**4 < 10**300, "geometric mean")
    require(18*12 < 225 and 63*62//2 == 1953 and 63*63-1953-2000 == 16,
            "denominator counts")
    require(5**10000 > 10**6989, "power of five")
    E = 2418706
    require(10**(E*8//10000) > 2 and 10**(E*5//10000) > 56*5**5,
            "two collision thresholds")
    require(10**(E*6//10000) > 30*25, "single sign support")
    u, b = Fr(74, 1000), Fr(31, 10)
    require(Fr(549, 100)/75 < u and Fr(549, 100)*Fr(33, 10)/6 < b, "u, b")
    require(b*b+4*2*u*29 < 28 and (10-b)**2 > 28, "opposite size")
    require(2*5*u < 1 and 25+26**2*u**2 < 30, "lift size")
    require(u/20 < Fr(1, 125) and Fr(30, 400) < Fr(8, 25), "mixed signs")
    require(5 not in {a*a % 7 for a in range(7)}
            and 2 not in {a*a % 11 for a in range(11)}, "local norm classes")


def witness():
    z = 1000
    h, d = 25*z//2, 2639*z*z//4-31
    C, S = 744*z*z//5, d+h*h
    H, G, m = C*C//18, h*C//3, C//(6*h)
    a, b0 = E3_ORBIT2_A0, -E3_ORBIT2_B0
    g2, k = (a*a-b0*b0, 2*a*b0), a*a+b0*b0
    T, X = gaussian_mul((7712, -27505), g2)
    Y = d*k+3*G
    require(T == C-h*k and Y*Y-d*X*X == C*C*S, "unbounded witness")
    R = Y*pow(X, -1, H) % H
    require((R*R-d) % (2*H) == 0 and gcd(k, 930) == 1, "witness branch")

    def row(x, y):
        r, b = H*x-R*y, y
        u, mu = exact(r*k+b*X, G), exact(r*X+b*Y, H)
        n, q = -exact(3*r+d*u, m), exact(r*r-d*b*b, 2*H)
        F = 9*b*b-4*m*u*n
        require(k*k*F == (3*k*b-2*X*u)**2+12*G*(6*m-k)*u*u, "F")
        require((F-(3*b-2*R*u)**2) % (4*H*u) == 0, "precision")
        return u, mu, n, q, F

    v, w = row(1, 0), row(0, 1)
    require(det((v[0], w[0]), (v[2], w[2])) == 3*X, "linear determinant")
    q12 = row(1, 1)[3]-v[3]-w[3]
    require(w[3]*v[1]**2-q12*v[1]*w[1]+v[3]*w[1]**2 == 9*S, "dual identity")
    cross = exact(row(1, 1)[4]-v[4]-w[4], 2)
    require(v[4]*w[4]-cross**2 == 108*G*m*m*(6*m-k), "opposite determinant")
    # The progression v+jw is primitive and its consecutive determinants are one.
    rows = [row(1, j) for j in range(-30, 31)]
    costs = []
    for j, data in enumerate(rows, -30):
        _, mu, _, q, _ = data
        cost = gcd(mu, q)
        costs.append(cost)
        e = q12+2*j*w[3]
        multiplier = lcm(Fr(m*mu, q).denominator, Fr(e*mu, q).denominator)
        require(multiplier*cost == abs(q) and 9*S % cost == 0, "denominator")
    for indices in combinations(range(len(rows)), 3):
        bound = 9*S*prod(j-i for i, j in combinations(indices, 2))
        require(bound % prod(costs[i] for i in indices) == 0, "joint divisors")

    # Construct the two prescribed primitive residues, with a unit second row
    # at 3 or first row at 31. The signs of F at infinity play no role here.
    for p in (3, 31):
        modulus = p**2
        y = (2*X*pow(k, -1, p)) % p if p == 3 else p*(2*X*pow(3*k, -1, p) % p)
        scale = gcd(v[0], modulus)
        x = (exact(p-w[0]*y, scale)*pow(v[0]//scale, -1, modulus//scale)
             % (modulus//scale))
        special = row(x, y)
        require(special[0] % modulus == p and special[4] % p**4 != 0
                and special[4] % p**3 == 0, "odd prescribed order")
        require(gcd(x, y, p) == 1, "primitive residue")
        a1, b1 = next((i, j) for i, j in product(range(p), repeat=2)
                      if (x*j-y*i) % p == 1)
        require(row(a1, b1)[4] % p != 0, "complementary unit")


def local_products():
    # Independent split quadratic models also exercise nontrivial content.
    trials = 0
    for p in (3, 5, 13):
        for t, a, b in product(range(4), repeat=3):
            if min(a, b):
                continue
            # q(x,y)=xy and mu=p^t(p^a x+p^b y)
            points = [(1, j) for j in range(2*p+1)]+[(p*j, 1) for j in range(5)]
            costs = [gcd(x*y, p**t*(p**a*x+p**b*y)) for x, y in points]
            for I in combinations(range(len(points)), 4):
                bound = p**(2*t+a+b)*prod(abs(det(points[i], points[j]))
                                          for i, j in combinations(I, 2))
                require(bound % prod(costs[i] for i in I) == 0, "split product")
                trials += 1
    return trials


if __name__ == "__main__":
    identities()
    three_points()
    constants()
    witness()
    print("Angular signs, branch denominators, determinants and margins verified")
    print(f"Joint divisor checks on split models: {local_products()}")
