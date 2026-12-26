# The arithmetic height contributed by the constant parameter

Assume a legal point with $z=10^E$, $E\ge2418706$, and put
$L=\log z$. Consider either angular lattice, with second minimum
$T_2$. Use the [elliptic model, its points and arithmetic height](a2-ray24-angle-integral.md).
Write $K=\mathbb Q(\sqrt{-31})$ and let $h_g$ be the
[geometric canonical height](a2-ray24-angle-joint-rank.md#heights-and-the-full-groups).

**Theorem.** There are at least $\lfloor L^4\rfloor/2$ distinct
rational directions of length at most $10^8 L^4 T_2$ on which
simultaneously for **all** sections
$H=m\mathcal P+l\mathcal Q+\epsilon\mathcal T$ over $K(r)$,
$$
 \boxed{\quad
  \widehat h(H_{\rm sp})
     = h_g(H)\log T_2+2m^2\log z
           +O\big((m^2+l^2)\log L\big).\quad}                  \tag{1}
$$
Here $\widehat h$ is the absolute arithmetic height in the
duplication normalization, $H_{\rm sp}$ denotes specialization,
$h_g(H)=3m^2+l^2/2$, and the implicit constant is absolute and
effective. The error is uniform in the two minima, the exponent
and the coefficients of the section.

In particular the two diagonal entries are
$2\log z+3\log T_2+O(\log L)$ and
$\tfrac12\log T_2+O(\log L)$. The parameter of the original
section contributes a separate term even for a single solution.
The proof computes the finite losses arithmetically, including
primes where the geometric singular fibres become indistinguishable.

## Choosing a real arc with small lattice coordinates in one direction

Use the arc in the [choice of directions](a2-ray24-angle-integral.md#choosing-directions),
where the rescaled discriminant is bounded below by an absolute
constant. On this arc at a vector of norm $T$,
$$
 A,\ |B|\asymp T^2,\quad |c|\asymp T,\quad
 |Z|\asymp zT,\quad |\mathfrak D|\asymp T^{24},
 \qquad\mathfrak D=b^2(a^2-4b).
$$
For $Z$ use $Z=ftx+5X y/(6t)$ in the rotated axes and
$|y|<T/500$. All comparison constants are absolute.

Take a Euclidean Gauss-reduced basis $e_1,e_2$ of the lattice and
put $J=\lfloor L^4\rfloor$. Round the vector of length
$10^7 JT_2$ with $x>0$, $y/T=1/1000$ to a lattice vector
$a_0 e_1+b_0 e_2$, taking $b_0=1$ if it rounds to zero.
Use
$$
          \zeta_j=(a_0+j)e_1+b_0e_2,\qquad 1\le j\le J .
$$
The total error is at most $(J+3)T_2$, and the second coordinate
has $0<|b_0|\le 10^8 J$ by the angle of the reduced basis.
The directions are distinct, stay in the arc and satisfy
$\log T=\log T_2+O(\log L)$. Nonprimitive vectors are allowed,
since scaling a vector amounts to an isomorphism on the elliptic
model and does not affect the canonical height.

## The finite losses outside a fixed set of primes

In the lattice basis write the forms in independent variables $i,j$.
The abscissas of $\mathcal R=\mathcal P+\mathcal T$ and
$\mathcal Q$ are $A Z^2$ and $-31 A c^2$. Start with the pair
$(x,1)$ and use the homogeneous duplication pair
$$
       F(X,Y)=((X^2-bY^2)^2,4XY(X^2+aXY+bY^2)).
$$
After each step remove the common homogeneous factors over
$\mathbb Q[i,j]$. The successive factors through step four, up
to nonzero constants, are
$$
\begin{array}{c|cccc}
 &1&2&3&4\\ \hline
 \mathcal R & A^2&1&1&1\\
 \mathcal Q & A^2 c^4 P^2&c^8&1&1 .
\end{array}                                                    \tag{2}
$$
Indeed $\mathcal R$ meets only the two nodes over $A=0$. Over
$P=0$ it differs from the nonsingular section $\mathcal P$ by
the nonsingular point $\mathcal T$, and at $cB=0$ its abscissa
is a unit. At $\mathcal Q$ use the [local correction calculation](a2-ray24-angle-joint-rank.md#local-corrections).
The order two of the abscissa at $c=0$ becomes four upon doubling,
so the common orders there are four and eight. At $P=0$ the
common order in step one is two, and the double has nonsingular
reduction. At each zero of $A$ both sections have common order
two in the first step only. No further common factors occur.

There is a nonzero integer $M$ with $\log |M|=O(L)$ such that
outside its primes evaluations on primitive local vectors in the
lattice basis give exactly the losses in (2) and leave nonsingular
reduction after the third doubling. To construct $M$, take the
product of 2 and the nonzero resultants of the two entries after
each indicated cancellation, also including coefficient
denominators and any rational scalar factors cleared. Coprime
homogeneous forms of the indicated degrees have nonzero resultant,
including a constant entry by the usual constant-polynomial
convention. On reduction away from $M$ the normalized pairs
therefore cannot vanish simultaneously. In particular the fourth
step, with no factor removed, certifies nonsingular reduction of
the third double. The chord law, or the duplication formula on
the nodal and cuspidal reductions, keeps further doubles nonsingular.
The height bound for $M$ is effective: the input forms have bounded
degrees and coefficient sizes $z^{O(1)}$ since $T_2\le225z$,
and there are just four iterations. Exact polynomial division
uses boundedly many rational operations in bounded degrees, so
all resulting coefficients have logarithmic height $O(L)$.
The integer $M$ may be enlarged by $b_0$ at the same cost.

For a rational abscissa evaluated on the progression, let
$\lambda_p$ be the nonnegative loss at a finite prime, namely
$-g_p((x,1))$ in [the local height notation](a2-ray24-angle-integral.md#an-elementary-lower-bound-for-the-generator).
Here the original pair is integral with second entry one.
Away from $M$ all progression vectors are primitive at $p$.
Weighting (2) by $4^{-1},4^{-2},\ldots$ thus gives
$$
 \begin{aligned}
 \lambda_p(\mathcal R)/\log p &= \tfrac12 v_p(A),\\
 \lambda_p(\mathcal Q)/\log p &= \tfrac12 v_p(A)
                   +\tfrac32 v_p(c)+\tfrac12 v_p(P).          \tag{3}
 \end{aligned}
$$

## Controlling the primes of the resultants

At any prime the loss for an integral abscissa is at most
$\tfrac13 v_p(4\mathfrak D)\log p$. Indeed the one-step common
order at a primitive pair is at most $v_p(4\mathfrak D)$.
A pole has common order zero. For an integral $x$ put
$U=x^2+ax+b$, $V=x^2-b$. If $|x|_p<|b|_p$, then
$|V|_p=|b|_p$. Otherwise $|U|_p\le |x|_p$ and
$$
 |b^2(a^2-4b)|_p\le|x^2(a^2-4b)|_p
 =|(V+U)^2-4x^2U|_p\le\max(|V|_p^2,|xU|_p).
$$
Summing the geometric series proves the bound. Both right sides
of (3) are likewise bounded by $v_p(\mathfrak D)$.

We need that the content of $\mathfrak D$ in lattice coordinates
is bounded absolutely. The following details prevent a loss from
a whole vertical fibre.

* The content of $A$ is bounded by its [constant determinant](a2-ray24-angle-integral-isolation.md#directions-with-a-fixed-quadratic-field).
  For $c=125u$ the content divides $375$ since $u$ takes all
  integer values on the full lattice by primitivity of $g^2$,
  and the smaller lattice has index three.
* At primes outside $2,5$ the content of $P$ is bounded using
  $\det P=(75\delta_0 z)^2$, $\delta_0=1,3$. If $B$ vanishes as
  a form modulo a prime power then $P$ is congruent to the
  rank-one form $\mu^2$ there, so its determinant vanishes modulo
  that power at odd primes. At $2,5$ the integral coordinates
  $u,n$ are locally invertible. At $(u,n)=(0,1)$ the value of
  $P$ is a unit by $S P=n^2+h^2\mu^2$. At $(1,0)$,
  $B\equiv12\cdot93/k^2$ modulo 16 and modulo 5, by the identities
  in the choice of directions. This bounds both contents.
* Use a unimodular change to make $c=g j$ with $g$ its content,
  and write $D=D_0 i^2+D_1 ij+D_2 j^2$. If $p^h$ divides every
  coefficient of $\Delta$, then $p^{\lceil h/2\rceil}\mid D_0$.
  Hence modulo $p^{\lceil h/2\rceil}$,
  $4f^2 g^2 A\equiv(D_1 i+D_2 j)^2$. Its binary discriminant
  $-4(4 f^2 g^2)^2\det A$ is therefore divisible by that power.
  This bounds the content of $\Delta$ by the square of a fixed
  nonzero integer in absolute value.

These bounds and Gauss's lemma apply to the product $\mathfrak D$.
Let $G(j)=\mathfrak D(a_0+j,b_0)$ in lattice coordinates.
Reversing the integral translation and homogenizing show
$\operatorname{cont}(G)\mid b_0^{24}\operatorname{cont}(\mathfrak D)$.
Its logarithmic content is $O(\log L)$, so we may remove it.

For a primitive polynomial of degree at most 24 and any prime $p$,
factor it over an algebraic closure of $\mathbb Q_p$. By Gauss's
lemma the valuation at an integer argument is the sum of the
orders of the distances to the integral roots, counted with
multiplicity. There are no zeros at the progression points, and
$\log|G(j)|=O(L)$ there. For a fixed integral root, a distance
of order at least $k>0$ restricts $j$ to at most one residue
class modulo $p^{\lceil k\rceil}$. Bounding the order by the sum
of indicators of orders strictly above $0,1,2,\ldots$ gives
$$
 \frac1J\sum_{j=1}^J\ \sum_{p\mid M} v_p(G(j))\log p
    \ \ll\ \log L+\sum_{p\mid M}\frac{\log p}{p-1}
                     +\frac{L}{J}\#\{p:p\mid M\}
    \ \ll\ \log L .                                          \tag{4}
$$
For the last step use the factorial estimate for $p\le L$ and
$\log|M|=O(L)$ beyond $L$. Thus on at least half the directions
the error incurred by extending both formulas (3) to all primes
is $O(\log L)$.

## Adding the real place

The [real local bounds](a2-ray24-angle-integral.md#an-elementary-lower-bound-for-the-generator)
on the chosen arc give
$$
       g_\infty(\mathcal R)=2\log z+4\log T+O(1),\qquad
       g_\infty(\mathcal Q)=4\log T+O(1).
$$
Subtracting the finite losses gives (1) on the two generators,
since $\log A=2\log T+O(1)$, $\log|c|=\log T+O(1)$ and
$\log P=2\log T$. Finally the height pairing of the two points
is zero by conjugation over $K$. The parallelogram proof works
over $K$ by summing the local estimates with the usual absolute
weights, and torsion translates preserve canonical height. This
gives (1) for all sections without changing the chosen directions.

## Coefficient heights without specialization

A stronger error term is possible for the sections themselves.
Make one choice of angular chart
$$
                      \zeta(r)=r e_1+e_* ,
$$
where $e_*$ is the rounded vector above with $J=1$ and nonzero
second lattice coordinate. Thus $|e_*|\le10^8 T_2$ and the
change of lattice coordinates has nonzero determinant bounded by
$10^8$. In particular it changes any fixed-degree content bound
by at most an absolute factor, by the adjugate substitution.

For $v=U/V\in K(r)$ in coprime polynomials define $h_M(v)$ by
using the usual absolute coefficient height of the pair, except
that at each infinite place we take
$$
 \int_0^{2\pi}\log\max(|U(e^{i\theta})|,|V(e^{i\theta})|)
                  \frac{d\theta}{2\pi}
$$
instead of the logarithm of the maximum coefficient. Define
$\widehat h_M$ by the same duplication limit as before using
$h_M$ on the abscissa.

**Coefficient theorem.** On this one chart, for every
$H=m\mathcal P+l\mathcal Q+\epsilon\mathcal T$,
$$
 \widehat h_M(H)=2m^2\log z+
         (3m^2+l^2/2)\log T_2+O(m^2+l^2).                    \tag{5}
$$
For every section of the two squares with
$\rho=m\mathcal P+2l\mathcal Q$, $m$ odd, its actual parameter
satisfies
$$
 \boxed{\quad h_M(v)=m^2\log z+(\deg v)\log T_2
                              +O(m^2+l^2) .\quad}             \tag{6}
$$
The same estimate (6) holds for the ordinary absolute projective
height of the coefficients of the reduced fraction. All implicit
constants are absolute and effective. Neither estimate averages
over different exponents or assumes the existence of a second point.

### Product formula for the coefficient calculation

Use Gauss norms at finite places of $K$, and pointwise absolute
values on the unit circle at each infinite place with the above
probability measure. Take the usual normalized weights over the
places of $K$. For each irreducible polynomial $\pi\in K[r]$ let
$M(\pi)$ be the resulting sum of logarithmic norms of $\pi$
alone. It is independent of scalar factors by the number-field
product formula and is nonnegative by the leading coefficient
bound for Mahler measure. Give the horizontal valuation
$\operatorname{ord}_\pi$ logarithmic absolute value
$-M(\pi)\operatorname{ord}_\pi$. Factorization in $K[r]$ now
gives the product formula for every nonzero rational function.
A place with weight zero can simply be ignored. For a coprime
pair the horizontal terms of the projective height vanish,
which gives exactly $h_M$ above. Equivalently one can sum
$\log^+|v|$ over this product formula.

For a polynomial $F$ on the lattice homogeneous of degree $d$ in
the list $A,c,P,\Delta,\mathfrak D,Z$, its logarithmic Gauss
losses at finite places are bounded in total by an absolute
constant. This follows from the content calculation above and,
for $Z$, the [bound from its two determinants](a2-ray24-angle-joint.md#large-coprime-parts-of-the-denominators).
Its mean logarithmic magnitude on the unit circle is
$d\log T_2+O(1)$, with an extra $\log z$ for $Z$. Indeed the
value at $r=0$ gives the lower bound by Jensen's formula and the
triangle inequality gives the upper bound from the fixed chart.
For $M(F)$ we use the same convention as for $M(\pi)$.
In particular $M(A),M(P)=2\log T_2+O(1)$ and
$M(c)=\log T_2+O(1)$.

The duplication estimates above apply to these absolute values.
At the complex places take $R_0=C_0 T_2^4$ with a sufficiently
large absolute $C_0$ so that $|a/R_0|,|b/R_0^2|\le1$ on the
circle. The proof of (9) of the
[arithmetic calculation](a2-ray24-angle-integral.md#an-elementary-lower-bound-for-the-generator)
uses only absolute values, so also applies here. In particular
the difference between the local canonical function on $(x,1)$
and $\log\max(R_0,|x|)$ is bounded in absolute value by
$$
                 O(1)+\tfrac13\log^+(R_0^6/|\mathfrak D|).
$$
Its integral is $O(1)$ by the preceding bounds. The finite
Gauss losses are likewise $O(1)$ in total by the one-step bound
for $4\mathfrak D$, also valid at a pole. These estimates give
summable bounds on the tail of the duplication limit. The
horizontal terms have finite support among the factors of
$\mathfrak D$ for the one-step loss. Thus the limit exists and
is the sum of the local limits.

For clarity, the parallelogram argument still applies to this
product formula. The three homogeneous sum and difference
coefficients have no common geometric zero over $K(r)$. On each
of the four affine charts obtained by setting a unit coordinate
of each input equal to one, the polynomial ideal of the three
coefficients contains one. Clear the rational denominators of
such identities. Taking local absolute values on inputs of norm
at most one bounds the one-step height error by logarithms of
norms of these finitely many fixed coefficients and their
denominators, plus a constant at infinity. These are integrable
on the circle and vanish outside finitely many discrete places
when taken with positive parts. The two-root height comparison
uses Gauss's lemma and the usual complex quadratic estimate.
The resulting bounded error, which may depend on the curve,
disappears under duplication. Hence $\widehat h_M$ is quadratic
and invariant under torsion translations.

For $\mathcal R,\mathcal Q$ the complex contributions are
$2\log z+4\log T_2+O(1)$ and $4\log T_2+O(1)$ respectively.
For the first lower bound integrate $\log|A Z^2|$.
The horizontal losses from (2) are $M(A)/2$ and
$M(A)/2+3M(c)/2+M(P)/2$. The finite Gauss inputs are integral.
This proves (5) on the generators. Conjugation preserves this
height and negates $\mathcal Q$, giving (5) on the full group.

### Passing all the way to the parameter

Write $N,W,v$ for the two square roots and the parameter of a
section of [the complete intersection](a2-ray24-angle-integral-sections.md#the-degree-formula).
The translated covering point has $x=A W^2$.
At the finite Gauss places the input forms are integral.
The square identities give
$$
 \begin{aligned}
 |x|&\le\max(1,|v|^2),\\
 (W^2+31c^2)(D v^2-2fc vN)
    &=\Delta v^4+124 f^2 c^2P v^2 .
 \end{aligned}                                                \tag{7}
$$
Here the first line is for finite Gauss places only. If $|v|\ge1$,
the second factor on the left has magnitude at most $|v|^2$.
Thus $|A\Delta|\max(1,|v|^2)\le\max(1,|x|)$, and the total
discrepancy between $\log^+|x|$ and $2\log^+|v|$ at these places
is bounded by the contents of $A,\Delta$.

At the complex places divide $W,N,c$ by $T_2$, the quadratic
forms by $T_2^2$, and $\Delta$ by $T_2^4$. The same two inequalities
hold up to absolute factors for these scaled magnitudes, using
(7) and the triangle inequality. In particular
$$
 \frac{|A\Delta|}{T_2^6}\max(1,|v|^2)
   \ll \max(1,|x|/T_2^4) \ll \max(1,|v|^2) .
$$
The mean logarithmic losses are again bounded, this time by
Jensen's formula at $r=0$. Hence the complex canonical contribution
is $4\log T_2$ plus twice the complex part of $h_M(v)$, up to $O(1)$.

At a horizontal pole of $v$ the numerator of $W$ is a unit and
$A$ is a unit by the no-cancellation argument for (1) in the
[section calculation](a2-ray24-angle-integral-sections.md#the-degree-formula).
Thus the horizontal part before correction is precisely twice that
of $h_M(v)$. The translated point has positive abscissa order
at the zeros of $A$, with no node over $B$ or $P$. At $c=0$
its abscissa is a unit or a pole for $l$ even, and has order at least four
for $l$ odd. This follows by translating the abscissa by
$x\mapsto b/x$ in that same calculation. The total horizontal
correction is therefore
$$
                M(A)/2+2\mathbf 1_{l\text{ odd}}M(c).
$$
Combining the three types of places gives
$$
 \widehat h_M(\rho+\mathcal T)
     =2 h_M(v)+(3-2\mathbf1_{l\text{ odd}})\log T_2+O(1).
$$
Formula (5) and the degree formula now give (6).
The ordinary coefficient height differs from $h_M(v)$ by
$O(\deg v+1)$ by the triangle inequality and the elementary bound
on a polynomial's coefficients by $2^{\deg v}$ times its Mahler
measure, applied to each entry. This proves the last assertion.

For the original section $m=1,l=0$ the parameter in (6) is
constant and its height is already $\log z+O(1)$. Thus even
the bounded-error comparison leaves the initial decimal value
compatible with the canonical height.

The [checker](../checks/ray24/angle_agent_integral.py) verifies the
four successive homogeneous divisors in (2) for both points on
the reduction at 1009 of the integral example outside the window.
