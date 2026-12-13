"""SageMath audit of the marked-line constants and the contact spaces in (6)."""

from sage.all import PolynomialRing, QQ, matrix


def constants():
    y = PolynomialRing(QQ, "y").gen()
    p = 65975 + 372000 * y - 2214144 * y**2
    assert p.discriminant().squarefree_part() == 51
    assert p(-QQ(1) / 6) < 0 < p(0) and p(QQ(1) / 5) > 0 > p(1)
    assert 2214144**2 < 50000 * 10000**2
    assert 595**5 * 10**18 > 100000**6


def audit(m):
    x, y = PolynomialRing(QQ, "x,y").gens()
    j = y**2 * (65975 + 372000 * y - 2214144 * y**2)
    d = x**2 + 31
    monomials = [x**u * y**v for u in range(2*m+1) for v in range(4*m+1-u)]
    basis = [
        d**i * j**(m-i) * x**u * y**v
        for i in range(m+1) for u in range(1 + (i < m)) for v in range(2*i+1-u)
    ]

    # At x = both roots of d, the i-th derivative must vanish modulo j^(m-i).
    # The two generators have relatively prime leading monomials.
    def contacts(g):
        row = []
        for i in range(m):
            derivative = g.derivative(x, i) if i else g
            rem = derivative.reduce([d, j**(m-i)])
            row.extend(rem.monomial_coefficient(x**u * y**v)
                       for u in range(2) for v in range(4*(m-i)))
        return row

    forms = matrix(QQ, [[g.monomial_coefficient(t) for t in monomials] for g in basis])
    jets = matrix(QQ, [contacts(g) for g in monomials])
    assert forms * jets == 0
    assert forms.rank() == len(basis) == len(monomials) - jets.rank() == 2*m*m + m + 1
    print(f"bidegree ({2*m},{4*m}), contact space dimension {len(basis)}")


if __name__ == "__main__":
    constants()
    for degree in range(1, 5):
        audit(degree)
