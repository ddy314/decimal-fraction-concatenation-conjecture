"""Checks for two prescribed multiplicities and the loss allowance."""
from fractions import Fraction as Q
from math import comb

from spectra_agent_shape_contact import branch, rank_sequence
from spectra_agent_threshold_pell import lower, upper


def jets(N):
    """Both centres 3 +/- s. Work in the basis 1,s with s^2=-31."""
    S = -31

    def prod(x, y):
        return (x[0]*y[0]+S*x[1]*y[1], x[0]*y[1]+x[1]*y[0])

    def power(i):
        x = (Q(1), Q(0))
        for _ in range(abs(i)):
            x = prod(x, (3, 1) if i >= 0 else (Q(3, 40), Q(-1, 40)))
        return x

    def binomial(i, h):
        return comb(i, h) if i >= 0 else (-1)**h*comb(h-i-1, h)

    columns = [(i, j, e) for e in (0, 1)
               for j in range(N+1-2*e) for i in range(N+1-2*e-j)]
    coeff = branch(N+2)
    rows = []
    for total in range(N):
        for h in range(total+1):
            pair = [{}, {}]
            for idx, (i, j, e) in enumerate(columns):
                u = total-h-j
                if u < 0:
                    continue
                terms = coeff[u] if e else ({0: Q(1)} if u == 0 else {})
                for k, c in terms.items():
                    f = c*binomial(i+k, h)
                    value = prod((0, f) if e else (f, 0), power(i+k-h))
                    for r in (0, 1):
                        pair[r][idx] = pair[r].get(idx, 0)+value[r]
            # Conjugating both the branch and its centre gives these
            # same two rational conditions.
            rows.extend(pair)
    ranks = [0]+list(rank_sequence(rows))
    for m in range(N):
        assert len(columns)-ranks[m*(m+1)] >= N*N+N+1-m*(m+1)
    assert len(columns)-ranks[N*(N-1)] == 2*N+1


def allowances():
    for p, d in ((5, Q(72, 100)), (2, Q(57, 1000))):
        theta = lower(p)/upper(10)
        assert 4*theta**2 > 9*(1-theta)*d
    # A concrete finite count for epsilon_5=1/10, d_2=.072, ell=1.
    # Bound (6) by (q+1)(10q+1)/2 for integer q >= 1.
    N = 1_000_000
    m = 978_000
    D = N*N+N+1-m*(m+1)
    q = 93_000
    terms = q*(q+1)//2
    square = q*(q+1)*(2*q+1)//6
    count = Q(10*square+11*terms+q, 2)
    extra = q-Q(N+1, N)*count/D
    theta = lower(5)/upper(10)
    mean = theta*(m+extra)+(1-theta)*(m*928//1000)
    assert mean > N+100
    print(f"finite mean exceeds archimedean order by {int(mean-N)}")


if __name__ == "__main__":
    for N in range(2, 10):
        jets(N)
    allowances()
