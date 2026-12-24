"""Exact algebra for the one- and two-line weight bounds in a2-ray24.md."""

from sympy import Matrix, Poly, Rational, expand, symbols

z, k, X = symbols("z k X")
a = Rational(2639, 4)
b = 3720
c = Rational(744, 5) ** 2
G = a*k**2 + b*k*z - c*z**2
F = z**2*G - 31*k**2
Fk, Fz = F.diff(k), F.diff(z)
assert expand(Poly(F, k).discriminant()) == expand(
    4*c*z**4*(816*z**2 - 31)
)
assert expand(k*Fk + z*Fz - 4*F) == 62*k**2
assert Poly(G, k, z).gcd(Poly(G.diff(k), k, z)).total_degree() == 0

# A log form of weight <= 0 gives Fk*T - 62*k^2*Q = L*F modulo X.
# The 12 columns correspond to T (degree <= 2), Q and L (degree <= 1).
linear = [1, z, k]
quadratic = linear + [z**2, z*k, k**2]
cols = [Poly(f*h, k, z) for f, terms in
        [(Fk, quadratic), (-62*k**2, linear), (-F, linear)] for h in terms]
support = sorted(set().union(*(p.monoms() for p in cols)))
M = Matrix([[p.coeff_monomial(m) for p in cols] for m in support])
assert M.rank() == M.cols == 12

# Pull back the marked differentials for x = X/k and y = z/k.
# The entries of each row are its numerators on D and D0, respectively.
def numerators(A, B):
    def pair(op):
        return A*op(B) - B*op(A)
    return [pair(lambda f: 2*X*f.diff(k) + Fk*f.diff(X)),
            pair(lambda f: 2*X*z*f.diff(z) + z*Fz*f.diff(X))]


def on_surface(f):
    return Poly(f, X, domain="QQ[k,z]").rem(Poly(X**2-F, X, domain="QQ[k,z]")).as_expr()


det = Matrix([numerators(k, X), numerators(k, z)]).det()
P1 = k*(X**2 + 31*k**2)
P2 = z*k*G
H = k*G
assert on_surface(H*det - 2*(2*X)*P1*P2) == 0
assert on_surface(P1 - z**2*H) == 0
assert P2 == z*H
print("Conic discriminant, log-form rank 12 and sharp joint coefficient 2 passed")
