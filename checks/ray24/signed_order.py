"""Test the signed torsion criterion on two genus-two zero fibres."""

from math import gcd
import sympy as sp

u = sp.symbols("u")
P = 65975 * u**2 + 372000 * u - 2214144
line = 65975 * u + 372000
A3 = (line**2 - 7) / (2 * 2214144)
J = u * A3 - line


def points(poly, p):
    """Point counts on v^2=poly over degree one and two, including infinity."""
    coeffs = [int(c) % p for c in poly.all_coeffs()]
    leg = [0 if not i else 1 if pow(i, (p-1)//2, p) == 1 else -1 for i in range(p)]
    nonsquare = leg.index(-1)
    # In F_{p^2}, chi(v) = chi_p(N(v)). Both leading coefficients are squares.
    n1 = n2 = 2
    for x in range(p):
        for y in range(p):
            a = b = 0
            for c in coeffs:
                a, b = (x*a + nonsquare*y*b + c) % p, (y*a + x*b) % p
            if y == 0:
                assert b == 0
                n1 += 1 + leg[a]
            n2 += 1 + leg[(a*a - nonsquare*b*b) % p]
    return n1, n2


def order_bound(f):
    """Gcd of point counts on the twist of the Jacobian by -31."""
    poly = sp.Poly(f, u, domain=sp.QQ)
    poly = sp.Poly(poly.monic().as_expr(), u, domain=sp.QQ)
    g = 0
    for p in sp.primerange(7, 48):
        if p == 31 or any(int(c.q) % p == 0 for c in poly.all_coeffs()):
            continue
        fp = sp.Poly.from_list(
            [int(c.p)*pow(int(c.q), -1, p) % p for c in poly.all_coeffs()],
            gens=u, modulus=p,
        )
        if not fp.is_sqf:
            continue
        n1, n2 = points(fp, p)
        assert (n1*n1+n2) % 2 == 0
        card = (n1*n1+n2)//2 - p
        g = gcd(g, card)
        print(f"  p={p:2d}, N1={n1:2d}, N2={n2:4d}, #Jac={card:4d}, gcd={g}")
    assert g > 0
    return g


def principal(f, multiple):
    """Is multiple times the difference of the two infinity points principal?"""
    if multiple <= 2:
        return False
    poly = sp.Poly(f, u, domain=sp.QQ).monic()
    assert poly.degree() == 6 and poly.is_sqf
    # sqrt(f) = u^3 * sum_i root[i] / u^i, with leading coefficient 1.
    root = [sp.S.One]
    coeffs = poly.all_coeffs()
    for i in range(1, 2*multiple):
        value = coeffs[i] if i <= 6 else 0
        root.append((value - sum(root[j]*root[i-j] for j in range(1, i))) / 2)
    matrix = sp.Matrix([[root[3+i+j] for j in range(multiple-2)]
                        for i in range(1, multiple)])
    return matrix.rank() < multiple-2


if __name__ == "__main__":
    f3 = sp.expand(A3 * (u**2 * A3 - 2*P))
    assert sp.expand(f3 - J**2 + 7) == 0
    f0 = (u**2-30)*(u**2*(u**2-30)-P/3100)
    for f, expected, multiples in ((f3, 6, [3, 6]), (f0, 2, [])):
        bound = order_bound(f)
        assert bound == expected
        assert [n for n in sp.divisors(bound) if principal(f, 2*n)] == multiples
    print("Signed classes verified: exact order three and infinite order")
