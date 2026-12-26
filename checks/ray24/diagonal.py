"""Check the scalar rule and the two transports in a2-ray24-diagonal.md."""

from fractions import Fraction
from itertools import product
from math import gcd, prod

from sympy import Matrix

from dual_returns import centred, decimal_roots
from window_gap import require

A = 2639


def scalar_rows(z, s, eps):
    """Precompute rounded coordinates before imposing any link."""
    require(0 < eps < Fraction(1, 2), "ambiguous rounding")
    inv = pow(s, -1, z**4)
    limit = int(z*z*eps)
    for b in range(-limit, limit+1):
        u = inv*b % z**4
        x = centred(248*u, z**3)
        w = centred(-u, z)
        if abs(x) <= z**3*eps and abs(w) <= z*eps:
            n = (248*u-x)//z**3
            m = (u+w)//z
            yield n, m, (x, b*z, w*z*z)


def hits(z, rows, f, l, modulus):
    d = z//modulus
    return [row for n, m, row in rows
            if n % d == m % d == (f*n-A*l*m) % z == 0]


def by_inversion(z, s, eps, f, l, modulus):
    """Generate (1) directly, then enumerate the inverse transpose exactly."""
    primal = []
    for u, j, i in Matrix.eye(3).tolist():
        a = f*u
        c = l*(A*u + (modulus//(f*l))*j)
        b = (z*z*c-248*a)*pow(s, -1, z**4) % z**4 + z**4*i
        primal.append((z*a, b, z*c))
    primal = Matrix(primal)/z**2
    require(abs(primal.det()) == modulus, "wrong primal determinant")
    basis = z**3*primal.inv().T
    require(all(v.is_Integer for v in basis), "nonintegral dual scaling")
    basis = basis.lll()
    limit = int(z**3*eps)
    caps = [int(limit*sum(map(abs, col))) for col in zip(*basis.inv().tolist())]
    require(prod(2*c+1 for c in caps) < 500_000, "test box too large")
    cols = [tuple(map(int, col)) for col in zip(*basis.tolist())]
    result = set()
    for v in product(*(range(-c, c+1) for c in caps)):
        y = tuple(sum(a*b for a, b in zip(v, col)) for col in cols)
        if max(map(abs, y)) <= limit:
            result.add(y)
    return result


def parameters(e):
    divisors = [2**a*5**b for a, b in product(range(e+1), repeat=2)]
    for modulus, f, l in product(divisors, repeat=3):
        if modulus % (f*l) == 0 and gcd(f, l) == 1:
            yield f, l, modulus


def check_counts():
    boxes = nonzero = 0
    for e in (1, 2):
        z = 10**e
        for root, sign in product(decimal_roots(e), (1, -1)):
            s = sign*root
            for eps in (Fraction(1, 10), Fraction(2, 5)):
                rows = list(scalar_rows(z, s, eps))
                for f, l, modulus in parameters(e):
                    obtained = hits(z, rows, f, l, modulus)
                    expected = by_inversion(z, s, eps, f, l, modulus)
                    require(len(obtained) == len(expected) and set(obtained) == expected,
                            f"scalar mismatch at {(z, s, eps, f, l, modulus)}")
                    boxes += 1
                    nonzero += len(obtained)-1
    require(nonzero > 0, "no nonzero comparison")
    print(f"{boxes} inverse-transpose comparisons, {nonzero} nonzero hits")


def check_transport():
    # Synthetic modular triples. They need not satisfy the real box or the conic.
    count = 0
    for e in range(4, 10):
        z = 10**e
        for shift in range(-min(e//2, e-3), e//2+1):
            t = 10**abs(shift)
            target = 10**(e+shift)
            for root, sign in product(decimal_roots(max(e, e+shift)), (1, -1)):
                s = sign*root
                k = 5*target+1
                last = A*k+14880*target
                middle = (target**2*last-248*k)*pow(s, -1, target**4) % target**4
                require(middle % 8 == 0, "nonintegral X")
                if shift >= 0:
                    f, l, scale = 1, t**2, 1
                else:
                    f, l, scale = t**2, 1, t**4
                a, b, c = scale*k, scale*middle, t**2*last
                require((248*a+s*b-z*z*c) % z**4 == 0, "lost precision")
                require(f*c-A*l*a == 14880*t**3*z, "bad link")
                require(z*z*l//f == target**2, "wrong polynomial argument")
                require(a//f == (scale//f)*k and b//f == (scale//f)*middle
                        and c//l == (scale//f)*last, "wrong reduced triple")
                count += 1
    require((A+1)**2+31*64 < 2650**2 and 14880**2 < 1000*2650**2,
            "height constants")
    require(10**16 > 12*(2*10**7)**2, "area constant")
    print(f"{count} transports, height and area constants verified")


if __name__ == "__main__":
    check_counts()
    check_transport()
