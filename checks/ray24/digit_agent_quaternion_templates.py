"""Certify the ideal-class coverage of every row in the B377 table."""

from collections import defaultdict
from csv import DictReader
from fractions import Fraction as F
from itertools import product

from cypari2 import Pari

from quaternion_lifts import CSV_PATH
from window_gap import require


def rows():
    with CSV_PATH.open() as file:
        for record in DictReader(file):
            yield tuple(int(record[key]) for key in ("r", "high2", "high5", "a", "b")) + tuple(
                F(record[key]) for key in ("f0", "f1", "t0", "t1"))


def prime(pari, field, p, tests):
    candidates = [v for v in pari.idealprimedec(field, p)
                  if all(pari.nfmodpr(field, element, v) == value for element, value in tests)]
    require(len(candidates) == 1, "prime not singled out by residue conditions")
    return candidates[0]


def audit():
    pari = Pari()
    L = pari("bnfinit(x^4-40*x^2+6724)")
    K = pari("bnfinit(y^2+31)")
    S = pari("Mod((x-82/x)/2,x^4-40*x^2+6724)")
    R = pari("Mod((x+82/x)/2,x^4-40*x^2+6724)")
    sk = pari("Mod(y,y^2+31)")
    require(S*S == -31 and R*R == 51 and S+R == pari("Mod(x,x^4-40*x^2+6724)"),
            "field presentation")
    for field, order in ((L, 120), (K, 3)):
        require(pari.bnfcertify(field) == 1 and int(field.bnf_get_no()) == order,
                "unconditional class certificate")
    p5 = prime(pari, L, 5, [(S, 2), (R, 1)])
    p2 = prime(pari, L, 2, [((S-1)/2, 0)])
    pk2 = {h: prime(pari, K, 2, [((sk-1)/2, h)]) for h in (0, 1)}
    pk5 = {h: prime(pari, K, 5, [(sk, 3-h)]) for h in (0, 1)}

    def cl(field, ideal):
        return tuple(int(i) for i in pari.bnfisprincipal(field, ideal, 0))

    def mult(field, *factors):
        out = pari.idealhnf(field, 1)
        for p, exponent in factors:
            out = pari.idealmul(field, out, pari.idealpow(field, p, exponent))
        return out

    classes = {cl(L, mult(L, (p5, a), (p2, b))) for a, b in product(range(60), range(2))}
    require(len(classes) == 120, "representatives for all classes")
    require(cl(K, pk5[1]) != (0,) and cl(K, mult(K, (pk5[1], 1), (pk2[0], 1))) == (0,),
            "relative K classes")
    require((25**2-51*8**2, 7**2-51, 22**2-51*3**2, 50**2-51*7**2)
            == (-2639, -2, 25, 1), "quadratic norms")
    require(all((25+8*u) % p == (37200+11904*u) % p == 0
                for u, p in [(3, 7), (5, 13), (15, 29)]), "fixed odd factors in F")
    require(all((a*a-51*b*b != 1) for b in range(1, 7) for a in range(1, 51)),
            "smallest positive F unit")
    require(37200**2-51*11904**2 == -263900*F(744, 5)**2 and 13195**2 == 263900*F(2639, 4)
            and 2*13195*37200 == 263900*3720, "norm identity")

    def times(u, v):
        return u[0]*v[0]+51*u[1]*v[1], u[0]*v[1]+u[1]*v[0]

    def unit_parity(u, v):
        # Quotient u/v is a totally positive unit. Reduce it by powers
        # of 50+7 sqrt(51), using the sign of its irrational coefficient.
        w = times(u, (v[0], -v[1]))
        n = v[0]**2-51*v[1]**2
        a, b = w[0]/n, w[1]/n
        require(a.denominator == b.denominator == 1 and a > 0 and a*a-51*b*b == 1,
                "real norm ideal or positivity")
        count = 0
        while b:
            aa, bb = times((a, b), (50, -7 if b > 0 else 7))
            require(aa < a, "unit descent")
            a, b = aa, bb
            count += 1
        return count % 2

    grouped = defaultdict(list)
    for row in rows():
        f, fr, t, ts = row[5:]
        require(all(x.denominator == 1 for x in (2639*f, 2639*fr, 8*t, 8*ts)),
                "coordinate denominators")
        require(128*6*(abs(t)+6*abs(ts)) < 10**34, "lambda bound")
        require(16*2639*(abs(f)+8*abs(fr))*13 < 10**34, "mu bound")
        require((f*f-51*fr*fr)*F(2639, 4) == (t*t+31*ts*ts)*8*10**row[0],
                "two norms are compatible")
        grouped[row[:5]].append(row[5:])
    original = len(grouped)
    for r, high2, high5 in product(range(3), range(2), range(2)):
        d = int(r > 0)
        count = 0
        for a in range(0, 60, 2):
            tk = mult(K, (pk5[1], a), (pk2[0], 1), (pk2[high2], -r),
                      (pk2[1-high2], -1), (pk5[high5], 2*d-r))
            if cl(K, tk) != (0,):
                continue
            count += 1
            block = grouped.pop((r, high2, high5, a, 1))
            require(len(block) == 4, "two unit classes and two signs")
            fbase = (F(20*233, 2639*5**(1-d)), F(20*31, 2639*5**(1-d)))
            for _ in range(a//2):
                fbase = times(fbase, (22, 3))
            choices = set()
            for f, fr, t, ts in block:
                elementary = pari(str(t))+pari(str(ts))*sk
                require(pari.idealhnf(K, elementary) == tk, "imaginary norm ideal")
                choices.add((unit_parity((f, fr), fbase), t, ts))
            require(len(choices) == 4, "coverage in the unit orbits")
        require(count == 10, "ten classes in a sign/exponent group")
    require(not grouped and original == 120, "all 480 rows used")
    print("Certified class groups of orders 120 and 3, and all 120 correction ideals")
    print("Certified 12 groups of ten classes, both unit classes and both signs in 480 rows")


if __name__ == "__main__":
    audit()
