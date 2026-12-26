"""An exact covering by hyperbolic norm-one quaternions in (-1,51)."""

from fractions import Fraction as F

from window_gap import require


# a0,a1,b0,b1 and right endpoint of a slope interval in millionths.
COVER = [
    (50, 0, 7, 0, 18519),
    (125, 174, 18, -24, 24865),
    (125, 132, 18, -18, 32334),
    (157, 6, 22, 0, 44119),
    (11, 72, 2, -10, 58568),
    (57, 4, 8, 0, 86478),
    (11, 30, 2, -4, 142127),
    (50, 51, 8, -6, 166268),
    (14, 3, 2, 0, 283013),
    (48, 14, 7, 0, 311871),
    (125, 174, 24, -18, 318844),
    (55, 108, 12, -12, 333621),
    (135, 136, 24, -12, 342828),
    (81, 28, 12, 0, 357818),
    (72, 11, 10, 2, 378359),
    (125, 276, 30, -30, 380051),
    (85, 18, 12, 2, 404624),
    (13, 6, 2, 0, 542562),
    (6, 4, 1, 0, 871317),
    (86, 0, 9, 8, 908347),
    (11, 30, 4, -2, 998570),
    (50, 51, 10, 0, 1000000),
]


def units():
    result = set()
    left = 0
    for x, y, c, d, right in COVER:
        n = c*c+d*d
        require(n <= 1800 and x > 1 and x*x+y*y-51*n == 1, "hyperbolic norm-one unit")
        require(left < right <= 1000000, "interval")
        for k in (left, right):
            t = F(k, 1000000)
            p = x*c-y*d+(x*d+y*c)*t
            # p/sqrt(1+t^2) > n*sqrt(51) + 1/200.
            h = 200
            D = h*h*p*p-(1+t*t)*(51*n*n*h*h+1)
            require(p > 0 and D > 0 and D*D > (1+t*t)**2*4*51*n*n*h*h, "arc margin")
        left = right
        for sign in (1, -1):
            a, b = c, sign*d
            for _ in range(4):
                result.add((x, sign*y, a, b))
                a, b = -b, a
    require(left == 1000000, "final endpoint")
    # The correction P -> P*a + 51*Q*conj(b) shrinks |P|^2.
    require(1+F(51*1800, 2000**2)-2*7*F(1999, 2000)/200 < F(24, 25),
            "uniform contraction")
    return sorted(result)


if __name__ == "__main__":
    values = units()
    print(f"{len(COVER)} rational intervals, {len(values)} units and contraction 24/25 verified")
