"""Check the arithmetic parts of the finite-place test in a2-ray24-kummer.md."""
from fractions import Fraction as Q
from math import factorial

from sympy import Matrix, Poly, expand, symbols


def identities():
    a, b, x, y, u, v, r, s, t = symbols("a b x y u v r s t")
    c = symbols("c0:5")

    def form(A, B):
        return sum(c[i]*A**i*B**(4-i) for i in range(5))

    def linear(A, B):
        return r*A+s*B

    poly = linear(a,b)**4*form(x,y)-form(a,b)*linear(x,y)**4
    ring = (a,b,x,y,r,s)+c
    quotient, remainder = Poly(poly,*ring,domain="ZZ").div(Poly(a*y-b*x,*ring,domain="ZZ"))
    assert remainder.is_zero and quotient.domain.is_ZZ
    assert expand((a*u+b*v)*linear(x,y)-(x*u+y*v)*linear(a,b)
                  - (a*y-b*x)*(u*s-v*r)) == 0
    J = Matrix([[0,-1],[1,0]])
    V = Matrix([x,y])
    L = Matrix([[u,v],[v,r]])
    assert expand((J*V).dot(L*J*V) - (x*x*r-2*x*y*v+y*y*u)) == 0
    assert (t**6-1).diff(t) == 6*t**5


def constants():
    # log 2 < 7/10, log 10 < 12/5, log 3 < 11/10 by exp Taylor sums.
    for n, u in [(2, Q(7,10)), (10, Q(12,5)), (3, Q(11,10))]:
        assert sum(u**k/factorial(k) for k in range(12)) > n
    # log 10 > 23/10 by a geometric bound on the exponential tail.
    a = Q(23,10)
    assert sum(a**k/factorial(k) for k in range(12))+a**12/factorial(12)/(1-a/13) < 10
    assert 2_037_713*a > 4_600_000
    R = Q(3,2)-Q(3,4)
    # log(1+x) >= x-x^2/2. One half of the labels active.
    J = Q(1,4)+(Q(1,8)-Q(1,128))/2
    N = 8
    assert J/R-2*Q(7,20)/(N*R) > Q(29,100)
    assert N*R/2 == 3
    m = 4_600_000
    assert Q(9,100)+4/Q(m) < Q(49,200)
    assert Q(29,100)*Q(49,100)>Q(142,1000)
    assert Q(9,100)+Q(N,2)*Q(11,1000)+Q(1+N, m)<Q(135,1000)
    b = Q(1,4000)+Q(12,m)
    assert b < Q(253,10**6)
    assert (Q(52,100)+7*b+Q(1,m))/6 < Q(9,100)
    assert (1-b)/2-15*b-(2+8*Q(12,5))/m > Q(49,100)
    assert 2*48*6**48 < 2**140
    assert 41*b+Q(100,m) < Q(11,1000)
    # Degree at most six, with coefficients bounded by 10^4 T^3.
    assert factorial(11)*(6*10**4)**11 < 10**(5*34)
    assert 2**6*4*6 < 10**4
    assert 34+2+1+1+2+1 == 41


if __name__ == "__main__":
    identities()
    constants()
    print("diagonal identities and sixth-root margins verified")
