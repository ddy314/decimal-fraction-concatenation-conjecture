"""Certify entire r=24 exponent intervals by six independent short columns.

fpylll and PARI only propose vectors. Acceptance uses exact integer checks.
"""

from argparse import ArgumentParser
from itertools import combinations_with_replacement
from math import factorial
from time import monotonic

from cypari2 import Pari
from fpylll import IntegerMatrix, LLL
from gmpy2 import invert, mpz


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def roots(e):
    # One representative from each pair of opposite decimal roots.
    from first_pair import lift
    two, five = mpz(2)**(2*e), mpz(5)**(2*e)
    u = 1 + 4*lift(2, 2*e, 0, 2, 1, 4)
    v = lift(5, 2*e, 2, 1, 0, 31)
    inv = invert(two, five)
    for sign in (1, -1):
        s = u + two*((sign*v-u)*inv % five)
        require((s*s+31) % (2*two*five) == 0, "wrong quadratic lift")
        require(s % 4 == 1 and s % 5 == (2*sign) % 5, "wrong branch")
        yield s % (two*five)


def square_columns(s, z, pari):
    q, tail = divmod(s, z)
    M, rem = pari.halfgcd(int(z), int(q))
    vectors = []
    for i in range(2):
        a = mpz(int(M[i, 1]))
        b = z*mpz(int(rem[i])) + tail*a
        require((b-s*a) % (z*z) == 0, "invalid reduced vector")
        vectors.append((a, b))
    (a, b), (c, d) = vectors
    require(abs(a*d-b*c) == z*z, "dependent reduced vectors")
    P = []
    for (a, b), (c, d) in combinations_with_replacement(vectors, 2):
        u, r = divmod(4*(b*d+31*a*c), z*z)
        require(r == 0, "nonintegral product")
        P.append((a*c, 4*(a*d+b*c), u))
    return P


def multiply(X, Y):
    cols = list(zip(*Y))
    return [[sum(a*b for a, b in zip(row, col)) for col in cols] for row in X]


def reduce_rows(rows, exact=False):
    # The unimodular change from a truncated matrix need not be optimal.
    shift = 0 if exact else max(0, max(abs(x).bit_length() for row in rows for x in row)-128)
    B = IntegerMatrix.from_matrix([[int(x >> shift) for x in row] for row in rows])
    if shift == 0:
        LLL.reduction(B)
        return [[mpz(v) for v in row] for row in B]
    U = IntegerMatrix.identity(6)
    LLL.reduction(B, U=U)
    return multiply([[mpz(v) for v in row] for row in U], rows)


def short_rows(coeff, digits):
    # Recursively solve one congruence modulo a power of ten.
    if digits <= 70:
        modulus = mpz(10)**digits
        j = next(i for i, c in enumerate(coeff) if c % 2)
        extra = None
        if not coeff[j] % 5:
            extra = next(i for i, c in enumerate(coeff) if c % 5)
            coeff = coeff.copy()
            coeff[j] += 2*coeff[extra]
        inv = invert(coeff[j], modulus)
        rows = [[mpz(i == k) for k in range(6)] for i in range(6)]
        for i in range(6):
            rows[i][j] = modulus if i == j else (-coeff[i]*inv) % modulus
        if extra is not None:
            for row in rows:
                row[extra] += 2*row[j]
        return reduce_rows(rows, exact=True)
    lo = digits//2
    base = mpz(10)**lo
    left = short_rows([c % base for c in coeff], lo)
    top = mpz(10)**(digits-lo)
    new = [(sum(x*c for x, c in zip(row, coeff))//base) % top for row in left]
    right = short_rows(new, digits-lo)
    return reduce_rows(multiply(right, left))


def full_rank(rows):
    p = 1000003
    A = [[int(x % p) for x in row] for row in rows]
    for j in range(6):
        pivot = next((i for i in range(j, 6) if A[i][j]), None)
        if pivot is None:
            return False
        A[j], A[pivot] = A[pivot], A[j]
        for i in range(j+1, 6):
            A[i] = [(x*A[j][j]-y*A[i][j]) % p for x, y in zip(A[i], A[j])]
    return True


def certify(e, pari, verbose=False, *, check_three_sixteenths=False, check_dual=False):
    require(e >= 3, "centre below the ray")
    z = mpz(10)**e
    radius = e
    for s in roots(e):
        P = square_columns(s, z, pari)
        # Check the three products directly at fourth-order precision too.
        Z = z*z
        lift = s + Z*((-((s*s+31)//(2*Z))*invert(s, Z)) % Z)
        require((lift*lift+31) % (Z*Z) == 0, "wrong fourth-order lift")
        require(all((248*a+lift*b-Z*c) % (Z*Z) == 0 for a, b, c in P),
                "failed product congruence")
        coeff = [v[2] % z for v in P] + [(-2639*v[0]) % z for v in P]
        rows = short_rows(coeff, e)
        require(full_rank(rows), "dependent certificate")
        require(all(sum(x*c for x, c in zip(row, coeff)) % z == 0 for row in rows),
                "failed linking congruence")
        norms, witnesses = [], []
        for row in rows:
            A, B = multiply([row[:3], row[3:]], P)
            require((A[2]-2639*B[0]) % z == 0, "failed witness congruence")
            witnesses.append(A+B)
            norms.append(max(max(abs(a)*z, abs(b), abs(c)*z) for a, b, c in (A, B)))
        require(full_rank(witnesses), "dependent image columns")
        if check_three_sixteenths or check_dual:
            # Round the target down, avoiding a sixteenth power of a large integer.
            ceiling = mpz(10)**(35*e//16)
            require(max(norms) <= ceiling, "3/16 target missed by these witnesses")
            if check_dual:
                require(4320*max(norms) < ceiling, "dual exclusion not certified")
            if verbose:
                print("branch", s % 5, "upper exponent for rho",
                      max(norms).num_digits(10)-2*e, "target", 3*e//16, flush=True)
        # Norms have a common denominator z^2. Upper-bound their product by
        # that of the five largest. Every candidate costs <= 2*10^7*10^(5h).
        cost = mpz(factorial(6)*20_000_000)
        for norm in sorted(norms)[1:]:
            cost *= norm
        ratio = z**11 // (cost+1)
        require(ratio >= 1, "no certified interval")
        h = (ratio.num_digits(10)-1)//5
        if mpz(10)**(5*h) > ratio:
            h -= 1
        require(h >= 0 and cost*mpz(10)**(5*h) < z**11, "insufficient margin")
        radius = min(radius, h)
        if verbose:
            print("branch", s % 5, "radius", h, flush=True)
    return e-radius, e+radius


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("centres", type=int, nargs="+")
    parser.add_argument("--three-sixteenths", action="store_true",
                        help="also require the uniform target at each supplied centre")
    parser.add_argument("--dual", action="store_true",
                        help="also exclude every nonzero dual hit up to 720 z^(-3/16)")
    args = parser.parse_args()
    pari = Pari()
    pari.allocatemem(max(256_000_000, 160*max(args.centres)), silent=True)
    for e in args.centres:
        start = monotonic()
        lo, hi = certify(e, pari, True, check_three_sixteenths=args.three_sixteenths,
                         check_dual=args.dual)
        print(e, lo, hi, round(monotonic()-start, 3), flush=True)


if __name__ == "__main__":
    main()
