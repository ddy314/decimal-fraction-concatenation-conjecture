"""Exterior norms, transference and power margins in a2-ray24-minima.md."""
from fractions import Fraction as Q
from math import factorial

from sympy import Matrix, eye, expand, symbols


def matrices():
    a,b,c,d,h,x,y,w = symbols("a b c d h x y w")
    C = Matrix([[a,b],[c,d]])
    U = Matrix([[x,y/2],[y/2,w]])
    D = C.T*U*C
    out = Matrix([D[0,0],8*D[0,1],4*D[1,1]+124*h*D[0,0]])
    P = out.jacobian((x,y,w))
    assert expand(P.det()-16*C.det()**3) == 0
    inv = C.adjugate().T*Matrix([[x,y/8],[y/8,w/4-31*h*x]])*C.adjugate()
    F = 16*Matrix([inv[0,0],2*inv[0,1],inv[1,1]]).jacobian((x,y,w))
    assert (F*P-16*C.det()**2*eye(3)).applyfunc(expand) == Matrix.zeros(3)
    assert (F.adjugate()-16*C.det()*P).applyfunc(expand) == Matrix.zeros(3)
    assert expand(F.det()-256*C.det()**3) == 0


def margins():
    K = 4400
    assert 40**2*(1+30**2+31**2)*Q(32,5)<K**2
    assert 32*(1+Q(1,4)+Q(1,4)+Q(31,10**6))<50
    assert 4+Q(124,10**6)<8
    M = (1,50*K**2,6*16*8*K**2,6*256)
    e = 2418706
    # Each entry consists of k, minor cap, spectral or elementary exponent,
    # log10 of the constant in the lower bound rounded up, and target exponent.
    for k,cap,alpha,c,beta in [
        (3,10**27,Q(1,70000),0,Q(1,10**6)),
        (4,10**32,Q(1,4000),0,Q(1,17000)),
        (5,10**34,Q(1,2),4,Q(999,10000)),
    ]:
        for i in range(4):
            for j in range(4):
                t = k-i-j
                if t in (0,1):
                    bound = (factorial(k)//factorial(i)//factorial(j)*M[i]*M[j]
                             *2639**i*(16*2640)**t)
                    assert bound < cap, (k,i,j,t,bound)
        assert e*(alpha-k*beta)>len(str(cap))-1+c
    assert 2*K<10**4
    # Squared constant from projected shortest bases, and opposing minima.
    assert Q(3,2)*Q(7,4)*Q(4,3)**5<16
    assert 4**10 < 10**7
    for b,c in [(Q(1,10**6),Q(1,1500000)),
                (Q(1,17000),Q(1,18000)),
                (Q(999,10000),Q(998,10000))]:
        assert e*(b-c)>Q(7,10)


if __name__ == "__main__":
    matrices()
    margins()
    print("symmetric inverse, all minors and three pairs of minima verified")
