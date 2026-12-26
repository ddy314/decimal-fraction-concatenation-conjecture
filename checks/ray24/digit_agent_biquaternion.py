"""Exact arithmetic for the simultaneous B377 and B6 lifts."""

from itertools import product
from math import lcm

from gmpy2 import mpq
from sympy import Matrix, expand, symbols

from digit_agent_quaternion_templates import rows
from window_gap import require


class Field:
    """Power basis in s, r, i indexed by subsets of three generators."""

    squares = (1, -31, 51, -1581, -1, 31, -51, 1581)

    def __init__(self, x):
        if isinstance(x, (list, tuple)):
            self.v = tuple(x)
        elif isinstance(x, Field):
            self.v = x.v
        else:
            self.v = (mpq(x),)+(mpq(0),)*7

    def __eq__(self, other):
        return self.v == Field(other).v

    def __neg__(self):
        return Field([-x for x in self.v])

    def __add__(self, other):
        return Field([x+y for x, y in zip(self.v, Field(other).v)])

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-Field(other))

    def __rsub__(self, other):
        return -self+other

    def __mul__(self, other):
        v = [mpq(0)]*8
        for i, x in enumerate(self.v):
            if x:
                for j, y in enumerate(Field(other).v):
                    if y:
                        v[i ^ j] += self.squares[i & j]*x*y
        return Field(v)

    __rmul__ = __mul__

    def conj(self, mask):
        return Field([-x if (i & mask).bit_count() % 2 else x for i, x in enumerate(self.v)])

    def inv(self):
        y, p = Field(1), self
        for bit in (1, 2, 4):
            q = p.conj(bit)
            y = y*q
            p = p*q
        require(p.v[0] and not any(p.v[1:]), "norm for inversion")
        return Field([x/p.v[0] for x in y.v])

    def __truediv__(self, other):
        return self*Field(other).inv()

    def __rtruediv__(self, other):
        return self.inv()*other

    def size(self):
        return sum(abs(x)*w for x, w in zip(self.v, (1, 6, 8, 40, 1, 6, 8, 40)))

    def den(self):
        return lcm(*(int(x.denominator) for x in self.v))


def base(j):
    return Field([mpq(k == j) for k in range(8)])


s, r, i = base(1), base(2), base(4)
T, b0 = s*r/i, s/i
A, c0, hp = Field(mpq(2639, 4)), Field(mpq(744, 5)), Field(mpq(25, 2))+4*r
hm = hp.conj(2)


def template(row):
    residue, h2, h5, _, _, f0, f1, t0, t1 = row
    j = (2*residue) % 3
    pi2 = (1+(2*h2-1)*s)/2
    pi5 = 1+2*(2*h5-1)*s
    eta = pi2.inv() if j != 2 else pi5
    q = 10**j
    f, t = Field(f0)+Field(f1)*r, Field(t0)+Field(t1)*s
    a, b = eta/t, -q*hp/(A*f.conj(2))
    alpha, beta = a.v[:2]
    lam, eps = b.v[0], b.v[2]
    m = -31*beta
    e, mu, nu = i*a+b, Field(lam)+i*alpha, Field(m)+eps*T
    require(e != 0 and mu != 0 and m and eps < 0, "nonzero coefficients and signs")
    require(a*a.conj(1)+b*b.conj(2) == 0, "norm compatibility")
    require(i*a*e.conj(3) == b.conj(2)*e and b*e.conj(3) == i*a.conj(1)*e, "descent to L'")
    require(e*e.conj(2) == 2*i*a*mu and s*e*e.conj(6) == 2*a*nu, "two normalizations")
    require(e*e.conj(1) == 2*b*mu, "second ruling ratio")
    require(m*m-1581*eps*eps == -31*(lam*lam+alpha*alpha), "norm completion")
    require(nu*nu.conj(2) == -31*mu*mu.conj(4), "field norm")
    chi = 2*A*a*f*s/(hm*(b*b+a*a))
    require(chi.conj(3) == chi, "imaginary quadratic factor")
    require(chi*chi.conj(2)*mu*mu.conj(4) == 31*A*f*f.conj(2), "norm of chi")
    ivals = [i*a/e, b/e, eta/(e*t), eta/(e*t*b0)]
    den = 6324*lcm(*(x.den() for x in ivals))
    ju = -A*f*eta/(2*s*t)
    rho = e.conj(2)/e
    rho1 = e.conj(1)*f.conj(2)/(e.conj(3)*f)
    require(rho1/rho == hp/hm, "distinct graph slopes")
    for slope, partner in ((rho, rho1), (rho1, rho)):
        require(slope*slope.conj(2) == 1, "tau inverts slope")
        require(slope.conj(4)*nu.conj(2) == slope*nu, "iota preserves graph")
        require(slope.conj(1)*partner*f == f.conj(2), "sigma exchanges graphs")
    constants = [Field(den), a, b, e, mu, nu, f, t, ju, rho, nu.conj(2)/nu,
                 31*mu/nu.conj(2), -i*s, chi, Field(m), Field(eps),
                 31*mu/m, Field(1581*eps/m), Field(m)/mu]
    constants += [x.inv() for x in constants]
    common = lcm(6324, den, *(x.den() for x in constants))
    require(common <= 10**2000 and all(x.size() < 10**2000 for x in constants), "uniform bound")
    return den, common


def formulas():
    # The products (3) with b^2=31 and i^2=-1.
    require(hp*hm == -A and b0*b0 == 31 and T*T == 1581, "constant products")
    # The polynomial differences have separate degrees <= 4, 2, 2.
    # This grid proves the identities by interpolation in characteristic zero.
    for zz, kk, xx in product(range(5), range(3), range(3)):
        gauss = c0*zz*zz-Field(mpq(25, 2))*zz*kk
        V = gauss+i*xx
        ell = 31-4*T*zz
        ellp = 31+4*T*zz
        delta = xx-s*kk
        lp, lm = A*kk+c0*hp*zz, A*kk+c0*hm*zz
        num = V+ell*kk/b0
        require(i*delta-hp*zz*lm/A == num, "direction of ell")
        rem = V*V.conj(4)-(816*zz*zz-31)*kk*kk
        require(num*(V+ellp*kk/b0) == 2*V*i*delta+rem, "first product with remainder")
        require(num*(V.conj(4)-ell*kk/b0) == -2*ell*kk*i*delta/b0+rem, "second product with remainder")
        right = 2*A*s*kk*(c0*zz-Field(mpq(25, 2))*kk+4*s*r*xx/31)/hm
        require(delta*lp+hp*hp*delta.conj(1)*lm/A == right, "third projection")
    # Traceless matrix identities used to construct the form on two planes.
    a, b, x, y, t, h = symbols("a b x y t h")
    R = Matrix([[-b*a, -b*b], [a*a, a*b]])
    S = Matrix([[-y*x, -y*y], [x*x, x*y]])
    form = -S[1, 0]*R[0, 1]-(t+h)*R[0, 0]*S[0, 0]-t*h*S[0, 1]*R[1, 0]
    require(expand(form-(x*b-t*y*a)*(x*b-h*y*a)) == 0, "two graphs")


if __name__ == "__main__":
    formulas()
    values = [template(row) for row in rows()]
    require(len(values) == 480, "all templates")
    print("480 templates: descent, both norms, nondegeneracy and both orientations verified")
    print("Largest denominator bound:", max(den for den, _ in values))
    print("Largest simultaneous clearing factor has", max(len(str(n)) for _, n in values), "digits")
