"""Check interval coverage and the stronger partial-precision claim in integers.

The table stores endpoints. The generators in research/ray24 regenerate them from the
actual lattice witnesses. This check alone does not certify the individual rows.
"""

from fractions import Fraction
from pathlib import Path

from sympy import Matrix, expand, symbols


def symbolic_checks():
    a, b, c, d, s, Z = symbols("a b c d s Z")

    def prod(x, y, u, v):
        return [x*u, 4*(x*v+y*u), 4*(y*v+31*x*u)/Z]

    P = Matrix([prod(a, b, a, b), prod(a, b, c, d), prod(c, d, c, d)])
    assert expand(Z*P.det() - 16*(a*d-b*c)**3) == 0
    k, V, U = prod(a, b, c, d)
    assert expand(248*k+s*V-Z*U+4*(b-s*a)*(d-s*c)-4*a*c*(s*s+31)) == 0
    z, t, k, V, U = symbols("z t k V U")
    for r, powers, scalar in [(t, (0, 0, 2, 2, 2, 4), (0, 2)),
                              (1/t, (6, 6, 4, 4, 4, 2), (6, 4))]:
        data = [x*t**p for x, p in zip([k, V, U]*2, powers)]
        for offset, exponent in zip([0, 3], scalar):
            i, j, h = data[offset:offset+3]
            assert expand(248*i+s*j-z*z*h-t**exponent*(248*k+s*V-r*r*z*z*U)) == 0
        assert expand(data[2]-2639*data[3]-t**powers[2]*(U-2639*k)) == 0
        assert r*t**powers[2] == t**3
        assert all((r**a * t**p).as_powers_dict().get(t, 0) <= 5
                   for a, p in zip([1, 2, 1]*2, powers))
    assert 400*max(6, 8*139, 2639*6+14880) < 20_000_000
    # Integer rounding in (11) only depends on e mod 5000.
    assert 720*20_000_000 < 10**11 and 80*11 < 2_037_713
    for e in range(2_037_713, 2_037_713+5000):
        nxt = (102*e)//100
        assert nxt-nxt//100 <= e+e//100
    assert 5100-51 <= 5000+50


def dual_constants():
    # The mixed determinant identity and the derivative modulo z.
    a, b, c, d, p, q, r, s, Z = symbols("a b c d p q r s Z")
    def form(x, y):
        return p*x*x + q*x*y + r*y*y

    grad = (2*p*a+q*b)*c + (q*a+2*r*b)*d
    assert expand(grad**2 - 4*form(a,b)*form(c,d) - (q*q-4*p*r)*(a*d-b*c)**2) == 0
    assert expand(form(s*a+Z*c,s*b+Z*d) - s*s*form(a,b)
                  - s*Z*grad - Z**2*form(c,d)) == 0
    assert 16*31 == 496
    # K = 20000 t^(3/2) <= z^(1/50) throughout a target window.
    assert 20_000 < 10**(2_037_713//200)
    assert Fraction(1, 50) - Fraction(3, 200) == Fraction(1, 200)
    assert Fraction(3, 16) - Fraction(2, 50) > Fraction(1, 10)
    assert 2*384*100 < 10**(2_037_713//10)
    assert 384*100 > 6*10 and Fraction(1, 4) > Fraction(3, 16)
    assert 24 < 10**4 and 16 < 10**2
    assert Fraction(1, 4) + Fraction(1, 50) + Fraction(1, 2) < Fraction(9, 10)
    assert 125*(1+6*12) == 9125
    # A solution forces more hits than the counting threshold.
    assert 100**10 > 5**5 * 6 * 20_000_000**2
    assert 1 - 5*Fraction(3, 16) - 5*Fraction(1, 100) == Fraction(1, 80)
    assert 1201**6 < 10**(2_037_713//80)
    assert 4320 == 6*720
    # Bounds for the two transported Gaussian columns and their three products.
    assert 1 + Fraction(24, 5)**2 < 5*3**2
    assert 40*(31*3+30*3) <= 10_000
    assert 4*(1+31) == 128
    assert Fraction(3, 16) - Fraction(3, 100) > Fraction(1, 10)
    assert 768*10_000**2*100 < 10**(2_037_713//10)
    assert Fraction(1, 2) - Fraction(3, 200) > Fraction(1, 10)
    assert 192*10_000 < 10**(2_037_713//10)


def check(lines):
    end = partial = 2000
    count = 0
    for line in lines:
        e, lo, hi = map(int, line.split())
        if not (3 <= lo <= e <= hi and lo+hi == 2*e and lo <= end+1 <= hi):
            raise ArithmeticError((e, end, lo, hi))
        # 5*|E-e| + E/250 <= 5*(hi-e).
        low = (1250*lo+1248)//1249
        high = 1250*hi//1251
        if not low <= partial+1 <= high:
            raise ArithmeticError((e, partial, low, high))
        for j in (low, high):
            if 1250*abs(j-e)+j > 1250*(hi-e):
                raise ArithmeticError((e, j))
        end, partial = hi, high
        count += 1
    centre = 2_037_713
    for line in lines[-8:]:
        e, lo, hi = map(int, line.split())
        if e != centre or hi-e < e//100:
            raise ArithmeticError("unexpected progression or inadequate radius")
        centre = 102*centre//100
    if end < 2_418_705 or partial < 2_416_771:
        raise ArithmeticError("incomplete table")
    print(f"{count} centres, no gaps from 2001 through {end}, partial precision through {partial}")


if __name__ == "__main__":
    symbolic_checks()
    dual_constants()
    check(Path(__file__).with_name("windows.txt").read_text().splitlines())
