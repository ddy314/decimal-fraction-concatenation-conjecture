"""Supplement to A2-F13: reconstruct the first pair in each r=24 sign branch."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

from gmpy2 import gcd, invert, mpz
from sympy import isprime

from lattice_scan import write_obstruction_sieve

try:
    from cypari2 import Pari
except ImportError:
    Pari = None


def lift(prime, depth, root, a, b, c):
    """Lift a simple root of a*x^2+b*x+c."""
    precision = 1
    root = mpz(root)
    while precision < depth:
        precision = min(precision * 2, depth)
        modulus = mpz(prime) ** precision
        value = (a * root + b) * root + c
        root = (root - value * invert(2 * a * root + b, modulus)) % modulus
    return root


def starting_roots(exponent):
    """Two roots of -31 modulo 40*z^3. Negation supplies the other signs."""
    two = mpz(2) ** (3 * exponent + 3)
    five = mpz(5) ** (3 * exponent + 1)
    # (1+4u)^2+31 = 8(2u^2+u+4)
    root2 = 1 + 4 * lift(2, 3 * exponent, 0, 2, 1, 4)
    root5 = lift(5, 3 * exponent + 1, 2, 1, 0, 31)
    inverse = invert(two, five)
    for target in (root5, -root5):
        root = root2 + two * ((target - root2) * inverse % five)
        assert (root * root + 31) % (two * five) == 0
        yield root


def first_denominator(quotient, z, pari):
    """Only possible primitive (k, remainder) for |remainder| < 3z, k < 6z."""
    modulus = 60 * z * z
    if pari is None:
        a, b, c, d = modulus, quotient, mpz(0), mpz(1)
    else:
        # The accelerator supplies a basis. Check both memberships and the index.
        matrix, column = pari.halfgcd(int(modulus), int(quotient))
        a, b = (mpz(int(x)) for x in column)
        c, d = mpz(int(matrix[0, 1])), mpz(int(matrix[1, 1]))
        assert a >= 3 * z and b >= 0
        assert (a - c * quotient) % modulus == (b - d * quotient) % modulus == 0
    while b >= 3 * z:
        step, rem = divmod(a, b)
        a, b, c, d = b, rem, d, c - step * d
    assert c * d <= 0 and abs(a * d - b * c) == modulus
    if d < 0:
        d, b = -d, -b
    return d, b


def check_branch(exponent, z, slope, pari, counts):
    quotient, tail = divmod(3 * slope, z)
    k, remainder = first_denominator(quotient, z, pari)
    if not 5 * z < k or 31 * k >= 174 * z:
        return
    numerator, rem = divmod(remainder * z + tail * k, 3)
    assert rem == 0
    square = z * z
    if not 24 * square < 25 * numerator < 25 * square:
        return
    counts["box"] += 1
    if gcd(numerator, 30) != 1 or gcd(k, 310) != 1 or gcd(k, numerator) != 1:
        return

    cube = square * z
    u, rem = divmod(slope * k - numerator, 20 * cube)
    assert rem == 0 and gcd(u, k) == 1
    previous = -invert(u, k) % k
    match = ((25 * z // 2) ** 2 * u - 9 * previous) % k == 0
    polynomial = (
        31 * numerator**2 - 60 * z * numerator * k
        + (1 + 31 * square // 4) * k**2 - 120 * cube * k
        + 17856 * square**2 // 25
    )
    assert polynomial % (40 * cube) == 0 and match == (polynomial == 0)
    word = 120 * cube + 60 * numerator * z - (1 + 31 * square // 2) * k
    if word % 93 or word < 93 * cube or 20 * word >= 1953 * cube:
        return
    counts["window"] += 1
    if match:
        raise RuntimeError(f"Exact solution found at E={exponent}")


def check_block(args):
    low, high, excluded = args
    pari = Pari() if Pari else None
    if pari is not None:
        pari.allocatemem(128_000_000, silent=True)
    counts = Counter()
    z = mpz(10) ** high
    modulus = 20 * z**3
    # r = s + (z^2/8)*(2639/s), with s^2 = -31. Truncate down the block.
    roots = [
        (s, -2639 * s * invert(31, 160 * z) % (160 * z))
        for s in starting_roots(high)
    ]
    for exponent in range(high, low - 1, -1):
        if exponent in excluded:
            counts["norm"] += 1
        else:
            inverse = pow(int(modulus % 31), -1, 31)
            residues = set()
            for root, correction in roots:
                r = (root + z**2 // 8 * correction) % modulus
                assert (r**2 - 2639 * z**2 // 4 + 31) % (2 * modulus) == 0
                for signed in (r, -r):
                    residues.add((int(signed % 4), int(signed % 5)))
                    raw = signed + 30 * z
                    offset = -int(raw % 31) * inverse % 31
                    slope = (raw + offset * modulus) // 31 % modulus
                    assert (31 * slope - raw) % modulus == 0
                    check_branch(exponent, z, slope, pari, counts)
            assert residues == {(1, 2), (1, 3), (3, 2), (3, 3)}
            counts["tested"] += 1
        z //= 10
        modulus //= 1000
        roots = [(s % modulus, c % (160 * z)) for s, c in roots]
    return counts


def verify(first=200010, last=220000, workers=9):
    if not __debug__ or not 9 <= first <= last:
        raise ValueError("Use assertions and an exponent interval starting at 9 or higher")
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "sieve.txt"
        expected = write_obstruction_sieve(first, last, 300000, path)
        excluded = set()
        for line in path.read_text().splitlines():
            exponent, prime = map(int, line.split())
            assert first <= exponent <= last and isprime(prime) and prime % 4 == 3
            residue = (816 * pow(100, exponent, prime**2) - 31) % prime**2
            assert residue and residue % prime == 0
            excluded.add(exponent)
        assert len(excluded) == expected

    blocks = [(a, min(a + 319, last), excluded) for a in range(first, last + 1, 320)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        total = Counter()
        for (low, high, _), result in zip(blocks, pool.map(check_block, blocks), strict=True):
            assert result["norm"] + result["tested"] == high - low + 1
            total.update(result)
            print(low, high, dict(result), flush=True)
    assert total["norm"] == expected and total["tested"] == last - first + 1 - expected
    print(f"E={first}..{last} {dict(total)}, solutions=0")
    return total


if __name__ == "__main__":
    verify()
    verify(220001, 225000)
