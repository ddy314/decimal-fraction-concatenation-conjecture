"""Rational checks for the imaginary quadratic first-square estimate."""

from fractions import Fraction as F
from math import factorial


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def exp_bounds(x):
    parts = [F(x)**i/factorial(i) for i in range(81)]
    lo = sum(parts)
    return lo, lo+parts[-1]*F(x, 81)/(1-F(x, 82))


def constants():
    lo5, hi5 = F(1609, 1000), F(161, 100)
    lo10, hi10 = F(23, 10), F(231, 100)
    for low, value, high in [(lo5, 5, hi5), (lo10, 10, hi10)]:
        require(exp_bounds(low)[1] < value < exp_bounds(high)[0], "local logs")
    require(exp_bounds(5)[1] < 200 and exp_bounds(F(3, 5))[0] > hi5, "logs")
    require(exp_bounds(13)[0] > 400000, "threshold")
    require(16*3264*31 < 200**4 and 3264 < 200**2, "support errors")
    require(2/lo5 < 2 and 8**2+200**2*hi10**2 < 500**2, "unit and vector")
    require(2*5**2 < (8*lo10)**2 and (8*hi10)**2 < 3*11**2, "area")
    require(30*4*2**4 < 290*lo5**4 and 290*11 == 3190, "logarithms")
    require(5*hi5 < 14 and 3190*14**2 < 198*4000, "final comparison")


def order(x, p):
    n = 0
    require(x != 0, "zero valuation input")
    while x % p == 0:
        n += 1
        x //= p
    return n


def test_orders():
    hits = 0
    # n^2+B=A*t^2, with independent contents at the two decimal primes.
    for p in (2, 5):
        for E in (10, 11, 12, 27):
            for a in range(5):
                for b in range(5):
                    n, t, A = p**b*7, 10**E//2, 3*p**a
                    B = A*t*t-n*n
                    expected = 2*E+a-2*b-4*(p == 2)
                    require(order(B, p) == 2*b, "content")
                    # Lift the root near n. Keep more than twice the required precision.
                    target = 5*E+40
                    root = 7
                    value = -B//p**(2*b)
                    modulus = p**target
                    for _ in range(10):
                        diff = (root*root-value)//(2 if p == 2 else 1)
                        deriv = root if p == 2 else 2*root
                        root = (root-diff*pow(deriv, -1, modulus)) % modulus
                    omega = root*p**b
                    require((omega*omega+B) % modulus == 0, "local lift")
                    require(order(n-omega, p)-order(2*omega, p) == expected, "high")
                    require(order(n+omega, p) == order(2*omega, p), "low")
                    hits += 1
    return hits


if __name__ == "__main__":
    constants()
    print(f"Imaginary quadratic constants and {test_orders()} local orders verified")
