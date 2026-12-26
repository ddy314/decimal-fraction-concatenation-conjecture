# The signed class with no input order

Use the [signed zero fibre](a2-ray24-signed-fibre.md) of
$T=100(x^2+31)/p(y)$, on the smooth normalization $C$ of a
geometrically irreducible integral equation $F$ of total degree $d$.
Assume $x,y,T$ are nonconstant. Write
$$
 D=D_+-D_-,\qquad g=g(C),\qquad b=1+\log\|F\|_1 .
$$
As before $K=\mathbb Q(s)$, $s^2=-31$. The class $[D]$ is a
$K$-point of the Jacobian $J$ and $\overline{[D]}=-[D]$.

**Theorem.** Torsion of this class is decidable. If it is torsion
of order $n$, including $n=1$, then at any candidate on the curve
$$
 \begin{aligned}
 n&\ll_d b^g,\\
 \log z&\ll_d n b(1+\log n)^2
         \ll_d b^{g+1}(1+\log b)^2 .                         \tag{1}
 \end{aligned}
$$
The constants are effective. No order bound or equation for a
principal multiple is required from the input. If only the first
degree $a$ is fixed, the [shape theorem](a2-ray24-spectra-both-shape.md)
either gives $\log z\ll_a b$ already or forces $d=2a$. Thus the
constants in (1) can be taken to depend on $a$ alone.

There are three quantitative issues. The involution saves a factor
of two in the exponent of the elementary reduction bound for $n$.
We construct the principal function as a product of $n$ factors of
**bounded** degree and log height $O_d(b)$ each. Finally we keep the
degree of the polynomial in the two-logarithm estimate independent
of $n$.

## Finding a good prime

