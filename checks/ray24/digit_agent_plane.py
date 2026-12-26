"""Exact checks for proofs/a2-ray24-digit-plane.md."""

from fractions import Fraction as F
from itertools import combinations

from cypari2 import Pari
from gmpy2 import invert, mpz
from sympy import Matrix, Poly, Rational, Symbol, expand, symbols

from first_pair import lift
from fourth_root import branches, invariants, parameters
from window_gap import require, roots


def algebra():
    z, r, b, u, j, x, y = symbols("z r b u j x y")
    h, m = 25*z/2, 248*z/125
    H = 620*z**3*m
    d = 2639*z*z/4-31
    Q = (r*r-d*b*b)/H
    P = (9*b*b+6*r*u+d*u*u)/m**2
    N = -(3*r+d*u)/m
    require(expand(N*N-(2639*P+11250*Q)*(z/2)**2+31*P) == 0, "signed norm")
    require(expand(9*b*b-m*m*P-2*m*u*N-d*u*u) == 0, "second norm")
    n, q = symbols("n q")
    require(expand(m*m*(-31*n*n)+2*m*u*31*n+d*u*u
                   -2639*(z*u/2)**2+31*(u-m*n)**2) == 0, "zero leading term")
    require(expand(25*(2*m*u*6*h*q+d*u*u)
                   -25*(2639*u*u+Rational(5952, 5)*q*u)*(z/2)**2
                   +775*u*u) == 0, "zero P")
    require(2639 % 13 == 0 and 2639 % 169 != 0
            and all((a*a+31) % 13 for a in range(13)), "anisotropy")
    k = Rational("5.44")*j+x
    X = y-Rational("132.74")*j-41*x
    value = (X*X-d*k*k/z**2-3720*j*k+Rational("148.8")**2*j*j)
    shifted = (Rational(".17")*j*j-Rational("13.4")*j*x+Rational("1021.25")*x*x
               -2*(Rational("132.74")*j+41*x)*y+y*y+31*k*k/z**2)
    require(expand(value-shifted) == 0, "shifted conic")
    a, c, t = symbols("a c t")
    rows = Matrix([[1, a, 0], [0, H, 0], [0, 3*620*z**3*t, 1]])
    require(expand(rows.det()-H) == 0, "basis")
    v = Matrix([r, b, -620*z**3*u])
    require(expand((rows*v)[2]-620*z**3*(3*b*t-u)) == 0, "last dual pairing")
    w = Matrix([a, c, t])
    require(expand(w.dot(w.cross(v))) == 0, "cross product pairing")


def margins():
    a, d, h = F(".09"), F(".08"), F("1.25")
    k, x = F("5.44"), F("132.74")
    b0, r0 = a*h, (d+41*a)*h
    u0 = (h*(k*d+(41*k-x)*a)+a*d)/620
    require((b0, r0) == (F(".1125"), F("4.7125")) and u0 < F(".018"), "minors")
    m0 = F(248, 125)
    require(50*u0 < 1 and max(r0*r0, 660*b0*b0) < 6*m0*m0
            and 6*50**2 < 620*1000, "zero third minor")
    require(660 < F(30752, 25) and 9+6+660 < 172*m0**2, "signed coefficients")
    require(2639*172+11250 < 500000 and 25*(2639+F(5952, 5)) < 500000,
            "Pell coefficients")
    require(500000 < 3264*20**2 and max(31*172, 775) < 31*20**2
            and 4*31*172 < 1000**2, "signed Pell range")
    require(12 < F("2.21")*F("3.14")*F("1.732") and F("1.732")**2 < 3,
            "transference constant")
    require(F("2.21")**2 < 50*F(".313")**2, "first plane")
    for e, L in ((".313", "1.026"), (".046", "1.001")):
        require(1 < F(L)**2*(1-F(e)**2/2), "rounding")
    require(F("2.21")*F("1.026") < 50*F(".046"), "second plane")
    require((F("1.001")**2-h**-2)*a*a < F(".055")**2, "recovered k")

    def bound(t, e):
        return (F(".17")+F("13.4")*t+F("1021.25")*t*t+2*(x+41*t)*e
                +e*e+31*(k+t)**2/10**6)

    require(bound(F(".091"), F(".081")) < 33 < 2*F(30752, 25), "integral residual")
    require(bound(F(".05"), 0) < F("3.4") < F(".014")*(119+x-41*F(".05")),
            "solution residual")
    require((F(".05")/a)**2+(F(".014")/d)**2+h**-2 < 1, "solution length")
    require(k*h+a < 7 and x*h+41*a+d < 170, "unit ball")
    require(400*(8*170+4*156*(7+60*h))*10**267 < 10**300, "digit row")


