"""Check the block construction and the exceptional-polynomial test for ray 24."""

from itertools import chain, combinations

from cypari2 import Pari
from gmpy2 import mpz
from sympy import Matrix, Poly, Symbol, ZZ

from window_gap import require, roots

T = Symbol("T")
N = 90
R = 24


def polyval(v, base):
    a = 0
    for c in reversed(v):
        a = a * base + c
    return a


def digits(value, base, n=N):
    """Balanced digits of value modulo base^(4n) with a specified shape mod 3."""
    require(base % 3 == 1 and n % 3 == 0, "bad radix or degree")
    carry = value
    out = []
    for i in range(4 * n):
        u = carry % base
        v = u + base * ((int(i in (2 * n // 3, 7 * n // 3)) - u) % 3)
        if 2 * v >= 3 * base:
            v -= 3 * base
        carry = (carry - v) // base
        out.append(v)
    require((value - polyval(out, base)) % base**(4*n) == 0, "wrong residue")
    require(2 * max(map(abs, out)) <= 3 * base, "unbalanced digits")
    return out


def gaps(f, r):
    n = len(f) // 4
    d = 2*n - r
    for j in chain(range(n-r, n), range(3*n-r, 4*n)):
        yield [f[j-i] if i <= j else 0 for i in range(d)]


def triple(p, f, r):
    """Return p, L, H, checking the two gaps as actual polynomial identities."""
    n = len(f) // 4
    require(len(p) == 2*n - r, "bad polynomial length")
    P = Poly.from_list(list(reversed(p)), T, domain=ZZ)
    F = Poly.from_list(list(reversed(f)), T, domain=ZZ)
    H = (P*F).rem(Poly(T**(4*n), T, domain=ZZ))
    L = H.rem(Poly(T**n, T, domain=ZZ))
    require(L.degree() < n-r and H.degree() < 3*n-r, "nonzero gap")
    return P, L, H


def minor(columns):
    a, b, c = columns
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) + a[1]*(b[2]*c[0]-b[0]*c[2])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def common_factor(cols, n, base):
    at_base = Matrix([[p.eval(base) for p in col] for col in cols])
    lower = 3 - at_base.to_DM().rank()
    divisor = Poly(T**(5*n), T, domain=ZZ)
    g = None
    for selected in combinations(cols, 3):
        v = minor(selected).exquo(divisor)
        if not v.is_zero:
            g = v if g is None else g.gcd(v)
            if g.degree() == lower:
                break
    require(g is not None, "no nonzero polynomial minor")
    require(g.degree() >= lower, "lost a forced factor")
    return g.monic()


def check_shape():
    for r in range(R, N // 3):
        d = 2*N - r
        f = [int(i in (60, 210)) for i in range(4*N)]
        m = list(gaps(f, r))
        j = N // 3 - r
        free = {h+i for h in (0, 30, 150) for i in range(j)}
        require(all(sum(v) == 1 for v in m), "not a coordinate row")
        require(sorted(v.index(1) for v in m) == sorted(set(range(d))-free),
                "wrong pivot blocks")
        cols = [triple([int(i == h) for i in range(d)], f, r)
                for h in (0, 30, 150)]
        require(abs(int(minor(cols).LC())) == 1 and
                minor(cols).monic() == Poly(T**(5*N), T).monic(), "bad determinant")
    base = mpz(10)**600
    require(18**9 * (4*156)**69 < base**3, "volume margin")
    require(400 * (1112+4*156*(6+60)) * 10**(3*89) < 10**300, "box margin")
    print("six gap patterns, primitive determinant and both uniform margins verified")


def check_radix():
    base = mpz(10)**600
    q = base**(4*N)
    for rem in (0, 89):
        z = 10**rem * base**N
        for root in roots(2*600*N):
            for s in (root, -root):
                F = (248 - 2639*z*z) * pow(s, -1, q) % q
                f = digits(F, base)
                require([i for i, v in enumerate(f) if v % 3] == [60, 210]
                        and f[60] % 3 == f[210] % 3 == 1, "wrong mod-3 lift")
                require((s*polyval(f, base)-(248-2639*z*z)) % q == 0, "bad slope")
                require((60*z**3*(s*F-248)) % q == 0, "bad constant term")
    print("all sign choices at both extreme remainders verified")


def check_examples():
    """Exercise the polynomial test at small radix by checking the box directly."""
    pari = Pari()
    pari.allocatemem(200_000_000, silent=True)
    base = 10
    z = base**N
    s = int(next(roots(2*N)))
    k = 543*z//100 + 1
    x = s*k % (z*z) - 133*z*z
    actual = (248-2639*z*z) * pow(s, -1, z**4) % z**4
    artificial = -8*x * pow(k-60*z**3, -1, z**4) % z**4
    require((actual-artificial) % z**2 == 0 and (actual-artificial) % z**4 != 0,
            "bad control slope")
    for F, expected in ((actual, 0), (artificial, 1), (0, 2)):
        f = digits(F, base)
        rows = list(gaps(f, R))
        M = pari.matrix(len(rows), 2*N-R, list(chain.from_iterable(rows)))
        vectors = []
        cols = []
        for v in M.matkerint():
            p = list(map(int, v))
            triple_p = triple(p, f, R)
            P, L, H = (int(a.eval(base)) for a in triple_p)
            require((F*P-H) % z**4 == (F*P-L) % z == 0, "specialization error")
            size = 1112*z*z*abs(P) + 60*z**3*abs(L) + 6*z*abs(H)
            if 400*size < z**4:
                vectors.append(p)
                cols.append(triple_p)
                if F == artificial:
                    require(8*x*P - 60*z**3*L + k*H == 0, "lost control plane")
        require(len(cols) >= 13 and Matrix(vectors).to_DM().rank() == len(cols),
                "insufficient independent short vectors")
        g = common_factor(cols, N, base)
        require(g == Poly((T-base)**expected, T).monic(), "wrong common factor")
        print(f"small radix, {len(cols)} independent columns, gcd = {g.as_expr()}")


if __name__ == "__main__":
    check_shape()
    check_radix()
    check_examples()
