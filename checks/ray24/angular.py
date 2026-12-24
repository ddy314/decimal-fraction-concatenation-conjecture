"""Exact identities and constants in a2-ray24-angular.md."""
from fractions import Fraction as Q
from math import factorial, gcd

from sympy import I, Matrix, Rational, expand, symbols


def algebra():
    a,b,m,n,h,C,X,p,q,z,r,t,w = symbols("a b m n h C X p q z r t w")
    k,u,v = a*a+b*b,a*a-b*b,2*a*b
    assert expand(u*u+v*v-k*k) == 0
    Z = expand((m+I*n)*(a+I*b)**2)
    assert expand(Z-(m*u-n*v+I*(n*u+m*v))) == 0
    assert expand((m*u-n*v)*u+(n*u+m*v)*v-m*k*k) == 0
    assert expand((n*u+m*v)*u-(m*u-n*v)*v-n*k*k) == 0
    D = p*p+q*q
    assert expand((p*m+q*n)**2+(q*m-p*n)**2-D*(m*m+n*n)) == 0
    assert expand((w+r*z)*(w-r*z) - (w**2-r**2*z**2)) == 0
    assert expand(t**6-1-(t**3-1)*(t**3+1)) == 0
    assert [i for i in range(12) if gcd(i,12)==1]==[1,5,7,11]
    # Traceless part of the actual product matrix W, in Gaussian coordinates.
    J = Matrix([[0,-1],[1,0]])
    A = Matrix([a,b])
    B = (X*A+C*J*A)/k
    W = 4*(B*B.T+31*A*A.T)/z**2
    c = Rational(744,5)
    h0 = Rational(25,2)
    X2 = (Rational(2639,4)*z**2-31)*k**2+2*h0*c*z**3*k-c**2*z**4
    # C = c*z^2, and h = h0*z. Clear denominators before substituting.
    M,N = (c*z**2-h0*z*k)*u+X*v, X*u-(c*z**2-h0*z*k)*v
    for elt,rhs in [(W.trace()-2639*k,14880*z*k**2),
                    (W[0,0]-W[1,1]-2639*u,-8*c*M),
                    (2*W[0,1]-2639*v,8*c*N)]:
        diff = expand((elt*z**2*k**2).cancel().subs(C,c*z*z)-rhs*z**2)
        assert expand(diff.subs(X**2,X2)) == 0


def margins():
    L = 4_600_000
    assert 2*816 < 41**2
    # Upper log bounds by Taylor at zero.
    for n,d in [(2,Q(694,1000)),(10,Q(12,5)),(62,Q(5)),(12,Q(3)),
                (1632,Q(8)),(82,Q(5)),(2310,Q(8)),(10000,Q(10))]:
        assert sum(d**k/factorial(k) for k in range(40))>n
    a = [Q(9,50),Q(1,2),Q(37,50)]
    R = [1/u-1/(2-u) for u in a]
    # -log(1-y) is bounded below by its partial sum for 0 <= y < 1.
    J = sum(1-1/(2-u)+sum((1-u)**(2*k)/k for k in range(1,32))/2 for u in a)
    T = sum(R)/12
    m = J-Q(694,1000)-T
    A,B = T/2+R[1]/2+R[2], 11*R[1]/12+R[2]
    assert (2-a[0])/a[0] < 11
    assert sum(R)<7 and J<2
    assert 9*R[0]*18+27*R[0]*8<5000
    assert Q(19,1000)*L>10100
    # J_actual <= R/2. The tighter bound J_actual < 2 follows
    # by including a geometric tail in each log series.
    assert J+sum((1-u)**64/(64*(1-(1-u)**2)) for u in a)<2<2*B
    assert 11*2+5*T+8*A+5*B < 100
    for d,g in [(0,0),(Q(1,15),0),(0,Q(1,8))]:
        assert d+g <= Q(1,8)
        assert m-2*(A+B)*d-(2*A+m)*g>Q(19,1000)
        assert ((1+d)*L+5)/12+10<((1-d-g)*L-Q(5,2)-11)/2


if __name__ == "__main__":
    algebra()
    margins()
    print("Gaussian coordinates, two congruence lattices and Pell margins verified")