def gram_reduce(rows, pari):
    g = rows*rows.T
    change = Matrix(pari.matrix(3, 3, list(map(int, g))).qflllgram(1).mattranspose().python())
    require(abs(change.det()) == 1, "unimodular proposal")
    return change


def samples():
    pari = Pari()
    # Twelve times 75 clears the constants in all three normalized coordinates.
    count = 0
    for e in range(3, 41):
        z = 10**e
        d, _, C, H, G, m = parameters(z)
        scale = 900*z*z
        S = Matrix([[10000*z, 41*11250*z, 0], [0, 11250, 0],
                    [-54400*z*z, -1015875*z*z, 720*z*z]])
        # Rows are (k,X,j), with right multiplication by S giving scale*Y.
        require(S[2, 1] == (Rational("132.74")-41*Rational("5.44"))*11250*z*z,
                "shear")
        for R in branches(e):
            D = Matrix([[1, R, 0], [0, H, 0], [0, 3*G*pow(R, -1, m), 1]])
            U = gram_reduce(D*S, pari)
            D = U*D
            A = D*S
            require(abs(D.det()) == H, "index")
            for k, X, j in D.tolist():
                require((R*X-d*k-3*G*j) % H == 0
                        and (X*X-d*k*k-6*G*k*j+C*C*j*j) % (2*H) == 0, "branch")
            for i, j in combinations(range(3), 2):
                r, b, v = map(int, D.row(i).cross(D.row(j)))
                require(v % G == 0, "third minor")
                u = -v//G
                require((r+R*b) % H == 0 and (R*u-3*b) % m == 0, "minor lattice")
                invariants(z, (r, b), u)
                require(A.row(i).dot(A.row(i))*A.row(j).dot(A.row(j))
                        > 2500*scale**4, "product")
            # The supplied columns prove full evaluated rank in these samples.
            W = scale*A.adjugate().T
            V = gram_reduce(W, pari)
            dual = V*W
            require(dual*A.T == scale*A.det()*V, "dual pairing")
            require(all(row.dot(row) < A.det()**2 for row in
                        (dual.row(i) for i in range(3))), "missing short dual basis")
            count += 1
    print(f"{count} full dual bases, {3*count} cross products verified")


def compare_slope():
    modulus = mpz(10)**216000
    s_values = {s % 20: s for root in roots(108000) for s in (root, -root)}
    for e in (54000, 54089):
        z = mpz(10)**e
        d, _, _, H, G, _ = parameters(z)
        two, five = mpz(2)**(4*e+5), mpz(5)**(4*e-2)
        x = 1+4*lift(2, 4*e+3, 0, 2, 1, (1-d)//8)
        y = lift(5, 4*e-2, 2, 1, 0, -d)
        w = lift(31, 2, z % 31, 1, 0, -d)
        for a in (x, -x):
            for b in (y, -y):
                t = a+two*((b-a)*invert(two, five) % five)
                R = t+two*five*((w-t)*invert(two*five, 31**2) % 31**2)
                require((R*R-d) % (2*H) == 0 and (R-z) % 31 == 0, "root")
                s = s_values[R % 20]
                f = (248-2639*z*z)*invert(s, modulus) % modulus
                require(400*(8*R+f) % modulus == 0, "column slope")
                require(400*(24*G*invert(R, H)-60*z**3*f) % modulus == 0,
                        "column intercept")
    print("All four slope and intercept comparisons at both block endpoints verified")


def gcd_control():
    T = Symbol("T")
    for B in (10, 10**600):
        matrix = Matrix([[1, 0, 2], [0, 1, 3], [0, 0, 1]])
        for rank in (2, 3):
            cols = matrix[:, :rank].row_join(Matrix.eye(3)*(T-B))
            g = Poly(0, T)
            for triple in combinations(range(cols.cols), 3):
                g = g.gcd(Poly(cols[:, list(triple)].det(), T))
            require(g == Poly((T-B)**(3-rank), T), "lift gcd")
    print("Simple-root and full-rank polynomial lift controls verified")


if __name__ == "__main__":
    algebra()
    margins()
    print("Both signed-norm reductions, real and height bounds verified")
    samples()
    compare_slope()
    gcd_control()
