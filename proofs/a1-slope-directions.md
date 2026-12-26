# A1. Finitely many limiting directions away from zero

<a id="statement"></a>

## 1. The unconditional statement

Take the [pure equal-prefix family](a1-moving-slope.md#result)
with $\delta>g$. Put $D=\gcd(j,H-a_3)$ and fix an upper bound
for
$$
 g+e+1-\delta+D .
$$
For each fixed $\eta>0$ the set of possible limits of
$k/\delta\ge\eta$ along lifts with $\delta\to\infty$ is
**finite and consists of rational numbers strictly below $1/2$**.
Furthermore for any fixed integers $p_0,q_0>0$, $A>0$, the strip
$$
 |q_0 k-p_0\delta|\le A \tag{1}
$$
contains only finitely many lifts under the same boundedness
assumption. Thus at every positive limiting slope the discrepancy
from the corresponding exact ray must grow without bound in
absolute value.

The constants and the finite set are ineffective. We leave
open sublinear growth of $k$ and unbounded sublinear discrepancy
at the exceptional rational limits. The hypothesis on $D$ concerns
only one of the two signs of the sphere. The proof is independent
of the [conditional finite-cover argument](a1-pure-torus.md).

The new step is a choice of bases on a growing space of
monomials. The loss from the two moving affine coordinates
is proportional to $1-k/\delta$. The conic relation saves
the full leading coefficient in this comparison.
We then use local expansions away from the finitely many
directions at which exponents of a discriminant tie.

### Coordinates

It suffices to fix $G,N,h$ and an upper bound on $D$,
since there are finitely many choices by
[the notation for the slope bound](a1-moving-slope.md#result).
Write $m=10^{e+1}$, $Z=10^k$, $S=m/Z$,
$\ell=e+1$ and $\lambda=k/\ell$. The
[strict half-slope bound](a1-moving-slope.md#result) allows us
to assume
$$
 \eta'\le\lambda\le1/2-\eta'
$$
for some $\eta'>0$ and all sufficiently long lifts under
consideration. We use $P=p/Z$, $u,v$ from
[(2)–(4) of the moving-depth proof](a1-moving-slope.md#coordinates).

Here the denominators of $u,v,p$ are bounded by a constant.
Indeed $D^2 V_0$ is integral and $G,N,h$ are fixed.
The denominator of $P$ is bounded too by $P=X-S(u+v)$.
The [gap estimates](a1-moving-slope.md#gap), with all
coefficient bounds now constant, give
$$
 |u|\ll Z,\qquad |P|\ll S/Z,\qquad |v|\ll1.
$$
The second line of (4) there forces $v\ne0$ for large $\ell$
since $T=O(Z+S)$, $Z,S=o(m)$ and $a_3\gg m^3$.
Hence there are only finitely many $v$ to consider.
Fix one such value. Use the homogeneous quadratic forms from
that argument to write
$$
 f(S,Z,P,u)=
 (S(u+v)+P)^2+\mathcal D(u,v,ZP)
       +SZ\mathcal B(u,v,ZP)+(SZ)^2 v^2=0 . \tag{2}
$$

### The conic and its coefficients

Over $\mathbb Q(S,Z)$ this is an absolutely irreducible
conic in $P,u$. The same is true after a substitution
$$
 S=c T^a,\quad Z=d T^b,\qquad c,d>0,\quad a,b>0 \tag{3}
$$
with rational coefficients and integral exponents.
Indeed homogenize by letting $v$ vary. The change from
$P,u,v$ to the original $x,y,U$ is invertible at $SZ+1\ne0$,
$Z\ne0$. To check, first change to $L,\mu,U$ using
[(2)–(4)](a1-moving-slope.md#coordinates) and the nonzero
coefficient of $p$ in $T$ there. Then at fixed $U$ the
two original linear forms
$$
 a'=j(hL-\mu)-L-2U,\qquad b'=2a'+j\mu+L
$$
have determinant $j(SZ+1)$ in $L,\mu$. They recover $x,y$
by the same formulas as in that proof. The quadratic equation
is the [pure conic](a1-pure-torus.md#statement), which has
rank three for sufficiently large positive $S,Z$ by its
displayed determinant. This use of the determinant is purely
algebraic. Dehomogenizing at a fixed $v\ne0$ gives (2).

The polynomial is primitive in $P,u$ over the polynomial
ring of the parameters. In two parameters the coefficient
of $P^2$ is $1+c_1 Z^2$ for a constant $c_1$, whereas the
coefficient of $u^2$ is monic of degree two in $S$.
For (3) no specialization $T\ne0$ can make the conic form
identically zero. At $SZ+1\ne0$ the coordinate change is
invertible and the original form has a nonzero term
$-2(M/G)yU$. At $SZ+1=0$, $j=0$, the two forms
$a',b'$ become independent of $\mu$ at fixed $L,U$.
But $V_0=-2hU+SZ(hL-\mu)$ still has nonzero
$\mu$-coefficient, so $x^2+y^2-UV_0$ is nonzero as a form.
At $T=0$ the coefficient of $P^2$ is one.
This proves primitivity. In both settings we have the
crucial specialization
$$
 f(0,0,P,u)=P^2+\mathcal D(u,v,0)>0
       \quad(P,u\in\mathbb R) \tag{4}
$$
by [(5)](a1-moving-slope.md#coordinates).

<a id="bases"></a>

## 2. A fixed finite set of further relations

The following argument works with parameters $S,Z$ or
with one parameter $T$ in (3) when $T$ runs through positive
integral powers of 10. Denote the parameter tuple by $\mathbf t$
and its dimension by $s$. The ring in the parameters and
$P,u$ is over $\mathbb Q$. For fixed integers $d\ge2$ and
$n$ large take the monomials
$$
 \mathbf t^\alpha P^i u^j,\qquad
 0\le\alpha_l\le n,\quad i+j\le d . \tag{5}
$$
Write $a_l$ for the degree of $f$ in parameter $t_l$.
In the quotient by $(f)$, all relations among this list
are obtained by multiplying $f$ by the list with parameter
bounds $n-a_l$ and degree bound $d-2$. This follows by
additivity of each of the degrees in a product. These
multiples are independent as polynomials.

At infinity give a parameter monomial the weight
$`\ell^{-1}\log_{10}(\mathbf t^\alpha)`$ and add
$i(1-2\lambda)+j\lambda$. In case (3) the fixed constants
affect the bounds only by $O(1/\ell)$. The weight times
$\ell$ bounds the base-10 logarithm of the absolute value
from above up to a bounded term. At 2 and 5 use the same
parameter weight with **zero** weights for $P,u$. This
time the weight times $\ell$ is a lower bound up to a
bounded term for the corresponding valuation.

At infinity delete the leading monomial of each multiple,
using **largest** weight. At the two finite places use the
**smallest** weight instead. Break ties in each ordering
by a fixed lexicographic order. Each deletion gives a basis
of the same quotient space on (5), since shifts preserve the
ordering and the leading monomials of the multiples are
distinct. In particular the changes of basis are fixed
rational matrices once the choices of leading terms have been
made. There are only finitely many choices. The weight of the
term deleted from $f$ itself is at least $2-O(1/\ell)$ at
infinity by $(SZ)^2v^2$ and zero at the two primes by the
coefficient of $P^2$ at the origin. In the one-parameter
case the pure parameter term $(SZ)^2 v^2$ still has strictly
higher parameter degree than the other terms free of $P,u$.

Put
$$
 R(d)=\binom{d+2}{2},\qquad W(d)=(1-\lambda)\binom{d+2}{3}.
$$
For each parameter monomial these are the number of choices
of $i,j$ and the sum of their extra weights at infinity.
Evaluate the surviving basis at infinity as the coordinate
vector, and use the other bases as linear forms on it at
2 and 5. The logarithm of the product over all the places
and forms, divided by $\ell\log 10$, is at most
$$
 (n+1)^s W(d)-
  \prod_l(n+1-a_l)\big(W(d-2)+2R(d-2)\big)+o(1). \tag{6}
$$
Indeed the parameter weights of the original list cancel by
the product formula, and the shifts of the deleted terms
cancel in exactly the same way. Only the extra weights and
the gain from the leading terms of $f$ remain.

The coefficient of $n^s$ in this bound is
$$
 (1-\lambda)d^2-d(d-1)=d-\lambda d^2 .
$$
Choose $d>1/\eta'$ and then $n$ large and fixed. The result
is strictly negative uniformly in the stated range.
The coordinates have bounded common denominator and logarithmic
height $`O_{n,d}(\ell)`$. After clearing the denominators and
dividing out common integral content, the product bound
remains exponentially small. Thus the ordinary
[nonarchimedean Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)
puts the vectors in finitely many proper rational subspaces.
Bounded primitive vectors give only finitely many directions
and may also be included. This is the fixed-coefficient form
of the [product argument](a1-two-denominators.md#subspace).

Consequently all sufficiently long solutions satisfy one of
finitely many further rational polynomial relations that are
nonzero modulo $f$. For each choice the fibre over the generic
parameter point is zero-dimensional or empty, by primitivity
and irreducibility. Outside a proper algebraic subset of the
parameter space, $P$ and $u$ therefore each satisfy one of
finitely many fixed nonzero polynomial equations over the
parameter field. For instance eliminate the other variable by
the resultant and discard the common zero set of its
coefficients. A nonzero constant resultant rules out that
case away from its zero set.

<a id="expansion"></a>

## 3. Expansions over the powers of 10

Here we give the detail needed to use algebraicity from
Section 2. In two parameters take a sequence for which the
ratio $\lambda$ converges in the given interval. First assume
that for every nonzero integral pair $(a,b)$,
$$
 |a\log_{10}S+b\log_{10}Z|\longrightarrow\infty . \tag{7}
$$
After a subsequence we may assume each such combination has
a fixed eventual sign. Distinct monomials then have separated
sizes, so no fixed nonzero polynomial in $S,Z$ can vanish
infinitely often. This separation requires no linear lower
bound in $\ell$. For the one-parameter case the analogous
property is automatic.

Take any one of the fixed polynomial equations for a coordinate
$y\in\lbrace P,u\rbrace$. Pass to a subsequence fixing the equation,
and take a squarefree polynomial in $y$ with the same roots
over the rational function field. We may discard the finitely
many exceptional equations in the parameters arising in these
operations by (7). Clear denominators and denote by $a$ its
leading coefficient and by $D_0$ its nonzero discriminant.
In two parameters mark the directions in the positive
quadrant in which **two different monomials in $a$ or two
in $D_0$ have equal weights**. These give a finite list
of rational values of $\lambda$. Take the union of these
lists for the finitely many equations of Section 2, for both
coordinates. In one parameter there are no marked directions.

Suppose the limiting direction is unmarked. We show that
$y$ admits, to arbitrary exponential accuracy at infinity,
a finite expansion in rational powers of the parameters
with fixed algebraic coefficients. In two parameters choose
two integral vectors $(a_1,b_1),(a_2,b_2)$ of positive
coordinates enclosing the limiting direction strictly
between their rays in the $(\log S,\log Z)$ plane.
Choose them sufficiently close that the same unique terms
of $a,D_0$ dominate on the entire closed sector. Write
$$
 S=\xi_1^{-a_1}\xi_2^{-a_2},\qquad
 Z=\xi_1^{-b_1}\xi_2^{-b_2}.
$$
The $\xi_i$ at our points are positive rational powers of 10,
with bounded exponent denominators, and satisfy
$10^{-C\ell}\le \xi_i\le10^{-c\ell}$ for fixed positive
$c,C$. In one parameter simply use $\xi=1/T$.

Under these substitutions $a,D_0$ are each a Laurent monomial
times a polynomial nonzero at the origin. Divide the equation
by $a$ and multiply the unknown by a sufficiently high power
of $\prod_i \xi_i$ to obtain a monic polynomial whose coefficients
are holomorphic near the origin. Its roots are bounded by
the root bound, and the discriminant is nonzero on a product
of sufficiently small punctured discs. Continuation permutes
the roots there. Replacing each $\xi_i$ by $\zeta_i^q$ with
$q$ the factorial of the degree kills these permutations,
since loops about the individual axes generate the fundamental
group. The branches are now bounded, single-valued holomorphic
functions on the product of punctured discs and extend across
the axes by the removable singularity theorem, or by the
Laurent expansion on that product.

All the Taylor coefficients are algebraic numbers. Indeed
the monic equation has power series coefficients over
$\overline{\mathbb Q}$, and applying automorphisms of
$\mathbb C$ over $\overline{\mathbb Q}$ term by term gives
at most as many distinct formal roots as the degree. A
transcendental coefficient would have infinite orbit, by
extending it to a transcendence basis. Undo the multiplication
of the unknown. For any fixed $c_0>0$, a sufficiently long
but fixed Taylor truncation gives one of finitely many sums
$$
 y=\sum_i c_i M_i + O(10^{-c_0\ell}), \tag{8}
$$
where $c_i$ are fixed algebraic numbers and $M_i$ are
monomials in fixed roots of the parameters. This follows
from the two exponential bounds on $\xi_i$ and the convergence
of the series on a fixed smaller polydisc.

Fix the residue classes of the parameter exponents modulo
a common denominator of these monomials. Absorbing fixed
algebraic constants in the $c_i$, the $M_i$ are now rational
powers of 10 **with integral exponents**, possibly negative.
Combine duplicate monomials and fix the sum by a subsequence.
Take the vector of $y$ and these monomials. Use the coordinate
forms at 2 and 5 and replace the $y$ coordinate at infinity
by the difference in (8). The product for the monomials
alone equals one. The two finite absolute values of $y$ are
bounded by its bounded denominator, and the total product
is exponentially small. Clearing powers of 2 and 5 in the
vector has no effect on the product, and the remaining
denominators are bounded. The logarithmic height is $O(\ell)$.
Thus the same Subspace Theorem, with fixed algebraic forms
at infinity, gives a fixed rational linear relation on a
subsequence. One may take rational relations on rational
vectors by taking components in a field basis. If the sum
is empty, exponential smallness gives $y=0$ directly.

The monomials alone admit no such relation by (7).
Consequently $y$ is exactly a rational Laurent polynomial in
divided powers on a subsequence. This holds simultaneously
for both $P$ and $u$. In either expression all monomials have
nonnegative **limiting** weight. Otherwise the unique term
with smallest exponent eventually gives a dyadic valuation
tending to minus infinity, by separation of the exponents.
This contradicts the bounded denominators.

<a id="rays"></a>

## 4. Specialization and the strips

Insert the exact Laurent polynomials into (2). It holds
identically in the divided powers by (7). In two parameters
let $S,Z$ tend to zero as positive real powers of a variable
tending to zero, with exponents $1-\lim\lambda,\lim\lambda$.
The divided powers are understood with the same fixed
scalings as in (8). The Laurent polynomials have finite
limits by the nonnegative limiting weights. We obtain a
contradiction to (4). In the one-parameter case use $T\to0$
in (3) for the same conclusion.

It remains to consider sequences violating (7).
Then along a further subsequence some nonzero integral
linear combination of $\ell-k$ and $k$ is constant.
Since both grow linearly in $\ell$, they lie on a single
arithmetic ray with positive direction vector. This gives
exactly (3), with $T$ a power of 10, so the one-parameter
argument rules it out. In particular every strip (1) is
finite, since $e+1-\delta$ is bounded. In all other cases
only the finitely many marked rational directions remain.
The replacement of $\ell$ by $\delta$ preserves these
limiting ratios. This proves the statement.
