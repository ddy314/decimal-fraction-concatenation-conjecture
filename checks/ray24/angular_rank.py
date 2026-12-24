"""Exact checks for three independent angular relations."""
from itertools import combinations
from math import gcd
from random import Random

from sympy import Matrix, expand, symbols


def cofactor(matrix):
    return [(-1)**i*matrix[:, [j for j in range(4) if j!=i]].det()
            for i in range(4)]


def identities():
    a,b,k,r,s,t,f,g,j,q,z,H = symbols("a b k r s t f g j q z H")
    R = Matrix(2,2,symbols("r0:4"))
    D = Matrix(2,2,symbols("d0:4"))
    def polar(A,B):
        return (A+B).det()-A.det()-B.det()
    assert expand((t*R+q*D).det()-t*t*R.det()-q*t*polar(R,D)-q*q*D.det())==0
    assert expand(polar(R,t*R+q*D)-q*polar(R,D)-2*t*R.det())==0
    assert expand(5*(744*(2*g*q)**2/5-25*g*q*k)/q-2976*g*g*q+125*g*k)==0
    A = Matrix([a,b])
    P = Matrix([[k+r,s],[s,k-r]])
    assert expand(P.det()-k*k+r*r+s*s)==0
    assert P.subs({k:a*a+b*b,r:a*a-b*b,s:2*a*b})==2*A*A.T
    C = Matrix(3,4,symbols("c0:12"))
    V = cofactor(C)
    assert (C*Matrix(V)).applyfunc(expand).is_zero_matrix
    # A cofactor expansion after appending the column of evaluations.
    Y = Matrix(symbols("y0:4"))
    for i,j in combinations(range(4),2):
        cols = [a for a in range(4) if a not in (i,j)]
        minor = C[:,cols].row_join(C*Y).det()
        assert expand(V[i]*Y[j]-V[j]*Y[i]-(-1)**(i+j+1)*minor)==0


def residues():
    rng = Random(112358)
    for M in (12,50,125,500,5000,500000):
        for _ in range(40):
            Y = [rng.randrange(M) for _ in range(4)]
            if gcd(M,*Y)!=1:
                continue
            # Generate a unimodular relation basis with no fixed chart.
            rows = [[M if i==j else 0 for j in range(4)] for i in range(4)]
            for i,j in combinations(range(4),2):
                rows.append([Y[j] if k==i else -Y[i] if k==j else 0 for k in range(4)])
            C = Matrix(3,len(rows),[rng.randrange(-5,6) for _ in range(3*len(rows))])*Matrix(rows)
            assert all(r%M==0 for r in C*Matrix(Y))
            V = cofactor(C)
            if not any(V):
                continue
            g = gcd(M,*V)
            q = M//g
            assert all((V[i]*Y[j]-V[j]*Y[i])%M==0 for i,j in combinations(range(4),2))
            # Recover a multiplier in every prime-power chart, avoiding a scan of q.
            for p in (2,3,5):
                Q = 1
                while q%(p*Q)==0:
                    Q *= p
                if Q==1:
                    continue
                r = [int(x//g) for x in V]
                j = next(i for i in range(4) if Y[i]%p)
                c = r[j]*pow(Y[j],-1,Q)
                assert gcd(c,Q)==1 and all((s-c*y)%Q==0 for s,y in zip(r,Y))


def margins():
    assert 816<29**2
    assert (5*232)**2+2*125**2 < 1400**2
    assert 48**2*6 < 2000**2
    assert 2*29*4==232
    # log_10(5)/2 > .349. The difference from 3*.116 is > .001.
    assert 5**500>10**349
    assert 10**(2418706//1000)>12000
    assert 40*4400*(180+3)<4*10**7
    assert (139*5+744)**2<5*(180*5)**2
    assert 8*(4*10**7)**2*max(5952,5*2640)<10**26
    assert 744*8==5952


if __name__ == "__main__":
    identities()
    residues()
    margins()
    print("angular minors, determinant lift, modular lines and size margins verified")
