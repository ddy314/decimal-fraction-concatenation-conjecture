"""Check the single-row test at both unit places, without a global point."""

from itertools import product
from math import gcd

from first_pair import lift
from gram_elimination import parameters
from window_gap import require


def order(p, x):
    if not x:
        raise ValueError("infinite order")
    e = 0
    while x % p == 0:
        e += 1
        x //= p
    return e


def unit_phase(p, n, u, v, digits):
    modulus = p**digits
    if p == 2:
        s = u*(1+4*int(lift(2, digits, 0, 2, 1, 4)))
        pi = (1+u*s)//2*(1+2*v*s)
    else:
        s = -v*int(lift(5, digits, 2, 1, 0, 31))
        pi = (1+u*s)*(1+2*v*s)*pow(2, -1, modulus)
    require((s*s+31) % modulus == 0 and pi % p, "bad local embedding")
    return s, pow(pi, 4*n, modulus)


def divide(x, y, p, modulus):
    while y % p == 0:
        require(x % p == 0, "nonintegral local quotient")
        x, y = x//p, y//p
    return (x*pow(y, -1, modulus)) % modulus


def point(p, n, t, u, v, k):
    q, L, B, C = parameters(t)
    E = 3*n+t
    z = 10**E
    modulus = p**(E+50)
    s, w = unit_phase(p, n, u, v, E+50)
    f = (2639*z*z//4-31)*k*k+3720*z**3*k-(744*z*z//5)**2
    if p == 2:
        root = lift(2, E+50, 0, 2*k*k, k*k, (k*k-f)//8)
        X = u*k*(1+4*int(root))
    else:
        X = int(lift(5, E+50, s*k % 5, 1, 0, -f))
    require((X*X-f) % modulus == 0 and (X-s*k) % p**E == 0, "lift of X")
    h = L*k+6400*3720*q*q*z
    plus = (z*z*h//(q*q)+6400*(-62*k+2*s*X))*pow(w, -1, modulus) % modulus
    minus = divide(h*h-C, plus, p, modulus)
    values = [order(p, a) for a in (h, plus, C, minus)]
    expected = [6+2*t, 10, 24+4*t, 2+4*t] if p == 2 else [2+2*t, 2, 2+4*t, 4*t]
    require(values == expected, "orders of h and the two signs")
    g = (divide(2*h+plus+minus, 4, p, modulus),
         divide(plus-minus, 4*s, p, modulus),
         divide(2*h-plus-minus, 124, p, modulus))
    l = ((0, 4, 10) if p == 2 else (0, 2, 2))[t]
    require(min(order(p, x) for x in g) == order(p, g[2]) == l,
            "normalizing the Gram triple")
    return g, l


def coefficients(p, n, t, u, v, row, digits):
    modulus = p**digits
    q, L, B, C = parameters(t)
    s, w = unit_phase(p, n, u, v, digits)
    a, b, c = row
    minus = 31*a-c+s*b
    plus = 31*a-c-s*b
    h = 2*(31*a+c)
    inv = pow(w, -1, modulus)
    U = h*L*inv+plus*B*inv**2+divide(minus*L**2, B, p, modulus)
    V = divide(minus*C, B, p, modulus)
    return U % modulus, V, order(p, minus)


def test_row(p, n, t, u, v, k, row, g, success):
    E = 3*n+t
    digits = E+60
    a, b, c = row
    value = sum(x*y for x, y in zip(g, row))
    require((value % p**E == 0) == success, "bad control")
    U, V, w = coefficients(p, n, t, u, v, row, digits)
    d = order(p, V)
    require(d == (14 if p == 2 else 0)+4*t+w, "precision loss")
    modulo = p**(E+order(p, 124))
    s, W = unit_phase(p, n, u, v, digits)
    require((124*value*k-W*(U*k*k-V)) % modulo == 0, "row formula")
    m = E+order(p, 124)-d
    require(m >= (3 if p == 2 else 1), "short local modulus")
    test = U % p**d == 0 and U//p**d % p != 0
    if test:
        test = (k*k-V//p**d*pow(U//p**d, -1, p**m)) % p**m == 0
    require(test == success, "unit square test")
    period = 2**(d-1-min(7+2*t, 10)) if p == 2 else 5**max(0, d-2)
    U2, V2, w2 = coefficients(p, n+period, t, u, v, row, digits)
    require(w2 == w and V == V2 and (U-U2) % p**(d+(3 if p == 2 else 1)) == 0,
            "local period")
    if success:
        e = ((11, 9, 5) if p == 2 else (1, 1, 3))[t]
        D = b*b-4*a*c
        i = order(p, D)
        if p == 2:
            require((i % 2 == 0 and i <= 2*e+2) or i == 2*e+3, "dyadic order")
            require(D//2**i % (8 if i <= 2*e-2 else 4) == 1, "dyadic unit")
        elif i < 2*e:
            require(i % 2 == 0 and D//5**i % 5 in (1, 4), "quintic unit")
    return w


def periods():
    for u, v in product((-1, 1), repeat=2):
        s, w = unit_phase(2, 1, u, v, 20)
        require((s-17*u) % 32 == 0 and order(2, w-1) == (4 if u == v else 5),
                "unit place period")
    for p, period, depth in ((2, 2048, 21), (5, 25, 4)):
        good = []
        for n in range(period):
            U, V, _ = coefficients(p, n, 1, 1, -1, (56, -61, -157), 40)
            require(order(p, V) == depth, "example depth")
            if U % p**depth:
                continue
            mod = 8 if p == 2 else 5
            ratio = U//p**depth * pow(V//p**depth, -1, mod) % mod
            if ratio in ((1,) if p == 2 else (1, 4)):
                good.append(n)
        require(good == ([35, 1059] if p == 2 else list(range(25))), "period")


def checks():
    count = 0
    for n, t, u, v, k in product((14, 41), range(3), (-1, 1), (-1, 1), (1, 9, 13)):
        E = 3*n+t
        data = {p: point(p, n, t, u, v, k) for p in (2, 5)}
        for b in (0, 1, 2, 3, 4, 8, 12, 18, 31, 48):
            # Solve for the last entry of a primitive row over the same k.
            c, m = 0, 1
            for p, (g, l) in data.items():
                modulus = p**(E-l)
                target = divide(-g[0]-b*g[1], g[2], p, modulus)
                c += m*((target-c)*pow(m, -1, modulus) % modulus)
                m *= modulus
            for shift in (0, 1):
                row = (1, b, c+shift)
                require(gcd(gcd(*row[:2]), row[2]) == 1 and (b or row[2] != 31),
                        "non-trace primitive row")
                w = {p: test_row(p, n, t, u, v, k, row, data[p][0], not shift)
                     for p in (2, 5)}
                require(((31-row[2])**2+31*b*b) % (2**w[2]*5**w[5]) == 0,
                        "joint norm bound")
                count += 1
    return count


if __name__ == "__main__":
    periods()
    print(f"Verified both local tests and periods on {checks()} simultaneous row controls")
