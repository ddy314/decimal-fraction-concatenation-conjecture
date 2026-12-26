"""Exact checks for integral angular sections and rank-one separation."""

from fractions import Fraction as Q
from math import gcd, isqrt

from sympy import Poly, expand, rem, symbols

from angle_agent_joint import add, reduce_basis
from fourth_root import exact, parameters
from quaternion_lifts import E3_ORBIT2_A0, E3_ORBIT2_B0, gaussian_mul
from window_gap import require


def sections():
    A, P, c, Z, n, t, f, d, s = symbols("A P c Z n t f d s")
    B = (A-d*P)/625
    D = d*c*c+f*f*P
    a = s*s*(P*D-2*A*c*c)
    b = 625*s**4*c**4*A*B
    xq, yq = s*s*A*c*c, -s**3*A*P*f*c*c
    x2 = s*s*d*d*c**4/(4*f*f)
    require(expand(yq*yq-xq*(xq*xq+a*xq+b)) == 0, "twist point")
    require(expand(4*yq*yq*x2-(xq*xq-b)**2) == 0, "twist duplication")
    require(expand(x2*s*s*2500*f*f*A*B/d**2-b) == 0, "twist translation")

    n2, z2 = A*t*t+s*s*P, D*t*t+2*f*c*t*n+s*s*c*c

    def zero(expr):
        return rem(rem(expand(expr), Z*Z-z2, Z), n*n-n2, n) == 0

    H, J = f*t, Z-s*c
    U = s*(H*H*P-J*J)
    V = s*(H*H*P+J*J)-2*H*n*J
    N = n*V+2*H*J*A*t*t
    W = s*c*c*((d*t*t+2*s*s)*Z-2*s*(c*(d*t*t+s*s)+H*n))
    require(zero(N*N-A*t*t*U*U-s*s*P*V*V), "first quadratic section square")
    require(zero(W*W-D*t*t*U*U-2*f*c*t*U*N-s*s*c*c*V*V),
            "second quadratic section square")
    require(zero(U*V.subs(s,-s)-V*U.subs(s,-s)-4*s*Z*c*f*t**3*(2*f*t*A+d*c*n)),
            "real locus of parameter")
    require(zero(U+U.subs(s,-s)-4*s*s*c*Z), "real numerator")
    require(zero(V+V.subs(s,-s)+4*Z*(f*t*n+c*s*s)), "real denominator")
    require(expand(V.subs(Z, 0)+s*d*c*c*t*t-s*z2) == 0, "value over Z=0")
    r = symbols("r")
    nc = -31*(r-1)/(f*t)
    ac = 31*d*(r-1)/(2*f*f*t*t)
    pc = (r-1)*(d*t*t-62*(r-1))/(2*f*f*t*t)
    require(expand(nc**2-ac*t*t+31*pc) == 0, "exceptional direction")
    require(expand((d+f*f*pc)*t*t+2*f*t*nc-31-(d*(r+1)*t*t/2-31*r*r)) == 0,
            "second residue obstruction")
    for p in (13, 29):
        require(pow(-31, (p-1)//2, p) == p-1 and 2639 % p**2 != 0 and
                2639 % p == 0 and gcd(p, 60*496) == 1, "inert primes")

    # Translation vector field, normalized by the covering [2].
    G = D*n*t+f*c*(n*n+A*t*t)
    dt, dn, dz = -2*n*Z, -2*A*t*Z, -2*G
    require(expand(2*n*dn-2*A*t*dt) == 0, "tangency to first quadric")
    require(expand(2*Z*dz-2*D*t*dt-2*f*c*(n*dt+t*dn)) == 0,
            "tangency to second quadric")
    print("Quadratic sections, real locus, inert-prime obstruction and differential checked")


def heights():
    X, Y, a, b, r = symbols("x y a b r")
    F = ((X*X-b*Y*Y)**2, 4*X*Y*(X*X+a*X*Y+b*Y*Y))
    for i, f in enumerate(F):
        require(expand(f.subs(X, r*X)-r**(4-i)*f.subs({a:a/r, b:b/r**2})) == 0,
                "height scaling")
    u, v = X*X+a*X+b, X*X-b
    require(expand((v+u)**2-4*X*X*u-X*X*(a*a-4*b)) == 0, "archimedean resultant")
    require(16*(2+Q(14,4)+2) < 400 and 400*2**4 < 10000,
            "archimedean lower bound")
    dmax = 2639*100+496**2
    require(dmax+2*496*10*58 < 2*10**6 and 3264*2*10**6 < 10**12,
            "point size")
    require(31*(dmax+2*3264*100) < 10**12 and
            775**2*3264*10**4*7 < 10**24 and 31**2*(dmax**2+4*496**2*100*3264)
            < 5*10**24, "height model")
    for j in (1, 2):
        require(2*min(2*j, 3)-2-2*j == 0, "2-adic doubling at the node")
    L = 5500000
    require(2418706*23 > 10*L and Q(27,10)**11 > 10**4 and
            Q(27,10)**12 > 60000, "logarithmic margins")
    # log 10 < 2.31, log 3 > 1, log 2 < .7, log 2/log 10 > .30.
    require(Q(2718,1000)**231 > 10**100 and 2**10 < Q(27,10)**7 and 2**10 > 10**3,
            "log input comparisons")
    require(6*(24*Q(101,100)*L+6*32*Q(231,100)+2) < 150*L,
            "component sum including twist")
    M = isqrt(4*150*L)+1
    require(M < 60000 and 3*M+Q(150*L*12,M-1) < Q(65*L,1000), "lcm")
    require(Q(65*L,1000)+3+Q(L,100) < Q(76*L,1000) and 2*76 < 160,
            "generator multiplication")
    require(Q(L,50)-Q(72*3,6)-Q(L,240)-4 > 1, "generator height")
    require(2*10**8*(2*L)**2+5*L < 2**(L//100), "Pell bound margin")
    require(Q(102,100)+Q(4,25) == 2*Q(59,100) and 14*L < 2**(L//50)
            and Q(4,25)+Q(1,50) == 2*Q(9,100), "index bounds")
    require(6*Q(1,40) < 1 and 72*3 < L*(Q(1,25)-Q(1,40)) and
            10**10 < 2**(L//100) and 10**13 < 2**(L//100), "arc margins")
    require(Q(3,10)*3*L-6 > Q(59,100)*L and
            Q(3,10)*Q(3,4)*L-6 > Q(9,100)*L, "2-adic separation")
    xu, xl = Q(1), Q(9999,10000)
    yl, yu = Q(1,2000), Q(1,500)
    mu_lo = (Q(1488,125)/Q(549,100)-1)*xl-Q(2*139,25)/Q(539,100)*yu
    mu_hi = (Q(1488,125)/Q(539,100)-1)*xu
    require(Q(115,100) < mu_lo and mu_hi < Q(123,100), "chosen arc mu")
    require(Q(1,250) < Q(5,3)*Q(539,100)*yl and Q(5,3)*Q(549,100)*yu < Q(1,50),
            "chosen arc c")
    require(3264-625*mu_hi**2 > 2000 and mu_lo**2-1 > Q(1,4) and
            496**4-4*496**2*3264*Q(1,50)**2 > 10**10, "chosen arc factors")
    require((775**2*2000*Q(1,250)**4*Q(1,4))**2*31**2*10**10 > 1, "arc discriminant")
    print("Duplication, local heights, component counts and size margins checked")


def ord2(n):
    require(n != 0, "finite valuation expected")
    return (n & -n).bit_length()-1


def contacts():
    # Exact integer checks in the 2-adic neighbourhood of the formal limit.
    f, modulus = 496, 2**160
    for e in (16, 30, 61, 101):
        t = 10**e//2
        S = 3264*t*t-31
        for k in range(1, 16, 2):
            for u in range(1, 16, 2):
                n = (2-93*u)*pow(k,-1,16) % 16
                c = 125*u
                h, C = 25*t, 2976*t*t//5
                X2 = S*k*k-(C-h*k)**2
                mu2 = (6*S*u+(C//h-k)*n)**2*pow(X2,-1,modulus) % modulus
                P = (n*n+h*h*mu2)*pow(S,-1,modulus) % modulus
                B, A, D = P-mu2, 3264*P-625*mu2, 2639*c*c+f*f*P
                a, b = -31*(P*D-2*A*c*c), 775**2*c**4*A*B
                require((B*k*k-12*u*(k*n+93*u)) % 16 == 0 and
                        ord2(B) == 3 and a%2 and ord2(b) == 3, "parity coset")
                W2 = D*t*t+2*f*c*t*n-31*c*c
                G = D*n*t+f*c*(n*n+A*t*t)
                require(ord2(A*(W2+31*c*c)) == e+4 and ord2(G) == 4,
                        "contact slope")
                require(ord2((A*A*W2*W2-b)**2)-ord2(4*A*A*W2*G*G) == -10,
                        "doubled point")
    print("Two-adic contact orders checked at four depths")


def witness():
    # The E=3 witness lies outside the real window. Check only identities
    # that do not use real bounds or large exponent inequalities.
    t, f, h = 500, 496, 12500
    C = parameters(2*t)[2]
    a, b = E3_ORBIT2_A0, -E3_ORBIT2_B0
    M, N, k, U, W = 7712, -27505, a*a+b*b, a*a-b*b, 2*a*b
    real, X = gaussian_mul((M, N), (U, W))
    require(real == C-h*k, "Gaussian example")
    p0 = 6*h*pow(W,-1,abs(U)) % abs(U)
    e1, e2 = reduce_basis((U,-W), (p0,exact(6*h-p0*W,U)))
    checked = 0
    for i in range(-5, 6):
        for j in range(-5, 6):
            if gcd(i,j) != 1:
                continue
            p, q = add(e1, i, e2, j)
            P, u = p*p+q*q, exact(p*W+q*U,6*h)
            c, mu, n = 125*u, exact(p*M+q*N,h), p*N-q*M
            Z = exact(125*(p*U-q*W+k*mu),6)
            A, B, D = 3264*P-625*mu**2, P-mu**2, 2639*c*c+f*f*P
            require(n*n == A*t*t-31*P and Z*Z == D*t*t+2*f*c*t*n-31*c*c,
                    "squares")
            require(mu*X == 6*(3264*t*t-31)*u+(C//h-k)*n, "angular relation")
            for prime in (13,29):
                require((A*B)%prime != 0, "anisotropic form")
            checked += 1
    print(f"Checked {checked} primitive directions at the integral E=3 witness")


def fixed_field():
    a, b, d, j, f, g, X, Y, k, t, x, y = symbols("a b d j f g X Y k t x y")
    H = a*d-b*b
    xx, yy = j*j-H-2*j*b, 2*j*a
    require(expand(a*xx**2+2*b*xx*yy+d*yy**2-a*(j*j+H)**2) == 0,
            "orthogonal parametrization")
    require(expand((j*j-H)**2+H*(2*j)**2-(j*j+H)**2) == 0, "two branch points")
    c, n, z = g*k*y, (X*x-Y*y)/k, f*t*x+g*X*y
    require(expand(z*z-4*f*c*t*n-(f*t*x-g*X*y)**2-4*f*t*g*Y*y*y) == 0,
            "opposite-sign form")
    require(119**2 > Q(744,5)*(Q(744,5)-Q(539,100)*Q(25,2)), "distinct quadratics")
    det_max = 3264*31*450**2
    require(det_max < 3*10**10 and 4*det_max < 3*200000**2, "fixed determinant")
    L = 5500000
    require(Q(27,10)**12 > 200*448 and 140*448*12 < 10**6 and
            3*10**5*10**6*3 < 10**12, "regulator")
    require(Q(27,10)**16 > L and 210*16*1000 < L and L**10 > 1000*det_max,
            "length")
    require(15*(10**13+10)+10**13+100 < 10**15, "resultant height")
    require(Q(9,100)*(100*15-1) > 7+2*(Q(231,100)*16+15), "larger sieve gap")
    require(6*(Q(71,61)-1) > Q(4,5) and
            2*(8+6*(10**12*L+4)) < L**5, "simultaneous count")
    print("Fixed-field parametrization and all-exponent isolation estimates checked")


def height_divisors():
    # Work on the Gaussian witness reduced away from the support of
    # the resultants. Here c also has degree one on the affine chart.
    a, b = E3_ORBIT2_A0, -E3_ORBIT2_B0
    t, f, h = 500, 496, 12500
    U, W, k = a*a-b*b, 2*a*b, a*a+b*b
    M, N = 7712, -27505
    r = symbols("r")
    for prime in (1009, 1013, 1019, 1021):
        pol = lambda q: Poly(q, r, modulus=prime)
        P = pol(r*r+1)
        c = pol((W*r+U)*125*pow(6*h, -1, prime))
        mu = pol((M*r+N)*pow(h, -1, prime))
        n = pol(N*r-M)
        Z = 125*(pol(U*r-W)+k*mu)*pow(6, -1, prime)
        A, B, D = 3264*P-625*mu**2, P-mu**2, 2639*c*c+f*f*P
        aa, bb = -31*(P*D-2*A*c*c), 775**2*A*c**4*B
        delta = D**2-4*f*f*c*c*A
        support = A*B*P*delta*Z*c
        if support.degree() != 12 or not support.is_sqf:
            continue
        require((n*n-A*t*t+31*P).is_zero and
                (Z*Z-D*t*t-2*f*c*t*n+31*c*c).is_zero, "finite witness")
        one = pol(1)
        for X, factors in ((A*Z*Z, [A**2,one,one,one]),
                           (-31*A*c*c, [A**2*c**4*P**2,c**8,one,one])):
            Y = one
            h0 = 4
            for divisor in factors:
                X, Y = (X*X-bb*Y*Y)**2, 4*X*Y*(X*X+aa*X*Y+bb*Y*Y)
                require(max(X.degree(), Y.degree()+4) == 4*h0, "no common root at infinity")
                require(X.gcd(Y) == divisor.monic(), "exact horizontal divisor")
                X, Y = X.exquo(divisor), Y.exquo(divisor)
                h0 = 4*h0-divisor.degree()
        print(f"Both four-step height divisor tables checked at {prime}")
        return
    raise ArithmeticError("no smooth reduction")


if __name__ == "__main__":
    sections()
    heights()
    contacts()
    fixed_field()
    witness()
    height_divisors()
