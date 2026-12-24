"""Check the two-relation estimates for the angular congruence."""
from itertools import combinations, product
from math import gcd

from sympy import Matrix, expand, symbols


def identity():
    a,b,c,d = [Matrix(symbols(v+"0:2")) for v in "abcd"]
    assert expand((a*c.T+b*d.T).det()-a.row_join(b).det()*c.row_join(d).det())==0
    r,s = symbols("r s")
    A,B = Matrix([a.T,b.T]), Matrix([c.T,d.T])
    for L in [A,B]:
        assert (L.adjugate()*L*Matrix([r,s])-L.det()*Matrix([r,s])).applyfunc(expand).is_zero_matrix


def arithmetic():
    pairs = [(x,y) for x,y in product(range(-3,4),repeat=2)
             if gcd(x,y)==1 and (x>0 or (x==0 and y>0))]
    for (a,b),(c,d) in combinations(pairs,2):
        D = a*d-b*c
        assert D
        for x,y in combinations(range(1,9),2):
            z1,z2 = max(abs(a)*y,abs(b)*x),max(abs(c)*y,abs(d)*x)
            coeff = max(abs(a*c)*y*y,abs(a*d+b*c)*x*y,abs(b*d)*x*x)
            assert z1*z2 <= 2*coeff and abs(D)*x*y<=4*coeff
        for q in (5,25,125,625):
            for content in (1,5,25):
                Q = q//gcd(q,content*D)
                for h in range(q):
                    for r,s in ((h,1),(1,h)):
                        f,k = a*r+b*s,c*r+d*s
                        if (content*f*k)%q:
                            continue
                        assert f%Q==0 or k%Q==0
                        i,j = (a,b) if f%Q==0 else (c,d)
                        t = (r*pow(j,-1,Q) if j%5 else -s*pow(i,-1,Q))
                        assert gcd(t,Q)==1 and (r-t*j)%Q==0 and (s+t*i)%Q==0


def margins():
    assert 2**2*6 <= 3*3**2
    assert 2000*12*36//2 < 10**8
    # log10(sqrt(5)/2) > .0484, and .0484 - 3*.016 = 1/2500.
    assert 5**1250 > 2**2500*10**121
    assert 2418706//2500 > 8


if __name__=="__main__":
    identity()
    arithmetic()
    margins()
    print("determinant factors, angular planes, 5-adic splitting and height margins verified")
