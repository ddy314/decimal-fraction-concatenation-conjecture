"""Checks for cancelling the cubic correction on two root branches."""

from fractions import Fraction as F
from itertools import product
from math import factorial

from fourth_root import branches, exact, gauss, parameters
from window_gap import require


def exp_bounds(x):
    terms = [F(x)**i/factorial(i) for i in range(81)]
    tail = terms[-1]*F(x, 81)/(1-F(x, 82))
    return sum(terms), sum(terms)+tail


def constants():
    lo, hi = F(1609, 1000), F(161, 100)
    require(exp_bounds(lo)[1] < 5 < exp_bounds(hi)[0], "log 5")
    require(exp_bounds(F(23026, 10000))[0] > 10, "log 10")
    require(3*F(23026, 10000)/2 < F(3454, 1000), "power height")
    require(exp_bounds(F(477, 1000))[0] > hi, "log log 5")
    require(exp_bounds(4)[1] < 100 and 4*(3-2/lo) > 4, "precision discount")
    require(1920*F(3454, 1000) < 990*lo**4, "two logarithms")
    require(F(60000, 3)+1 < F(334, 1000)*60000, "normalized exponent")
    require(exp_bounds(F(108, 10)-F(877, 1000))[0] > F(334, 1000)*60000,
            "maximum at threshold")
    require(5*hi < F(108, 10) and 990*F(108, 10)**2 < 2*60000-9,
            "final comparison")
    require(125*2*(24*7+2639) <= 702000 and 125*24*2 == 6000, "size")
    require(702000*100 < 10**8 and 400*9*100 < 10**8, "input height")


def local_s(e, p, R):
    # Lift the signed branch at z=0, using the root at z=10^e to choose the sign.
    value = R
    modulus = p**(4*e+30)
    for _ in range(8):
        div = 2 if p == 2 else 1
        value -= exact(value*value+31, div)*pow(2*value//div, -1, modulus)
        value %= modulus
    require((value*value+31) % modulus == 0, "sqrt(-31)")
    return value


def row(e, R, j):
    z = 10**e
    d, _, _, H, _, m = parameters(z)
    a, c = gauss(R, d, H)
    r, b = (a[i]+j*c[i] for i in range(2))
    u = (3*b*pow(R, -1, m)+m//2) % m-m//2
    return r, b, u


def check_raw(e, v, p, s):
    r, b, u = v
    z = 10**e
    require((3*b-s*u) % p**(e+(3 if p == 2 else -3)) == 0, "first digit")
    loss = 7 if p == 2 else 2
    den = 3 if p == 2 else 0
    require((8*s*(r+s*b)+2639*z*z*b) % p**(4*e-loss+den) == 0,
            "linearized fourth order")
    require(125*(24*(r+s*b)+2639*z*z*u) % p**(3*e) == 0, "cubic lift")


def compare(e, shift, j, branch_index, reverse):
    z, w = 10**e, 10**shift
    R1 = list(branches(e))[branch_index]
    R2 = list(branches(e+shift))[branch_index ^ (3 if reverse else 0)]
    v1 = r1, b1, u1 = row(e, R1, j)
    r2, b2, u2 = row(e+shift, R2, -j)
    if reverse:
        b2 = -b2
    v2 = r2, b2, u2
    x = exact(125*(u2*(24*r1+2639*z*z*u1)-u1*(24*r2+2639*z*z*w*w*u2)), z)
    y = exact(3000*(u2*b1-u1*b2), z)
    for p in (2, 5):
        s = local_s(e+shift, p, R1)
        check_raw(e, v1, p, s)
        check_raw(e+shift, v2, p, s)
        require((x+s*y) % p**(2*e) == 0, "two-scale element")
        # Identity before imposing x=y=0.
        F1 = 8*s*(r1+s*b1)+2639*z*z*b1
        F2 = 8*s*(r2+s*b2)+2639*(z*w)**2*b2
        require(3*(u2*F1-u1*F2)
                == s*exact(z*x, 125)+s*s*exact(z*y, 125)
                +2639*z*z*(w*w-1)*u2*(s*u1-3*b1)
                +3*2639*z*z*w*w*exact(y*z, 3000),
                "fourth-order remainder")


if __name__ == "__main__":
    constants()
    cases = list(product((7, 8, 9, 10, 19, 31, 77), (1, 2, 4),
                         (-2, 0, 1), range(4), (False, True)))
    for args in cases:
        compare(*args)
    print(f"Cubic correction, fourth-order residual and constants verified on {len(cases)} pairs")
