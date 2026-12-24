"""Algebraic and integer checks for the two six-form spectral tests."""
from fractions import Fraction as Q
from sympy import Matrix, Poly, diag, expand, symbols
from exterior_gap import ARCH, FINITE, frame

BETA = sorted(FINITE)
B = Q(sum(BETA), 6)
T = Matrix([[1,-1,0,0,0,0], [0,1,1,0,-1,0], [0,0,1,-1,-1,0],
            [0,0,0,1,0,0], [0,0,0,0,1,1], [0,0,0,0,0,1]])


def flags():
    assert sum((v-B)*a for v,a in zip(BETA,ARCH)) == 14
    assert (2*B-4)*3 == 7 and (6-B)*Q(6,5) == Q(17,5)
    e = Matrix.eye(6)
    generated = [e[0,:],e[1,:]]
    for sign in (1,-1):
        J = diag(1,sign,1,1,sign,1)
        R = J*T*J
        assert R.det()==1 and R.is_upper
        F = frame(sign).inv().T
        for level in sorted(set(FINITE)):
            A = F[[i for i,b in enumerate(FINITE) if b<=level],:]
            assert A.col_join(R[:A.rows,:]).rank()==A.rows
            proj = R.inv()*diag(*[int(b==level) for b in BETA])*R
            generated.append(e[1,:]*proj)
        assert (R.inv()*diag(0,0,0,0,0,1)*R)[4,:] == -sign*e[5,:]
    assert Matrix.vstack(*generated).rank()==5
    assert Matrix.vstack(*generated, e[5,:]).rank()==6


def norm():
    k,z,X,s = symbols("k z X s")
    U = 2639*k+14880*z
    c = Q(744,5)
    v = Matrix([248**2*k, 248*8*s*X, 248*2639*z**2*k, 248*14880*z**3,
                2639*8*s*z**2*X, 2639*z**4*U])
    g = 248*k+8*s*X-z**2*U
    for sign in (1,-1):
        assert expand((frame(sign)*v)[4]-2639*z**2*g.subs(s,sign*s))==0
    N = expand(g*g.subs(s,-s)).subs(s**2,-31)
    N = N.subs(X**2,z**2*k*U/4-31*k**2-c**2*z**4)
    assert Poly(expand(N-z**4*(U**2-1984*c**2)), k,z).is_zero
    assert 2639%5 and 2639%2
    assert (1984*744**2)%5 and (1984*744**2)%2==0
    assert 2639>248


def margins():
    # dyadic blocks 2^j <= n < 2^(j+1), j >= 21.
    # log(2) > .69 by two terms of the atanh series.
    assert 2*(Q(1,3)+Q(1,81)) > Q(69,100)
    assert 2**21 <= 2300000
    j=21
    # The sum of the subtracted logarithms is below (2j+12) log 2.
    # 2^j/(2j+12) is increasing, and x < n+1.
    assert Q(46,100)*2**j - (2*j+12) > Q(4,10)*(2**j+1)
    assert 310<2**9
    assert B-Q(4,10)*(B-2)==Q(27,10)
    assert B>0 and B-6<0
    assert Q(5,6)*Q(3,2)*Q(1,40)<Q(1,2)
    assert (Q(3,10)-Q(2,20))*4600000>40


if __name__=="__main__":
    flags()
    norm()
    margins()
    print("six-form spectral tests: flags, block closure, local norm and interval margins verified")
