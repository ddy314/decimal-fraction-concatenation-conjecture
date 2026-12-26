"""Exact checks for proofs/a2-ray24-digit-transport-crt.md."""

from fractions import Fraction as F
from math import gcd, prod

from sympy import factorint, sqrt_mod

from fourth_root import branches, parameters
from quaternion_lifts import E3_ORBIT2_A0, E3_ORBIT2_B0, gaussian_mul
from window_gap import require


def margins():
    A, c = F(2639, 4), F(744, 5)
    require(659 < A-F(31, 1000**2) < A < 660, "coefficient interval")
    require(18060000 < c*c*(816-F(31, 1000**2)) < c*c*816 < 18070000,
            "norm interval")
    require(F("24.3")**2*135**2*(18070000+660*135**2) < 18060000**2,
            "lower digit margin")
    require(F("25.8")**2*130**2*(18060000+659*130**2) > 18070000**2,
            "upper digit margin")
    vhi = F(18070000, 24*130)
    require(vhi**2 < 2*18060000 and 660*135**2 < 18060000, "central stop")
    require((24000*130)**2*659 > 18070000, "next denominator beyond the stop")
    require(659*F("5.39")+1860 > 5400 and F("24.3")*5400/135**2 > 7,
            "digit separation")
    require((F(3, 4)+F(3, 4)**3/6)**2 > F(660*135**2, 18060000),
            "hyperbolic angle")
    require(F(25, 408)**2*1581 == F(625*31, 3264), "second CRT root")


def square_divisors(factors):
    values = [1]
    for p, e in factors.items():
        values = [x*p**i for x in values for i in range(e//2+1)]
    return values


def roots(e):
    z = 10**e
    d, h, c, H, _, _ = parameters(z)
    S = d+h*h
    require(gcd(c, S) == gcd(d, c*S) == gcd(S, 408) == 1, "coprime factors")
    initial = [int(r) for r in sqrt_mod(d, c*c, all_roots=True)
               if (r-z) % 31 == 0 and ((r*r-d)//(c*c)) % 2]
    require(len(initial) == 8, "initial CRT choices")
    for R in branches(e):
        require(sum((r-R) % H == 0 for r in initial) == 2, "two lifts on each branch")
    factors = factorint(S)
    count = 0
    for g in square_divisors(factors):
        t = S//g**2
        raw = [0] if t == 1 else sqrt_mod(-1581, t, all_roots=True)
        residues = {int(x)*25*pow(408, -1, t) % t for x in raw}
        require(residues == ({0} if t == 1 else set(sqrt_mod(d, t, all_roots=True))),
                "fixed discriminant root")
        count += len(residues)*len(initial)
        for a in initial:
            for b in residues:
                R = a+c*c*((b-a)*pow(c*c, -1, t) % t)
                M = c*c*t
                require((R*R-d) % (2*M) == M, "joint root parity")
    expected = (0 if any(p % 4 == 3 and k % 2 for p, k in factors.items())
                else 8*prod(k+1 for p, k in factors.items() if p % 4 == 1))
    require(count == expected, "number of product roots")
    return count


def conic_witness():
    z = 1000
    d, h, c, _, _, _ = parameters(z)
    S = d+h*h
    a, b = E3_ORBIT2_A0, -E3_ORBIT2_B0
    k = a*a+b*b
    T, X = gaussian_mul((7712, -27505), (a*a-b*b, 2*a*b))
    Y = d*k+h*c
    g = gcd(X, Y)
    require(T == c-h*k and Y**2-d*X**2 == c*c*S and S % g**2 == 0, "conic witness")
    M = c*c*(S//g**2)
    R = (Y//g)*pow(X//g, -1, M) % M
    require((R*R-d) % (2*M) == M and (R-z) % 31 == 0, "witness product congruence")


def central_stop(num, den, multiplier, limit):
    """Return the last convergent with multiplier*q*q < limit and its next digit."""
    p0, q0, p, q = 0, 1, 1, 0
    while den:
        u, new = divmod(num, den)
        if multiplier*(q0+u*q)**2 >= limit:
            return p, q, q0, u
        p0, q0, p, q = p, q, p0+u*p, q0+u*q
        num, den = den, new
    raise AssertionError("stopping threshold too large")


def convergent_data(num, den, target):
    p0, q0, p, q = 0, 1, 1, 0
    while den:
        u, new = divmod(num, den)
        if q == target:
            return p, q0, u
        p0, q0, p, q = p, q, p0+u*p, q0+u*q
        num, den = den, new
    raise AssertionError("expected a nonterminal convergent")


def model(e):
    # A model norm pair tests the continued fraction step. Its modulus
    # is defined by the norm, without imposing the original C^2 S.
    z = 10**e
    d = parameters(z)[0]
    x = 133*z*z+1
    y = 5400*z**3+1
    while gcd(y, x*d) != 1:
        y += 2
    M = y*y-d*x*x
    require(M > 0 and M % 8 == 0, "model modulus")
    R = -y*pow(x, -1, M) % M
    X, Y = x, y
    for n in range(1, e+1):
        N = 4*(M//4)**n
        require(gcd(X, Y) == 1 and X % 2 == Y % 2 == 1 and Y*Y-d*X*X == N, "power")
        Q = -Y*pow(X, -1, N) % N
        require((Q*Q-d) % (2*N) == N and (Q-R) % (M//2) == 0, "nested root")
        a, prev, digit = convergent_data(Q, N, X)
        require(N*a-Q*X == Y and prev == Y % X, "upper convergent")
        Qinv = pow(Q, -1, N)
        b, prev_inv, digit_inv = convergent_data(Qinv, N, Y)
        require(N*b-Qinv*Y == X and prev_inv == -d*X % Y, "inverse convergent")
        require(digit_inv == digit, "inverse digit")
        require(digit == Y//X-(d*X+Y-1)//Y, "exact partial quotient")
        require(digit*X*Y < N < (digit+2)*X*Y, "complete quotient")
        if n == 1:
            require(24*z < digit < 26*z, "model digit window")
            require(central_stop(Q, N, d, N) == (a, X, prev, digit), "forward stop")
            require(central_stop(Qinv, N, 1, 2*N) == (b, Y, prev_inv, digit), "inverse stop")
        X, Y = (X*y+x*Y)//2, (Y*y+d*X*x)//2


if __name__ == "__main__":
    margins()
    count = sum(roots(e) for e in range(3, 17))
    conic_witness()
    for e in (3, 4, 7, 10, 13, 17, 25):
        model(e)
    print(f"CRT margins, {count} product roots and the unrestricted conic witness verified")
    print("79 nested model powers, exact continued fraction digits and denominators verified")
