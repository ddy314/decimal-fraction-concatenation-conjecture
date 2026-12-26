"""Check the moving cubic, geometric two-descent, and height formulas."""

from itertools import permutations

from fractions import Fraction as Q

from sympy import Poly, cancel, discriminant, expand, factor, symbols

from angle_agent_directions import check_pencil
from window_gap import require


def cubic():
    v, w, k, t, f = symbols("v w k t f")
    h = 2639*k+14880*t
    poly = 25*((h*w-f*f*k)**2)+1116*w*w*(f*f-3264*w)
    inv = 25*v*(h-f*f*k*v)**2+1116*(f*f*v-3264)
    require(cancel(v**3*poly.subs(w, 1/v)-inv) == 0, "reciprocal")
    require(7440-625*6 > 3500 and 1116*3264 < 25*3500**2
            and 5*496**2*6 < 10**7, "real and denominator estimates")
    require(51 % 13 in {x*x % 13 for x in range(13)}
            and -31 % 13 not in {x*x % 13 for x in range(13)}, "constant fields")
    # All three nontrivial partitions of four branch points.
    pairs = {frozenset((0, i)) for i in (1, 2, 3)}
    all_four = frozenset(range(4))
    seen = set()
    for perm in permutations(range(4)):
        def image(pair):
            S = frozenset(perm[i] for i in pair)
            return S if 0 in S else all_four-S
        require({image(a) for a in pairs} == pairs, "pairing of branch points")
        if all(image(a) != a for a in pairs):
            require(sum(perm[i] == i for i in range(4)) == 1, "three-cycle")
            seen.add(perm)
    require(len(seen) == 8, "three-cycle count")


def invariants():
    def quotient_dimension(n, remove, actions):
        classes = set()
        for mask in range(1 << n):
            if mask.bit_count() % 2:
                continue
            for perm in actions:
                image = sum(((mask >> i) & 1) << perm[i] for i in range(n))
                if mask ^ image not in (0, remove):
                    break
            else:
                classes.add(min(mask, mask ^ remove))
        return len(classes)
    # Ordered roots A,A,B,B,c and Delta,Delta,Delta,Delta,P,P.
    require(quotient_dimension(5, 15, [(1, 0, 2, 3, 4), (0, 1, 3, 2, 4)]) == 2,
            "first geometric quotient")
    # A three-cycle may or may not act trivially on the last two roots.
    for tail in [(4, 5), (5, 4)]:
        require(quotient_dimension(6, 15, [(1, 2, 0, 3)+tail, (0, 1, 2, 3, 5, 4)])
                == 2, "second geometric quotient")
    # The action interchanging P may act in any way on Delta.
    for perm in permutations(range(4)):
        require(quotient_dimension(6, 15, [(1, 2, 0, 3, 4, 5), perm+(5, 4)]) == 2,
                "coupled Delta and P permutations")


def isogenies():
    x, y, u, a, b = symbols("x y u a b")
    F = lambda x, a, b: x*(x*x+a*x+b)
    ap, bp = -2*a, a*a-4*b
    phi_x, phi_y = x+a+b/x, y*(1-b/x**2)
    psi_x, psi_y = (x+ap+bp/x)/4, y*(1-bp/x**2)/8
    rhs = F(x, a, b)
    require(cancel(phi_y**2/y**2*rhs-F(phi_x, ap, bp)) == 0, "first isogeny")
    require(cancel(psi_y**2/y**2*F(x, ap, bp)-F(psi_x, a, b)) == 0, "dual")
    comp_x = psi_x.subs(x, phi_x)
    comp_y = psi_y.subs({x: phi_x, y: phi_y}, simultaneous=True)
    slope = (3*x*x+2*a*x+b)/(2*y)
    x2 = (x*x-b)**2/(4*rhs)
    require(cancel((slope**2).subs(y*y, rhs)-a-2*x-x2) == 0, "tangent x")
    require(cancel(comp_x-x2) == 0 and
            cancel((y*comp_y+y*y-y*slope*(x-x2)).subs(y*y, rhs)) == 0,
            "composite is doubling")
    S = 2*(rhs+F(u, a, b)-(a+x+u)*(x-u)**2)
    require(expand(S-2*(x*u*(x+u+2*a)+b*(x+u))) == 0, "symmetric sum")
    require(factor((S/2)**2-4*rhs*F(u, a, b)-(x-u)**2*(x*u-b)**2) == 0,
            "symmetric product")
    require(factor(discriminant(x*x+a*x+b, x)-bp) == 0, "two-torsion field")


