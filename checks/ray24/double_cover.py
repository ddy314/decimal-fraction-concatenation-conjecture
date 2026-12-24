"""Double discriminant, degree-four cover and margins for dimension three."""
from fractions import Fraction as Q
from math import factorial

from sympy import Poly, expand, symbols


def binary_discriminant(poly, x):
    D = Poly(poly, x)
    a,b,c = [D.nth(i) for i in (2,1,0)]
    return expand(b*b-4*a*c)


def quartic_invariants(poly, t):
    p = Poly(poly,t)
    a,b,c,d,e = [p.nth(i) for i in (4,3,2,1,0)]
    return (expand(12*a*e-3*b*d+c**2),
            expand(72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3))


def algebra():
    x, y, t, z, D, l = symbols("x y t z D l")
    a = symbols("a:9")
    A = sum(a[3*i+j]*x**i*t**j for i in range(3) for j in range(3))
    assert quartic_invariants(binary_discriminant(A,x),t) == \
        quartic_invariants(binary_discriminant(A,t),x)
    r, s, G = symbols("r s G")
    q = 4*D*r*t**2 - G*t - s
    assert expand(r*q.subs(t,z/r)-(4*D*z*z-G*z-r*s)) == 0
    assert expand(binary_discriminant(q,t)-G**2-16*D*r*s) == 0
    assert expand(l*(x*x+y*y)**2-4*l*x*x*y*y-l*(x*x-y*y)**2) == 0
    assert expand((x*x+y*y+x*x-y*y)/(2*x*y)-x/y) == 0


def margins():
    m = 4_600_000
    b = Q(1,50000)+Q(12,m)
    assert factorial(6)*(4*80)**6 < 10**(5*12)
    assert 2**4*3*4 < 10**3
    assert factorial(7)*(4*10**3)**7 < 10**(5*7)
    assert factorial(7)*(4*80)**7 < 10**(5*14)
    assert 1+6+2*6*24 == 295
    assert 2*24**295 < 2**1400 and 1400*Q(7,10)+2 < 1100
    R = Q(5,4)-Q(5,6)
    # log(25/24) >= 1/24 - 1/(2*24^2). log 2 < .7.
    J = Q(1,6)+(Q(1,24)-Q(1,2*24**2))/2
    assert J/R - Q(7,20)/(3*10*R) > Q(42,100)
    P = (1-15*b)/2
    W = 3*P/4-275*b-Q(24,m)
    h = P/4+Q(1,100)+55*b
    assert W/2 > h+Q(10,m)
    assert Q(42,100)*W > h+5*(55*b+Q(1100,m))+Q(100,m)


if __name__ == "__main__":
    algebra()
    margins()
    print("biquadratic invariants, four-sheeted cover and rank-three margins verified")
