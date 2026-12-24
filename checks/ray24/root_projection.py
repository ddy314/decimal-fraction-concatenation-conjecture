"""Check the quadratic graph over the k,s congruence and the choice of slots."""
from fractions import Fraction as Q
from math import factorial, gcd

from sympy import Rational as R, expand, symbols


def algebra():
    a,b,k,X,z,s,F,M,r,A,B,C = symbols("a b k X z s F M r A B C")
    G=R(2639,4)*k*k+3720*k*z-R(744,5)**2*z*z
    eq = a*a*k*k-31*b*b-2*a*b*X
    assert expand(expand((a*k-b*s)**2-2*a*b*(X-s*k)).subs(s**2,-31)-eq)==0
    Q1 = (a*a*k*k+31*b*b+F*z*z)**2-4*a*a*z*z*(F*k*k+b*b*G)
    assert expand(Q1 - (eq-F*z*z)*(eq+4*a*b*X-F*z*z)
                  -4*a*a*b*b*(X*X+31*k*k-z*z*G))==0
    A1 = 100*F+65975*b*b
    B1,C1 = 372000*b*b,2214144*b*b
    assert expand(100*(F*k*k+b*b*G)-(A1*k*k+B1*k*z-C1*z*z))==0
    assert 372000 % 3 == 0 and 372000 % 9 != 0 and 2214144 % 9 == 0
    assert 2*2214144 > 6*372000
    L,R1 = 2*A*k+B*z+2*r*M, 2*A*k+B*z-2*r*M
    assert expand((L*R1).expand().subs(r*r,A).subs(M*M,A*k*k+B*k*z-C*z*z)
                  -(B*B+4*A*C)*z*z)==0
    assert expand(L+R1-4*A*k-2*B*z)==0
    assert expand(16*A*A*(5*a*a*k*k+5*F*z*z-a*z*M)-5*a*a*L*L
                  -5*a*a*(4*A*k-L)*(4*A*k+L)
                  -16*A*A*z*(5*F*z-a*M))==0
    assert 155*16 == 496*5


def margins():
    assert 36+31+2*139 < 400
    assert 100*400+65975<110000
    assert 372000**2+4*2214144*110000 < 2*10**12
    assert 36*110000+6*372000 < 3000**2
    assert 2*110000*6+372000+2*340*3000 < 4*10**6
    assert 496*110000**2 < 10**54
    units = [i for i in range(30) if gcd(i,30)==1]
    assert len(units)==8
    assert sum(i in (1,29) for i in units)*4==len(units)
    assert 2*8*30**2<15000
    for n,d in [(10,Q(12,5)),(2,Q(694,1000)),(31,Q(4)),
                (7,Q(2)),(15000,Q(10)),(21,Q(4))]:
        assert sum(d**k/factorial(k) for k in range(40))>n
    assert 4+11*Q(12,5)<32
    L = 4_600_000
    endpoints = [28,39,39,50,50,61,61,72,72,83,83]
    a = [Q(i,100) for i in endpoints]
    pieces = sorted(set(a+[2-t for t in a]))
    assert min(t/s for s,t in zip(pieces,pieces[1:]))>Q(105,100)
    assert (2-a[0])/a[0] < 7
    R = [1/t-1/(2-t) for t in a]
    J = sum(1-1/(2-u)+sum((1-u)**(2*k)/k for k in range(1,32))/2 for u in a)
    Jmax = J+sum((1-u)**64/(64*(1-(1-u)**2)) for u in a)
    B = sum((j//2)*r for j,r in enumerate(R,1))
    assert 13<sum(R)<14 and 23<B<24
    assert Q(452,100)<J<Jmax<Q(453,100)
    assert 121*R[0]*(4+10+2*4)<10000
    assert 121*R[0]*5+(11*2)**2/(4*2*a[0])+14<5000
    # log 31 + log(110000*4) + (log(2*10^12*4))/2 < 60
    assert 4+6*Q(12,5)+13*Q(12,5)/2 < 60
    for delta,gamma in [(0,0),(Q(1,200),0),(0,Q(1,125))]:
        h0 = delta+gamma+Q(23,L)
        W = Q(1,2)-3*h0-Q(16,L)
        h = (2+6*h0-2*gamma)/30
        D = 5*delta+3*gamma+Q(60,L)
        assert 2*h0 < Q(1,4)
        assert (J-2*Q(694,1000))*W-sum(R)*h-B*D-Q(40000,L)>Q(2,100)
    # Cumulative loss and its layers. A test for all parity patterns.
    for n in range(1,128):
        for r in [Q(0),Q(1,30),Q(1,12),Q(1,2),Q(1)]:
            h=n//2
            loss=sum(max(j-h,0)+max(h-j-r,0) for j in range(n))
            assert loss == (n*n)//4-r*h
            assert loss == sum(j//2-r*(j%2==0) for j in range(1,n+1))


if __name__=="__main__":
    algebra()
    margins()
    print("quadratic graph, tame lengths, both signs and mixed margins verified")