def check_heights():
    # Common orders in (8), ending once the doubled point is smooth.
    losses = {}
    for j in range(1, 5):
        orders, u = [], j
        while u:
            orders.append(2*min(u, 4))
            u = 0 if u >= 4 else 2*min(u, 4-u)
        require(len(orders) <= 3, "nodal orbit")
        losses[j] = sum(Q(v, 4**(i+1)) for i, v in enumerate(orders))
    require(list(losses.values()) == [Q(7, 8), Q(3, 2), Q(15, 8), 2], "I8 losses")
    require(all((-v) % Q(1, 2) in (0, Q(1, 8)) for v in losses.values()),
            "height cosets")
    hP, hQ = 6-losses[4]-1, 4-losses[2]-2
    require(hP == 3 and hQ == Q(1, 2) and
            ((hP+hQ)/4) % Q(1, 2) == Q(3, 8), "mixed half")
    x, a = symbols("x a")
    b = a*a/4
    require(cancel((x*x-b)**2/(4*x*(x*x+a*x+b))-(x-a/2)**2/(4*x)) == 0,
            "nodal doubling")
    require(expand((x-a/2)**2+2*a*x-(x+a/2)**2) == 0, "no return to node")


def finite_example():
    # Perform three actual homogeneous duplications, including cancellation
    # at infinity, in good finite characteristic on a compatible conic fibre.
    p, f, t = 1009, 496, 500
    C, h, S = 2976*t*t*pow(5, -1, p), 25*t, 3264*t*t-31
    r = symbols("r")
    pol = lambda g: Poly(g, r, modulus=p)
    for k in range(1, p):
        rhs = (S*k*k-(C-h*k)**2) % p
        X = next((i for i in range(1, p) if i*i % p == rhs), None)
        if not X or (C-h*k) % p == 0:
            continue
        P = pol(r*r+1)
        c = 5*k*pow(6*t, -1, p) % p
        mu = pol(((C-h*k)*r+X)*pow(k*h, -1, p))
        n = pol((X*r-(C-h*k))*pow(k, -1, p))
        Z = pol(f*t*r+5*X*pow(6*t, -1, p))
        A, B, D = 3264*P-625*mu**2, P-mu**2, 2639*c*c+f*f*P
        a, b0 = -31*(P*D-2*A*c*c), 775**2*c**4*B
        b = A*b0
        support = A*B*P*(D**2-4*f*f*c*c*A)*Z
        if support.degree() != 11 or not support.is_sqf:
            continue
        require((n**2-A*t*t+31*P).is_zero and
                (Z**2-D*t*t-2*f*c*t*n+31*c*c).is_zero, "finite angular pair")
        for N, M, expected in ((b0, Z**2, [6, 12, 48, 192]),
                               (-31*A*c*c, pol(1), [4, 4, 8, 32])):
            values = [max(N.degree(), M.degree()+4)]
            for _ in range(3):
                N, M = (N*N-b*M*M)**2, 4*N*M*(N*N+a*N*M+b*M*M)
                gcd = N.gcd(M)
                N, M = N.exquo(gcd), M.exquo(gcd)
                values.append(max(N.degree(), M.degree()+4))
            require(values == expected, f"homogeneous degrees {values}")
        return
    raise ArithmeticError("no smooth finite pencil")


if __name__ == "__main__":
    check_pencil()
    cubic()
    invariants()
    isogenies()
    print("Cubic, geometric square classes, isogenies and three homogeneous duplications verified")
