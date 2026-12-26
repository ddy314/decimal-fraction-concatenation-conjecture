# One angular fibre with exactly the given decimal parameter

Assume a legal solution at $z=10^E$, $E\ge2418706$, and put
$L=\log z$, $J=\lfloor L^{100}\rfloor$. In either the angular
lattice or its fourth-precision sublattice, one can construct
$J$ distinct directions of length at most $z L^{210}$ with the
following property on all but at most $J^{17/20}$ of them.

**Theorem.** The equations
$$
 N^2=A v^2-31P,\qquad
 W^2=D v^2+2fc vN-31c^2,\qquad v=10^e/2,\qquad
                            e\in\mathbb Z_{\ge1}               \tag{1}
$$
have exactly the two rational triples $(v,N,W)=(t,n,\pm Z)$
on each of these remaining directions. In fact the **first**
square alone forces $e=E$. Both marked fibres are irreducible
and the splitting field at infinity has dihedral group of order
eight. The square class of $A$ is the same on all $J$ directions
and has a positive representative below $200000$.

The assertion concerns every rational point on each specified
fibre. It does not require membership in a subgroup of sections
or a rank hypothesis. The construction uses the given solution,
so the theorem proves isolation without proving nonexistence.
We use the [angular forms](a2-ray24-angle-joint.md#the-two-points),
with $D=2639c^2+f^2 P$, $f=496$, $t=z/2$.

## Directions with a fixed quadratic field

The form $A=3264P-625\mu^2$ is integral on the lattice and
positive definite. Its eigenvalues in the Euclidean plane are
$3264,31/t^2$ by $At^2=n^2+31P$ and $\|n\|^2=3264t^2-31$.
In lattice coordinates its determinant therefore equals
$$
           H=3264\cdot31(150\delta)^2<3\cdot10^{10},
                 \qquad\delta=1\ \text{or}\ 3.
$$
Take a Gauss-reduced lattice basis $e_1,e_2$ for this form with
matrix $\left(\begin{smallmatrix}a&b\\ b&d\end{smallmatrix}\right)$.
All entries are integral by the formula for $A$. We have
$|2b|\le a\le d$ and $a\le2\sqrt{H/3}<200000$.
The integer $a$ is nonsquare by the
[3-adic test](a2-ray24-angle-directions.md#the-two-exceptional-strips).

Put $w=a e_2-b e_1$ and choose
$$
          \zeta_j=(j^2-H)e_1+2j w,\qquad 1\le j\le J .
$$
The vectors $w,e_1$ are orthogonal for $A$ and $A(w)=aH$.
Thus
$$
 A(\zeta_j)=a(j^2+H)^2,\qquad
 |\zeta_j|\le t\sqrt{a/31}(j^2+H)\le z L^{210}<z^{1.001}.
$$
The parameter $(j^2-H)/(2j)$ increases strictly on the positive
half-line. The projective directions are therefore distinct.
Passing to primitive representatives preserves (1) up to the
same scaling of the two square roots. We use the unreduced
vectors in the estimates.

## A linear bound for every rival exponent

For each $j$ the first square of (1) is a Pell equation with
the same real quadratic field $\mathbb Q(\sqrt a)$.
The [regulator estimate and inequality (4)](a2-ray24-angular-effective.md#uniform-estimate-and-applications)
give, for its regulator $R$,
$$
 R\le140\sqrt a\log(200\sqrt a)<10^6,\qquad
 e\log 10<\max(100\mathcal U,3\cdot10^5 R\mathcal L),
$$
where $\mathcal U=\log\max(31,A,31P)$ and
$\mathcal L\le\log(31P)$. The regulator estimate uses the field
discriminant bound $4a$ in the class number calculation there.
The first inequality is deliberately rounded up. The exponent
bound is automatic for $e=1,2$. In all cases $\mathcal U<3L$, so
$$
                         e\le 10^{12} L .                     \tag{2}
$$
The uniformity in $j$ is important here. Bounding the regulator
by the size of $\zeta_j$ would lose this linear range.

## Polynomials to be excluded

For fixed $e\ne E$ in (2) take the binary quadratic
$F_e=A(10^e/2)^2-31P$. Its two eigenvalues are
$3264(10^e/2)^2-31$ and $31(10^{2(e-E)}-1)$.
It has two simple projective roots, disjoint from the roots of
$A$ since $P,A$ are not proportional and $A$ is positive definite.
The degree-two map $j\mapsto[\zeta_j]$ is ramified precisely over
$A=0$. Indeed its parameter is $(j^2-H)/(2j)$ and the two branch
values square to $-H$. Consequently each $F_e(\zeta_j)$ is a
squarefree polynomial of degree three or four. At $e=E$ the
form is exactly $n^2$, explaining the necessary exception.

At $e=E$ the opposite choice $N=-n$ would require a square value of
$$
                  F_* = Z^2-4f c t n .
$$
In the [rotated coordinates](a2-ray24-angle-integral.md#choosing-directions)
put $\gamma=5/(6t)$, $Y=C-hk>0$. Then
$$
 \begin{aligned}
 Z&=ftx+\gamma X y,\qquad n=(X x-Yy)/k,\qquad c=\gamma k y,\\
 F_*&=(ftx-\gamma X y)^2+4ft\gamma Y y^2 .
 \end{aligned}
$$
This is positive definite and is not proportional to $A$.
Comparing mixed and leading coefficients would require
$X^2+31k^2=CY$ since $ft/\gamma=C$. But
$119^2>(744/5)(744/5-5.39\cdot25/2)$.
Its pullback is again squarefree.

Finally use the polynomials $P,\Delta,a\Delta$ evaluated at
$\zeta_j$. Here and only here $a$ denotes the fixed value
$A(e_1)$, and $\Delta=D^2-4f^2 c^2 A$.
Their geometric roots before substitution are simple and disjoint
from $A=0$ by the [pencil calculation](a2-ray24-angle-joint-rank.md#local-corrections).
The resulting polynomials are squarefree of degree at most eight.
Excluding their square values gives $P$ nonsquare and
$\Delta\notin\mathbb Q^{\times2}\cup a\mathbb Q^{\times2}$.
These imply both marked-fibre assertions by the
[dihedral criterion](a2-ray24-angle-directions.md#a-single-marked-genus-one-curve-required-by-every-solution).
Indeed the two quadratic values $D\pm2fc\sqrt A$ have independent
square classes over $\mathbb Q(\sqrt A)$ by their product, and
$P>0$ is nonsquare even over $\mathbb Q(\sqrt{-31})$.
We separately discard the zeros of $c,n,Z,\mu$, at most eight
directions.

## A simultaneous square sieve

Each polynomial just listed has integral coefficients, degree at
most eight and coefficient sum below $\exp(10^{13}L)$. For the
size bound, the vector coefficients have lengths at most $10^{15}z$
by the estimates on $e_1,w,H$ above. The linear inputs
$c,\mu,n,Z$ have norms below $1000z$ and the only additional
large scalar is $10^{2e}\le\exp(5\cdot10^{12}L)$. For any one
of the squarefree polynomials the logarithm of the product of
primes dividing its leading coefficient or its resultant with
its derivative is below $10^{15}L$ by the Sylvester determinant
of size at most 15.

For completeness use the [square residue bound](a2-ray24-angle-joint.md#an-elementary-uniform-sieve-for-a-fixed-square-class)
for degree at most 14. At every remaining prime in
$(10^{16} L,J^{4/5}]$ at most $.61p$ residue classes can give
a square, including zero. With $Y_0=J^{4/5}$ the factorial
bounds there give
$$
 \sum_p\frac{\log p}{p}
    \ge\log Y_0-6-2\log(10^{16}L)-1
    \ge .71\log J .
$$
For the last inequality use $\log J\ge100\log L-1$,
$\log L>15$ and $\log 10<2.31$. As in that sieve,
if $M$ of the indices give a square then
$$
       M\left(\sum_p\frac{\log p}{.61p}-\log J\right)
          \le Y_0\log Y_0 .
$$
This follows by multiplying the nonzero differences between pairs
of indices and counting pairs agreeing modulo each prime.
Thus $M\le 6 J^{4/5}$. The total discarded count is bounded by
$$
              8+6(10^{12}L+4) J^{4/5}<J^{17/20},
$$
using $L>5500000$. All remaining directions give exactly (1)
with the asserted parameter and signs.

The [exact checks](../checks/ray24/angle_agent_integral.py)
verify the fixed-field parametrization, opposite-sign form,
and quantitative comparisons.
