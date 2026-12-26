"""Rational checks for the height and spacing estimates in angular-effective."""

from fractions import Fraction as F
from math import factorial

from sympy import expand, symbols

from window_gap import require


def exp_bounds(x, terms=72):
    """For 0 < x < terms+2, enclose exp(x) using the geometric tail."""
    x = F(x)
    require(0 < x < terms+2, "Taylor argument")
    total = sum(x**k/factorial(k) for k in range(terms+1))
    tail = x**(terms+1)/factorial(terms+1)/(1-x/(terms+2))
    return total, total+tail


def margins():
    low, high = F(1609, 1000), F(161, 100)
    require(exp_bounds(low)[1] < 5 < exp_bounds(high)[0], "log 5")
    require(exp_bounds(F(3, 5))[0] > high, "log log 5")
    require(exp_bounds(F(231, 100))[0] > 10, "log 10")
    require(exp_bounds(F(34, 10))[1] < 31, "log 31")
    require(exp_bounds(5)[1] < 200, "log 200")
    u = exp_bounds(F(48, 100))[1]
    require(u*u-u < 1, "fundamental regulator")
    require(F(100, 231)-1/(200*low) > F(42, 100), "decimal lower bound")
    require(exp_bounds(8)[0] > 7*340 and
            (F(24, 300000*3)+F(8, 340))/low < F(42, 100), "unit estimate")
    for f, d, c in ((1, 2, 290), (2, 1, 110)):
        require(30*(5**f-1)*d**4 < c*low**4, "two-log constant")
        require(2*high**2 < F(34, 10)**2 and 2*high**2 > (d*F(48, 100))**2,
                "height majorants")
        require((c*2*high)**2 < 6*(400*d*F(48, 100))**2, "product")
    require(8**2*2 < 12**2 and 10*high < 17, "normalization")
    require(12*300000 < exp_bounds(16)[0] and
            400*17**2 < F(42, 100)*300000, "comparison at 300000")
    require(3264 < 58**2 and 4*3264 < 200**2 and
            58*6 < 140*5 and 300000*140*2 < 10**8, "regulator estimate")


def identities():
    M, N, p, q, g = symbols("M N p q g")
    require(expand(g**2*(M*M+N*N)*(p*p+q*q) -
                   (g*(M*p+N*q))**2-(g*(M*q-N*p))**2) == 0, "angular identity")
    X, Y, x, y, H, S, d, n, z = symbols("X Y x y H S d n z")
    require(expand((Y*y-d*X*x)**2-(Y**2-d*X**2)*(y**2-d*x**2)
                   - d*(Y*x-y*X)**2) == 0, "Pell determinant")
    require(expand((18*H*S+d*H*n)**2-(18*H*S)**2
                   - d*H**2*n*(36*S+d*n)) == 0, "spacing")
    require(expand(n*(36*(816*z*z-31)+(2639*z*z/4-31)*n)
                   - n*(36*3264+2639*n)*(z/2)**2+31*n*(n+36)) == 0,
            "coefficients")


if __name__ == "__main__":
    margins()
    identities()
    print("Regulator, two-log margins, angular norm and spacing identities verified")
