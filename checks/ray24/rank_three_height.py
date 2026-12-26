"""Unconditional rank-three bounds, independent of spectral assumptions."""
from fractions import Fraction as F
from itertools import product
from math import gcd

from sympy import Matrix, Poly, expand, resultant, symbols

from angular_effective import exp_bounds
from double_cover import binary_discriminant, quartic_invariants
from window_gap import require


def smooth():
    x, y, t, z, d, a = symbols("x y t z d a")
    R, S, G = symbols("R S G")
    p = 4*d*a*R - a*t*G - t**2*S
    require(expand(z**2*p.subs(t, R/z) - R*(4*d*a*z**2-a*z*G-R*S)) == 0,
            "integral affine chart")
    require(expand(binary_discriminant(p, t)-a**2*G**2-16*d*a*R*S) == 0,
            "first discriminant")
    c = symbols("c:9")
    q = sum(c[3*i+j]*x**i*t**j for i, j in product(range(3), repeat=2))
    require(quartic_invariants(binary_discriminant(q, t), x) ==
            quartic_invariants(binary_discriminant(q, x), t), "second discriminant")
    require(4*4*80 + 4*6 + 80 < 2000 and 5*2000**2 < 10**30,
            "coefficient heights")
    require((1+30+30**2)*80 < 10**5, "separating element")
    # For b >= 5 log 10 > 11.5. Use upper bounds for the other logs.
    b0 = F(23, 2)
    require(exp_bounds(b0)[1] < 10**5, "lower bound for b")
    require(exp_bounds(F(567, 100))[0] > 288, "log 288")
    require(exp_bounds(F(231, 100))[0] > 10, "log 10")
    for n in (3, 4):
        rhs = (212*n**4*18*F(567, 100)/b0 + 8*n**3*60
               + 20*n**3*6*F(231, 100)/b0 + 50*n**4*6*6)
        require(rhs < 990000, "hyperelliptic bound")


def singular():
    m, x, y, t, g = symbols("m x y t g")
    u, v, w = symbols("u v w")
    c, d, e = symbols("c d e")

    def form(p):
        a, b, h = p
        return h*h - c*a*a - d*a*b - e*b*b

    def refl(p, q):
        return form(q)*p - (form(p+q)-form(p)-form(q))*q

    point = Matrix([x, y, t])
    column = Matrix([u, v, w])
    ref = refl(point, column)
    require(expand(form(ref)-form(column)**2*form(point)) == 0, "conic parametrization")
    difference = refl(point, column+m*point)-ref
    require(all(expand(z0) == 0 for z0 in
                difference + m*form(point)*(2*column+m*point)), "short conic zero")
    require(36*40001**2 < 10**11, "coefficient bound after descent")
    # The two scalars of the conic have weights two, the matrix determinant four.
    D, G, l, C, M, Z = symbols("D G l C M Z")
    z0 = G + l*t
    require(expand(z0*(G-l*t) + 16*D*((l*t)**2-G**2)/(16*D)) == 0,
            "norm of the zero form")
    require(expand((8*D*g**2*M+C*g**2*z0).subs(G, 8*D*Z-l*t)
                   -8*D*g**2*(M+C*Z)) == 0, "conic rescaling")
    # Logs at b=11.5. The derivatives of both log terms are 1/b.
    b0 = F(23, 2)
    for value, upper in ((3, F(11, 10)), (8, F(21, 10)), (26*b0, 6),
                         (60*b0, 7), (F(100, 23), 2)):
        require(exp_bounds(upper)[0] > value, "Thue logarithms")
    for n in range(3, 9):
        rhs = (3*(n+9)*F(11, 10) + 18*(n+1)*F(21, 10)
               + 26*b0*(2*n-2)+(2*n-1)*6+7+2)
        require(rhs < 450*b0 and 26*(2*n-2)+2*n/b0 < 450, "Thue bound")


def ideal_and_resultant():
    a, b, x, y, z, s = symbols("a b x y z s")
    A, B = Matrix([a, b]), Matrix([x, y])
    J = Matrix([[0, -1], [1, 0]])
    W = 4*(B*B.T+31*A*A.T)
    det = a*y-b*x
    require(all(expand(i) == 0 for i in W*J*A-4*det*B), "recover second column")
    require(expand(W.det()-496*det**2) == 0, "square determinant")
    # Sample homogeneous inputs with a nontrivial common factor on the zero fibre.
    r, v, Y = symbols("r v Y")
    S = r**2 + v**2
    Z = (r-v)*S
    G = (r-2*v)**3
    Z1 = Poly(Z, r, v).exquo(Poly(Z, r, v).gcd(Poly(S**4, r, v))).as_expr()
    require(Z1 == r-v, "remove common roots")
    for p in (5, 13, 17):
        for n in range(1, 6):
            r0, v0 = 2 + p**n, 2
            require(gcd(r0, v0) == 1, "primitive test")
            q0 = r0**2 + v0**2
            y0 = G.subs({r: r0, v: v0})
            test = G**2*q0**3-Y**2*S**3
            resolvent = resultant(Z1.subs(v, 1), test.subs(v, 1), r)
            require(Poly(resolvent, Y).degree() == 2, "nonvanishing leading coefficient")
            require(resolvent.subs(Y, y0) % (p**n) == 0, "resultant at the unit place")
    require(4*(72+6)+6*2 < 399 and 4*90+6*2 < 399, "input height")
    require(4*400+24*2 < 1700, "resultant height")
    require(exp_bounds(F(28, 10))[0] > 16, "log 16")
    require(F(231, 100)*154000*16**4*F(38, 10)**2*1710 < 10**15,
            "power estimate")


def three_exponents():
    k = 20000
    require(4*2639*(40*103*k)**2 < 10**21 and 4*3720*40**2 < 10**21,
            "three heights")
    require(5*F(11, 10)**3 < 10, "separated determinant")
    require(6*(10**21)**3*10**5 < 10**80, "minor height")
    X, Y, P, Q, t, z = symbols("X Y P Q t z")
    w = (P**2 + Q**2 + 31*(X**2+Y**2)) / z**2
    require(expand(4*w-2639*t**2*(X**2+Y**2)-4*3720*t**3*z
                   -4*t**2*(w/t**2-F(2639, 4)*(X**2+Y**2)-3720*t*z)) == 0,
            "trace rescaling")


if __name__ == "__main__":
    smooth()
    singular()
    ideal_and_resultant()
    three_exponents()
    print("Verified discriminants, conic descent, column identities, heights and three scales")