We record how to arrange all model bounds needed here, including on
singular plane inputs. In this note bounded means bounded effectively
in $d$ alone, and a small list has bounded length and absolute affine
logarithmic height $O_d(b)$. For the moment we can work over a bounded
extension. Resolve the plane curve by blowing up singular geometric
points of its strict transforms. A blowup at multiplicity $m\ge2$
lowers the arithmetic genus by $m(m-1)/2$, by adjunction on the blown
up surface. Thus there are at most $(d-1)(d-2)/2$ centres. The
calculation uses only bounded affine charts, changes of coordinates,
substitutions and divisions by exceptional factors. The centres
at each stage form a finite set given by bounded equations and
inequations. Their coordinates are small by
[elimination in bounded systems](a2-ray24-ramified.md#bounded-constructions).
One can also use projective embeddings of the blowups by the graph
of projection from each centre, with Segre embeddings after each step.
The resulting smooth model, the map to the plane and the points in
the signed fibre all have bounded descriptions with small coefficients.

Here and below geometric statements made in such charts can be checked
by polynomial conditions. For example regularity of a rational
function of bounded presentation and a specified order bound at a
point are tested by expanding numerator and denominator in a local
parameter. On a smooth affine chart choose a nonsingular Jacobian
minor and solve successively for the finite jets. Bézout bounds the
order that has to be checked for a nonzero section. Denominators
and changes of charts are included in the conditions.

There is an integer $B\ne0$ with $\log|B|=O_d(b)$ outside whose
prime support the curve has good reduction over $\mathbb Q$.
Here are details of the specialization. Include in $B$ the
discriminant of a common normal field of definition of the centres,
the denominator norms of the chart data, and norms of nonzero
coordinates needed for the distinctness of the centres, the charts
and their multiplicities. These have the asserted cost by bounded
degree and height. Group centres at a given stage into the full
Galois-stable reduced singular locus. Outside the excluded primes
they extend as disjoint sections over an unramified extension and
their union descends as a finite étale centre. Blow up these unions.
In the charts, division by the same exceptional powers gives flat
strict transforms, since the residual equations do not vanish
identically on the exceptional curves. Exclude also primes at
which the plane equation becomes geometrically reducible or the
final charts have singular points. For the former use the finitely
many systems for a nontrivial factorization with normalized factors,
and for the latter the Jacobian criterion on the charts. All are
empty systems in characteristic zero after inequations are written
using inverse variables. A Nullstellensatz identity for each with
bounded degrees and small coefficients suffices. The degree bound
can equally be obtained by searching successive degrees and using
quantifier elimination to test sufficiency for all systems of the
fixed sizes. Termination follows by compactness for algebraically
closed fields of characteristic zero. After the degree bound, solve
the identities by linear algebra. Exclude their denominator norms.
The special strict transform is then smooth and geometrically
integral, since it is birational to the irreducible plane reduction
and has no exceptional component. This gives the claimed model and
the bound on $B$.

Take an odd prime $p\nmid31 B$ with $p\ll_d b$, using the elementary
Chebyshev lower bound on $\sum_{p\le t}\log p$ for large $t$.
The Jacobian has good reduction, and
[reduction is injective on torsion](https://websites.umich.edu/asnowden/teaching/2013/679/L19.html)
at either place of $K$ above $p$, since the absolute ramification
index is $1<p-1$. Put $\chi=(-31/p)$ and let $\Phi$ be the
$p$-power Frobenius of the reduction. The reduction of $[D]$ lies in
$\ker(\Phi-\chi)$ even at inert primes. In particular
$$
                   n\mid |P_{\Phi}(\chi)|\le(1+\sqrt p)^{2g}. \tag{2}
$$
Indeed the isogeny is separable by its differential. Use the
characteristic polynomial and
[Weil's bound, Milne II section 1, Theorem 1.1](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=81).
The polynomial is computable by finite field point counts.
Testing whether $|P_{\Phi}(\chi)|D$ is principal now decides torsion,
and taking a gcd over additional good primes only shortens the test.
For example one can use the four integrality conditions in the
[signed fibre construction](a2-ray24-signed-fibre.md#controlling-the-function-including-its-denominators).

## Small representatives of the whole cyclic group

For every $j$, the class $j[D]$ has a representative
$$
            D_j=R_j-mP_0,\qquad R_j\ge0,\quad\deg R_j=m,      \tag{3}
$$
where $P_0$ is a fixed small geometric point, $m$ is bounded,
and the support coordinates of **each** $R_j$ have joint
logarithmic height $O_d(b)$. The implicit constant is independent
of $j,n$. It is enough to work over $\overline{\mathbb Q}$.
Take $m=1+(d-1)(d-2)/2$ and use Riemann–Roch. We give the
height argument because a direct search for a function of divisor
$nD$ with $n$ as part of the input need not preserve linear
dependence on $n$.

First, linear equivalence for divisors of bounded degree on this
model is a bounded polynomial test, and a witness function can
be given by a ratio of bounded degree plane polynomials. Here is
one way to see the degree bound. Project by a generic bounded
integral linear coordinate $t=x+c y$ with complementary plane
coordinate $v=y$. Choose $c$ avoiding all points at infinity
as projection centres. The plane equation is then monic in $v$
after constant division. For a function with pole divisor of
degree at most $M$, multiply by a polynomial in $t$ of degree
at most $M$ killing all finite poles, using each pole order as
exponent. Take the traces against $1,v,\ldots,v^{d-1}$.
They are polynomials in $t$ of bounded degree by the bound at
infinity. The nonsingular trace matrix gives the asserted rational
presentation. Conversely the divisor of such a presentation can
be tested on the smooth model by the jets described above, including
the condition that there be no poles elsewhere. The test uses
quantifiers over the ground algebraically closed field.

Consider projective coordinates for divisor classes of the form
$[R-mP_0]$. We need only the following data.

* A polynomially described graph on $C^m$ assigning a unique
  projective point to each ordered tuple. Two tuples have the same
  image exactly when their sums are linearly equivalent.
* Equations for its closed projective image and homogeneous quartics
  on the ambient projective space giving doubling, with no common
  zero on the image. That they give doubling can be tested on pairs
  of tuples by the same equivalence test.

Such data exist over any algebraically closed field of characteristic
zero. Use the [Abel map and the theorem of the cube](https://www.jmilne.org/math/CourseNotes/AV.pdf)
(Milne III sections 2–5 and I Corollary 5.4). Embed the Jacobian by
a sufficiently high power of a symmetric very ample bundle $L$.
In the original embedding $[2]^* L^h=L^{4h}$, and for large $h$
every section of $L^{4h}$ is a restriction of a form of degree
$4h$ by Serre vanishing. In the $h$-th Veronese embedding such
forms are quartics. This also works for the trivial Jacobian.

For clarity, the sizes of these data admit an effective uniform
bound even without formulas for theta functions. For each proposed
size, existence of such data is a first-order assertion, with the
coefficients as unknowns. Use successively larger bounds on the
ambient dimension, numbers and degrees of equations. Closed image
means that the given equations cut out exactly the image, verified
by quantifying over projective points. The models and the choices
of centres above can themselves be given by bounded tests on the
plane input. Require the assertion for every such input and use
quantifier elimination. If the search did not terminate, compactness
would give an algebraically closed field of characteristic zero
and a single input with no such data of any size, contradicting
the construction. Once a size is fixed, bounded elimination gives
data with small coefficients. This argument is for effectivity
and makes no claim of a short search.

Write $H(P)$ for the absolute logarithmic projective height in
these coordinates and $Q$ for the quartic map. The lack of a
common zero gives
$$
                      H(Q(P))\ge4H(P)-O_d(b).
$$
Indeed express a bounded power of each coordinate in the ideal of
the quartics and the image equations, using homogeneous identities
of bounded degree with small coefficients as above. Evaluate them
place by place at a coordinate of maximum modulus, and sum. Apply
the inequality to a point of maximum height in the cyclic group
generated by $[D]$. Doubling stays in that group, so the maximum
is $O_d(b)$. Solving the graph equations for a tuple above each
point proves (3). In this last step the parameter coordinates
only need to have small **absolute heights**, since elimination
and the absolute root bound are independent of the degree of their
field. In fact the field degrees of the multiples are also bounded
over the field of the graph data and $D$, by uniqueness and
Galois equivariance.

## A product with linear height cost

Take $D_0=D_n=0$. For $0\le j<n$ choose $f_j$ with
$$
                  (f_j)=D+D_j-D_{j+1}.
$$
The bounded test for principal divisors now gives such $f_j$
with bounded degree presentations and log height $O_d(b)$.
Consequently $G=\prod f_j$ has divisor $nD$.

Here are details on heights of the resulting equations. Over
each of the two base variables
$$
      t=1/T,\qquad u=y(x+s)^d+\ell/(x-s)+\ell^2 T
$$
of the [signed fibre proof](a2-ray24-signed-fibre.md#controlling-the-function-including-its-denominators),
fix a bounded power basis for the function field. The minimal
polynomial and the expressions of $x,y$ in the basis have small
coefficients and bounded degrees. This follows by the same trace
construction there, or by eliminating $x,y$ with the base variable
and a separating linear combination of $x,y$. For each $f_j$,
multiplication in either basis is a matrix over the corresponding
rational function field with bounded degrees and small coefficients,
by ordinary fixed-size matrix inversion. The same holds for the
reciprocal and for factors of $T^{\pm1}$.

Using a common polynomial denominator in each matrix, a product
of $n$ such matrices has numerator and denominator degrees $O_d(n)$
and joint log height $O_d(nb)$. At finite places use the maximum
coefficient norm, and at infinite places the sum norm including
all entries. These estimates hold in a common extension of any
degree, by absolute normalization. Cancellation of polynomial
content costs $O_d(n)$ more by multiplicativity of Mahler measure
and the univariate coefficient bound.

Normalize the coordinates of $G$ in the basis over $K(t)$ by
cancelling common polynomial content, making the denominator monic
and scaling one nonzero numerator coefficient to one. All these
operations cost $O_d(nb)$ in log height. In particular the scalar
used in the last operation has this bound and can be included in
the second basis too. Uniqueness up to scalar of the function of
divisor $nD$ implies that the normalized $G$ is defined over $K$.
The log height of the constant $G\bar G$ is $O_d(nb)$ by multiplication
in the first basis. In the characteristic polynomials for
$$
     G,1/G\quad\text{over }K(t),\qquad
     G/T^n,T^n/G\quad\text{over }K(u)
$$
the coefficient denominators cancel to constants, by the pole
test of the signed fibre proof. Thus the monic equations have
bounded degree in the unknown, base degree $O_d(n)$ and joint
log height $O_d(nb)$. In particular they have a common integer
denominator with log size $O_d(nb)$, using the norm of the common
denominator ideal in $K$.

## Keeping the exponent out of the degree

A singular plane point has coordinates of bounded degree and
log height $O_d(b)$, giving (1) by $h(y)\ge\log z$. Otherwise
the candidate lifts to a rational point on $C$. Its value $G_0$
is finite and nonzero. With $\alpha=\pi^{2h}$, $E=3h+j$ and
$q=10^j$ as in the [fixed rotation](a2-ray24-compact-direction.md),
use the monic equations just obtained. At the selected places
above $2,5$, the value of $u$ has order at least $-1$, so
$v(G_0)=2nE+O_d(nb)$. The opposite places are controlled by
$G\bar G$. Away from $10$, $t=z^{-2}$ is a unit and the first
two monic equations bound the sum of the weighted absolute
orders by $O_d(nb)$. The complex contribution is bounded by
the norm constant. We obtain
$$
 \lambda=G_0(\bar\alpha/\alpha)^n\in K^\times,\qquad
 h_{\rm abs}(\lambda)\ll_d nb .
$$
In the monic equation over $K[t]$ substitute
$$
             t=Z^{-2},\qquad G=\lambda q^{2n}W Z^{-2n}.
$$
After clearing denominators and removing a common $Z$ power,
specialize at $Z=0$. The resulting nonzero polynomial $P(W)$
over $\mathcal O_K$ has **bounded degree**, log coefficient sum
$O_d(nb)$, and
$$
                       v_5(P(\pi^{4hn}))\ge E
$$
at the unit place of $\pi$. This uses only one power of $Z$ in
the precision. A constant polynomial gives (1) by norms.

For completeness, apply the [two-logarithm argument](a2-ray24-gram-elimination.md#a-polynomial-at-a-power)
with exponent $4hn$. Unless $E\ll_d nb$ already, a root $\beta$
of bounded degree and height $O_d(nb)$ has
$v_5(\pi^{4hn}-\beta)\gg_d E$. It is a unit, and equality of the
two numbers is ruled out by their heights. As in that argument a
distinct local conjugate is ruled out by the product formula. In
the dependent case, descent by the relative norm and lifting the
exponent give $E\ll_d1+\log(nE)$, which suffices. In the independent
case use [Bugeaud–Laurent in Bugeaud, Proposition 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa80/aa8032.pdf#page=4)
with log height parameters a fixed constant and $C_d nb$,
respectively. The auxiliary exponent parameter is
$O_d(1+nE/(nb))$. Thus with $w=E/(nb)$ one gets
$$
                   w\ll_d (1+\log(1+nw))^2 .
$$
Since $\log(1+nw)\le\log n+\log(1+w)$, absorb the last squared
logarithm for large $w$. This proves (1).

## Two explicit order tests

Write $u=1/y$, $P=65975u^2+372000u-2214144$. On
$T A(u)=d_0$ with $A$ quadratic and $d_0\ne0$, set $Y=xuA$.
Then
$$
 Y^2=-31 f(u),\qquad f=A(u)\big(u^2 A(u)-d_0P/3100\big).
$$
For squarefree $f$ of degree six the signed class is twice
the difference of the two points at infinity, up to sign.
The twist by $-31$ has model $v^2=f$, with the two points rational.
For a good odd prime let $N_i$ count its smooth projective points
over $\mathbb F_{p^i}$. The group order on this twist is
$(N_1^2+N_2)/2-p$, since the degree-two Abel map contracts the
single canonical pencil and is otherwise one-to-one.

* For $A=((65975u+372000)^2-7)/(2\cdot2214144)$ and $d_0=6200$
  the gcd from good primes between 7 and 47 is 6. The principal
  multiples among its positive divisors are 3 and 6, agreeing
  with the [order-three identity](a2-ray24-signed-fibre.md#two-positive-genus-cases).
* For $A=u^2-30$ and $d_0=1$ the twist orders at $7,11,17,23$
  are $120,132,256,450$, with gcd 2. Neither the first nor the
  second multiple is principal. Thus the signed class has
  **infinite order** even on a curve of the exceptional first
  degree two with $k^2-30z^2=1$.

The [order verifier](../checks/ray24/signed_order.py) uses the
following exact test. To make $l$ times the difference principal
would require a nonconstant polynomial $R+vS$ on the smooth
affine curve with a zero of order $l$ at one infinity and a pole
of order $l$ at the other. The involution bounds
$\deg R\le l,\deg S\le l-3$. After cancelling the polynomial
part by $R$, just the coefficients of $u^{-1},\ldots,u^{1-l}$
in $vS$ must vanish. Conversely a nonzero such $S$ suffices by
degree. Normalizing the leading square of $f$ has no effect.

The second example is a test of the geometric hypothesis. It
does not give a ray solution. The theorem still needs an equation
through the input point, and it does not treat a general class
of infinite order.
