"""Algebra and explicit constants in the remaining dimension-three projections."""
from fractions import Fraction as Q
from math import factorial

from sympy import Matrix, expand, symbols


def polar(V,C):
    return V[0,0]*C[1,1]+V[1,1]*C[0,0]-2*V[0,1]*C[0,1]


def algebra():
    a,b,c,d,u,v,t,z,L,q,D,G,H,w = symbols("a b c d u v t z L q D G H w")
    M1 = Matrix([[a,b],[c,d]])
    A = M1.adjugate()*Matrix([u**2,v**2])
    assert (M1*A-M1.det()*Matrix([u**2,v**2])).applyfunc(expand) == Matrix.zeros(2,1)
    V = Matrix([[a,b],[b,c]])
    C = Matrix([[d,u],[u,v]])
    F = L**2*q**2
    W = V+C*L*q
    assert expand(W.det()*(V-C*L*q).det()-(V.det()+C.det()*F)**2+polar(V,C)**2*F) == 0
    Z = G+L*q
    assert expand(Z*(G-L*q)-(G**2-F)) == 0
    assert expand(8*D*H+G*Z-Z**2/2-(G**2+16*D*H-F)/2) == 0
    assert expand(D*(H+G*w)-4*z**2-(D*G*w-(4*z**2-D*H))) == 0


def margins():
    m = 4_600_000
    b = Q(1,70000)+Q(12,m)
    assert b < Q(17,10**6)
    assert Q(3,70000)+Q(15,m)<Q(1,4000)
    assert 210*b+Q(1,m)<(1-3*b)/2
    assert 100*b<(1-50*b)/4
    # Three-direction test with only labels fixing the sixth roots of unity.
    R = Q(3,4)
    J = Q(1,4)+(Q(1,8)-Q(1,128))/2
    assert J/R - 2*Q(7,20)/(8*R)>Q(29,100)
    for j in (1,2):
        W = Q(1,2*j)-310*b-Q(25,m)
        h = (Q(52,100*j)+140*b)/6
        assert W/2>h+Q(4,m)
        assert Q(29,100)*W>h+4*(340*b+Q(1800,m))+Q(10,m)
    assert 4*factorial(12)**2*6**880 < 2**2500
    assert 2500*Q(7,10) < 1800
    # Degree, coefficient and resultant bounds. T >= 1 and b=log(10^5 T).
    assert 2**14*4*10**30 < 10**36
    assert 12+27*12+1 < 340
    assert 30*10**30*factorial(27)*(14*10**36)**27 < 10**(5*340)
    assert factorial(6)*(10**4)**6 < 10**(5*14)
    assert 6*2 <= 14
    assert Q(47,100)/2-5*b>Q(23,100)


if __name__ == "__main__":
    algebra()
    margins()
    print("singular projections, conic norm and numerical margins verified")
