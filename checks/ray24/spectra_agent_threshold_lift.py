"""Every second-lift constant and the exact restrictions of its two forms."""
from fractions import Fraction as Q
from itertools import combinations
from math import lcm

from sympy import Matrix, expand, eye, symbols

import digit_agent_biquaternion as lift
from spectra_agent_threshold_pell import upper


D = 1581


def verify_templates():
    count = 0
    for row in lift.rows():
        residue, high2, high5, _, _, f0, f1, t0, t1 = row
        count += 1
        j = 2*residue % 3
        pi2 = (1+(2*high2-1)*lift.s)/2
        pi5 = 1+2*(2*high5-1)*lift.s
        gamma0 = pi2.inv() if j != 2 else pi5
        f = lift.Field(f0)+lift.r*f1
        t = lift.Field(t0)+lift.s*t1
        a = gamma0/t
        b = -10**j*lift.hp/(lift.A*f.conj(2))
        m, eps = -31*a.v[1], b.v[2]
        den = lcm(int(m.denominator), int(eps.denominator))
        assert max(abs(m), abs(eps))*den < 10**23
        mu = lift.Field(b.v[0])+lift.i*a.v[0]
        norm = mu*mu.conj(4)
        assert all(v == 0 for v in norm.v[1:])
        assert m*m-D*eps*eps == -31*norm.v[0] and eps < 0
        # This denominator makes the four rational coordinates integral.
        d, _ = lift.template(row)
        scale = d**2*int(norm.v[0].numerator)
        multiplier = scale**2/norm.v[0]
        assert multiplier.denominator == 1 and 0 < multiplier < 10**334
    assert count == 480
    assert 35*D*10**23 < 10**28
    assert upper(16*72*10**56) < 140
    assert 1100*140+20000 < 180000
    assert 180000*2300 < 5_500_000*(2300-2200)
    assert upper(816*(D+1)*10**334) < 790
    assert upper(31*(D+1)*10**334) < 790
    assert 2*29**2 > 816*2
    assert upper(2*29)+upper((D+1)*10**334)/2 < 400
    assert (Q(3, 2)+2)*790+400+42 < 8*(3300-2200)
    print("checked all 480 templates")


def restricted_determinant():
    m, eps, z = symbols("m eps z")
    block = Matrix([[4*m*z+31*eps, 4*D*eps*z+31*m],
                    [4*D*eps*z+31*m, D*(4*m*z+31*eps)]])
    A = Matrix.vstack(*(Matrix.hstack(*(block[i, j]*eye(2) for j in range(2)))
                        for i in range(2)))
    U = Matrix(4, 2, symbols("a:8"))
    pairs = list(combinations(range(4), 2))
    wedge = Matrix([U.extract(ij, (0, 1)).det() for ij in pairs])
    compound = Matrix([[A.extract(ij, kl).det() for kl in pairs] for ij in pairs])
    assert expand((U.T*A*U).det()-(wedge.T*compound*wedge)[0]) == 0
    p, q, u, v = symbols("p q u v")
    assert expand((q*u-D*p*v)**2+D*(p*u+q*v)**2
                  -(q*q+D*p*p)*(u*u+D*v*v)) == 0
    print("checked determinant and weighted projection")


if __name__ == "__main__":
    restricted_determinant()
    verify_templates()
