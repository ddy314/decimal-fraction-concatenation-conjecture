"""Finite all-exponent line test for the 480 quaternion templates."""

from argparse import ArgumentParser
from itertools import combinations, product
from math import gcd

from digit_agent_quaternion_templates import rows
from window_gap import require

PREC = 36
MOD = 5**PREC
WORK = 5**300
TWO = 2**48
LOW, HIGH = 806235, 2**33
PAIRS = list(combinations(range(4), 2))


def lines(bound):
    space = range(-bound, bound+1)
    for a, b, c, d, e in product(space, repeat=5):
        if a < 0 or a == 0 and b*e != c*d:
            continue
        if a:
            f, rem = divmod(b*e-c*d, a)
            if rem or abs(f) > bound:
                continue
            end = [f]
        else:
            end = space
        for f in end:
            vec = (a, b, c, d, e, f)
            if gcd(*vec) == 1 and next(i for i in vec if i) > 0:
                yield vec


def unit_root(p, h, prec):
    start, s = (2, 1) if p == 2 else (1, 2)
    for i in range(start, prec+1):
        step = p**(i-(p == 2))
        s = next(y for j in range(p) if ((y := s+j*step)**2+31) % p**(i+1) == 0)
    sign = 2*h-1
    if p == 2:
        if ((1+sign*s)//2) % 2 == 0:
            s = -s
    elif (1+2*sign*s) % 5 == 0:
        s = -s
    require((s*s+31) % p**prec == 0, "bad root")
    return s


def constants(row, s, modulus):
    r, h2, h5, _, _, f, fr, t, ts = row
    e2, e5 = 2*h2-1, 2*h5-1
    # Write the first row as A0*c - (F+r*G)*T*b, before the r conjugate.
    x0 = -128*s*(int(t*8)+int(ts*8)*s)//8
    eta16 = 1-e2*s if r != 1 else 16*(1+2*e5*s)
    F = int(f*2639)*eta16
    G = int(fr*2639)*eta16
    # NB r=(2E)%3. For E=2 mod 3 one has r=1 and gamma=pi_5*pi^(2n).
    return x0 % modulus, F % modulus, G % modulus


def coefficients(row, s, modulus):
    A, F, G = constants(row, s, modulus)
    x = (A, -A*s, 0, 0)
    y = (0, 0, A, -A*s)
    u = (-F, -F*s, 51*G, 51*G*s)
    v = (-G, -G*s, F, F*s)
    return [tuple(entry % modulus for entry in triple) for triple in zip(*[
        (y[i]*x[j]-y[j]*x[i], y[i]*u[j]-y[j]*u[i]+v[i]*x[j]-v[j]*x[i],
         v[i]*u[j]-v[j]*u[i]) for i, j in PAIRS])]


def dot(x, y):
    return x[0]*y[0]+x[1]*y[1]+x[2]*y[2]+x[3]*y[3]+x[4]*y[4]+x[5]*y[5]


def roots5(a, b, c):
    """All roots mod 5^36 of a*T^2+b*T+c = 0 mod 5^72 for primitive triples."""
    if a % 5 == 0:
        if b % 5 == 0:
            return ()
        t = -c*pow(b, -1, 5) % 5
        for m in (25, 625, 5**8, 5**16, 5**32, MOD):
            t = (t-((a*t+b)*t+c)*pow(2*a*t+b, -1, m)) % m
        return (t,)
    D = (b*b-4*a*c) % (MOD*MOD)
    if not D:
        return ((-b*pow(2*a, -1, MOD)) % MOD,)
    factor = 1
    while D % 25 == 0:
        D //= 25
        factor *= 5
    if D % 5 not in (1, 4):
        return ()
    t = 1 if D % 5 == 1 else 2
    for m in (25, 625, 5**8, 5**16, 5**32, MOD):
        t = (t-(t*t-D)*pow(2*t, -1, m)) % m
    u = pow(2*a, -1, MOD)
    return ((-b+t*factor)*u % MOD, (-b-t*factor)*u % MOD)


def exponent_recovery(omega):
    order = 1 if omega % 5 == 1 else 2
    require(pow(omega, order, 5) == 1 and pow(omega, order, 25) != 1, "order modulo 25")
    blocks = []
    for h in range(0, PREC-1, 5):
        end = h+5
        step = order*5**h if h else 1
        mod = 5**(end+1)
        size = 5**(end-h)*(order if h == 0 else 1)
        table = {pow(omega, j*step, mod): (j*step, pow(omega, -j*step, MOD))
                 for j in range(size)}
        require(len(table) == size, "log block")
        blocks.append((mod, table))
    require(order*5**(PREC-1) > HIGH, "exponent uniqueness")

    def recover(target):
        n = 0
        for mod, table in blocks:
            item = table.get(target % mod)
            if item is None:
                return -1
            power, inverse = item
            n += power
            target = target*inverse % MOD
        require(target == 1, "log reversal")
        return n
    return recover


def audit(bound):
    require(1 <= bound <= 1000, "height outside the certified range")
    # log(2)<0.7, log(10)<2.31
    require(154000*16*17**2*(2003+462) < 300*HIGH, "exponent bound")
    vectors = list(lines(bound))
    allrows = list(rows())
    require(len(allrows) == 480, "template table")
    tested = 0
    for h2, h5 in product(range(2), repeat=2):
        s2, s5 = unit_root(2, h2, 64), unit_root(5, h5, 302)
        pi = ((1+(2*h2-1)*s5)*pow(2, -1, MOD))*(1+2*(2*h5-1)*s5)
        require(pi % 5, "unit orientation")
        omega = pi*pi % MOD
        lookup = exponent_recovery(omega)
        for row in allrows:
            if row[1:3] != (h2, h5):
                continue
            C2, B2, A2 = coefficients(row, s2, TWO)
            C5, B5, A5 = coefficients(row, s5, WORK)
            for vec in vectors:
                # A root forces a square discriminant. Keep uncertain cases.
                D = (dot(B2, vec)**2-4*dot(A2, vec)*dot(C2, vec)) % TWO
                if D:
                    e = (D & -D).bit_length()-1
                    if e % 2 or (e <= 45 and D >> e & 7 != 1):
                        continue
                a, b, c = dot(A5, vec) % WORK, dot(B5, vec) % WORK, dot(C5, vec) % WORK
                require((a or b or c) and (a % 5**225 or b % 5**225 or c % 5**225),
                        "more than 224 common factors of 5")
                while not (a % 5 or b % 5 or c % 5):
                    a, b, c = a//5, b//5, c//5
                tested += 1
                for root in roots5(a, b, c):
                    n = lookup(root)
                    if LOW <= n <= HIGH:
                        raise ArithmeticError(f"surviving exponent {row} {vec} {n}")
    print(f"Pluecker height <= {bound}: {len(vectors)} lines, {len(allrows)} templates")
    print(f"{len(vectors)*len(allrows)} pairs, {tested} after the dyadic test, no survivors")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--height", type=int, default=4)
    audit(parser.parse_args().height)
