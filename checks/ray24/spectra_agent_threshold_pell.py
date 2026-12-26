"""Integer Padé checks and interval arithmetic for the Pell comparison."""
from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt

N, S, B = 60, 150, Q(93, 100)
JS = [j for j in range(1, N//2) if gcd(j, N) == 1]
L0 = 5_500_000
UNIT = 10**13


def small(y):
    """Bounds by the series for 2 atanh((y-1)/(y+1))."""
    t = (y-1)/(y+1)
    assert 0 <= t <= Q(1, 3)
    first = 2*sum(t**(2*j+1)/(2*j+1) for j in range(13))
    return first, first+2*t**27/(27*(1-t*t))


LO, HI = small(Q(2))


def logs(x):
    """Enclose log(x) with a fixed denominator to keep long sums small."""
    x = Q(x)
    assert x >= 1
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    low, high = small(x/2**k)
    return Q((UNIT*(low+k*LO))//1, UNIT), Q((UNIT*(high+k*HI))//1+1, UNIT)


def upper(x):
    return logs(x)[1]


def lower(x):
    return logs(x)[0]


def scaled(num, degree):
    # Entry h is N^h h! binom(num/N,h).
    seq = [1]
    for h in range(degree):
        seq.append(seq[-1]*(num-h*N))
    return seq


def check_pade(j):
    series = scaled(j, 2*S+1)
    pascal = [[comb(k, h) for h in range(k+1)] for k in range(2*S+2)]
    for s in range(S+1):
        a, b = (scaled(s*N+sign*j, s) for sign in (-1, 1))
        for h in range(s+1):
            mult = comb(2*s-h, s)
            a[h] *= mult
            b[h] *= mult
        for k in range(2*s+2):
            # Coefficient of T^k in (1+T)^r P_s - Q_s times N^k k!.
            v = sum(pascal[k][h]*a[h]*series[k-h] for h in range(min(k, s)+1))
            if k <= s:
                v -= b[k]
            assert (v != 0) == (k == 2*s+1)
        # Both cleared coefficient 1-norms, after substituting T=x^N-1.
        assert all(abs(a[h]) <= b[h] for h in range(s+1))
        norm = sum(b[h]*2**h*N**(s-h)*(factorial(s)//factorial(h))
                   for h in range(s+1))
        assert norm <= N**s*factorial(s)*(s+1)*2**(4*s+1)


def prime_sums():
    primes = [p for p in range(2, 9061)
              if all(p % i for i in range(2, isqrt(p)+1))]
    loss = Q(0)
    for p in primes:
        v = p
        while v <= 9060:
            loss += upper(p)/v
            v *= p
    assert loss < 10 and upper(30*1920) < 11
    assert 3*6*(10+11) < 400
    count = sum(5 < p <= 300 for p in primes)
    assert 9*upper(30)+count*upper(300) < 370
    assert sum(upper(p) for p in primes if p <= 300) < 300


def run():
    assert len(JS) == 8
    assert 2418706*lower(10) > L0
    radius = lambda m, a: 1/a-1/(2*m-a)
    R = radius(1, B)
    J = lower(1/(B*(2-B)))/2+B*R/2
    Ju = upper(1/(B*(2-B)))/2+B*R/2
    # An upper bound for each first-order height error.
    errors = []
    for s in range(S+1):
        size = N**s*factorial(s)*(s+1)*2**(4*s+1)
        assert size < 2**(16*s+2)
        errors.append((16*s+2)*upper(2)+1)
    knots = {B, 2-B}
    mass = weights = cost = square = main = Q(0)
    for j in JS:
        check_pade(j)
        r = Q(j, N)
        measure = Q(0)
        for s in range(S+1):
            m, a = 2*s+1, 2*(s+r)
            knots.update({a, 2*m-a})
            part = radius(m, a)
            gain = m*m/(a*(2*m-a))
            main += lower(gain)/2
            weights += upper(gain)/2 + a*part/2
            mass += part
            cost += errors[s]*part
            measure += upper((2*m-a)/a)
        if j == 1:
            mass += 2*R
            weights += 2*Ju
            cost += 2*R
            measure += 2*upper((2-B)/B)
        square += measure**2
    knots = sorted(knots)
    assert min(knots) == Q(1, 30) and max(knots) < 302
    assert min(y/x for x, y in zip(knots, knots[1:])) > 1+Q(1, 90600)
    assert 1+upper(90601) < 13
    assert mass/8 < 6 and cost/8 < 30 and weights/8 < 2 and square/8 < 23
    assert 13*3*6+2*15*23 < 1000
    assert 1000+400+30+2*370 < 2200
    prime_sums()
    D = 4*upper(2)-main + 2*R/N
    M = 2*J-D
    assert 0 < D < 1 and 0 < M < R
    # Three vertices of 8 delta + (9/2) gamma <= 1.
    for d, g in [(Q(0), Q(0)), (Q(1, 8), Q(0)), (Q(0), Q(2, 9))]:
        margin = M-(D+(7-Q(2, N))*R)*d-(2*Ju+3*R)*g
        assert L0*margin/8 > 3300
        print(f"delta={str(d):>3s} gamma={str(g):>3s}, margin > {int(L0*margin/8)}")
    assert 5*D+42*Ju+21*R < 30
    # The quadratic factor. The exceptional primes cost < 300 log-radical.
    assert R > 2*Ju
    assert (R-2*Ju)/(4*R) > Q(1, 125)
    assert (M/R-Q(9, 10))*L0 > 300+2200*8/(2*R)
    print("weighted log-radical > 9L/10")


if __name__ == "__main__":
    run()
