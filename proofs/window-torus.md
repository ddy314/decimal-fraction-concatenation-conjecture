# A torus argument for the moving windows

<a id="scope"></a>

## 1. Hypothesis and scope

The results using **(V)** in this note are conditional. We use
the rational-point case of Theorem A of the
[December 11, 2026 Vojta manuscript](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/paper.pdf)
in the same status as in the [joint count](a2-ray24.md#joint-count).
Only the qualitative inequality is needed. For a smooth projective
variety over $\mathbb Q$, a reduced geometric normal crossings
divisor $D$ and an ample height $h_A$, outside a proper closed set
depending on $\epsilon>0$ we assume

$$
 h_{K_X+D}(P)\le N^{(1)}_S(D,P)+\epsilon h_A(P)+O_\epsilon(1).
 \tag{V}
$$

Here $S$ contains the infinite place, 2 and 5. Each prime outside
$S$ meeting the divisor in reduction contributes $\log p$ once,
regardless of the multiplicity or number of components met.
No uniformity over varieties or coefficient fields is assumed.

There are three steps. First a differential on a family of conics
can rule out a free point on the generic conic. Next, for a point
algebraic over the parameters, logarithmic Kodaira dimension
controls finite covers and families of curves. Finally, divisibility
of values of Laurent polynomials becomes divisibility of the
polynomials themselves. The last step uses only the ordinary
Subspace Theorem.

<a id="scale"></a>

## 2. Sequences and small coefficients

Let $l\to\infty$ be a length scale. Work with rational sequences
modulo a nonprincipal ultrafilter. Use the fields

$$
 \mathscr K=\lbrace x:h(x)=O(l)\rbrace,\qquad
 F=\lbrace x:h(x)=o(l)\rbrace
$$

where $h$ is logarithmic height. Call elements of $F$ small.
A value of size $10^{o(l)}$ can have large denominator and
need not be small. The field $F$ is relatively algebraically closed
in $\mathscr K$ by the rational root bound. Indeed after clearing
small denominators, both the numerator and denominator of a nonzero
rational root divide small integers. In characteristic zero this
also gives linear disjointness of $\mathscr K$ and $\bar F$ over $F$.

For a finite list of decimal powers $10^{a_i}$, $|a_i|=O(l)$,
take a basis $T_1,\ldots,T_s$ of the group they generate modulo
small powers. The quotient is free abelian since it embeds via
$\lim a_i/l$ in $\mathbb R$. Take the representatives to be
decimal powers. Their limiting exponents are linearly independent
over $\mathbb Q$. In particular distinct monomials have distinct
limiting exponents, so $T_1,\ldots,T_s$ are algebraically
independent over $F$. They give a point of the split torus
$\mathbb T=\mathbb G_m^s$. We allow a fixed division of the
exponent lattice. To divide the exponent of $T_i=10^{n_i}$ by
$d$, fix $n_i\bmod d$ along the ultrafilter and put

$$
 t_i=10^{(n_i-(n_i\bmod d))/d}.
$$

Then $T_i$ is a fixed constant times $t_i^d$.

### Passing from a sequence to a variety

Use a finite tuple of elements of $\mathscr K$ as a generic point
over $F$, taking its locus by all its polynomial relations over $F$.
In particular a nonzero rational function evaluated at this point
is defined and nonzero along the ultrafilter. Models, morphisms
and rational differentials will always be chosen by finite data.

We need the following two consequences of (V). Let $X$ be a smooth
variety over $F$, projective over an affine variety $Z$,
with a generic point as above. Suppose the affine coordinates of
$Z$ at the point are integers outside $S$, or have denominators
outside $S$ of logarithmic size $o(l)$. In particular torus
coordinates **and their inverses** are allowed.

<a id="dimension"></a>

### Lemma 1. Logarithmic dimension under (V)

The geometric logarithmic Kodaira dimension of $X$ satisfies

$$
 \bar\kappa(X)\le0 .
 \tag{1}
$$

In this statement one can take a smooth resolution projective
over $Z$ and, when necessary, replace it by a further proper
smooth modification. The boundary in a smooth projective
compactification is the reduced complement of $X$.

**Proof.** Suppose there are two independent sections of the
same positive multiple of the log canonical class on a smooth
compactification with normal crossings boundary. We may use
sections over $F$ by base change for global sections.

Here and in Lemma 2 we explain the use of (V) over $\mathbb Q$.
Choose a finitely generated subfield of $F$ over $\mathbb Q$
carrying all the data, including equations of the chosen locus,
a compactification, the sections and the description of the
generic point in the original coordinates. Realize that field as
the function field of a smooth base $B$ over $\mathbb Q$.
After shrinking $B$ the compactified family is smooth with
relative normal crossings boundary, and the open family is
projective over the affine model of $Z$ over $B$. The tuple of
coefficients and the original point give a generic rational
sequence on the total space over $\mathbb Q$. Indeed any extra
relation there would give a relation over the chosen field at the
generic point. Use projective closures, graphs of the maps and
resolution of singularities to take a smooth projective total
space $Y$ with a morphism $\pi$ to a smooth projective completion
of $B$. Take the boundary $D$ to include the complement over the
discarded part of the base and the relative boundary, with normal
crossings. These choices may be made without changing the given
smooth family over a smaller open set of the base.

The base points have height $o(l)$ and the total points height
$O(l)$, since all birational coordinate changes on the generic
point are fixed rational functions. The primes meeting the bad
part of the base, or a denominator of an affine coordinate of
$Z$ outside $S$, have total log weight $o(l)$. At the other
primes properness over $Z$ keeps the point in the open family by
the valuative criterion. Here the fixed finite list of primes
needed to spread out the absolute projective models costs $O(1)$.
Thus $N^{(1)}_S(D)=o(l)$.

Taking products with the corresponding power of a rational top
differential on $B$ makes the two log pluricanonical sections
absolute. They extend to sections of
$m(K_Y+D)+\pi^*A_B$ for some fixed $m>0$ and a fixed divisor
$A_B$ on the completed base. In fact any missing poles are vertical
and can be covered by pulling back a divisor containing their
images with sufficiently high multiplicities. The height of the
ratio of the sections is at most

$$
 m h_{K_Y+D}+h_{A_B}\circ\pi+O(1)
$$

off their common zeros, by the height inequality for a linear
system. For every fixed $\epsilon$ the exceptional set of (V)
is avoided along the ultrafilter by genericity. Letting $\epsilon$
tend to zero shows that the ratio has height $o(l)$. It therefore
lies in $F$, contradicting independence over $F$. This proves (1).

<a id="volume"></a>

### Lemma 2. A top differential test under (V)

Keep the same hypotheses. Suppose there is also a morphism
$\phi:X\to\mathbb P^r$ with point coordinates
$[x_0:\cdots:x_r]$ integral outside $S$ and $x_0\ne0$.
It is enough that they have a common denominator outside $S$
of logarithmic size $o(l)$. Let $\omega$ be a nonzero rational
top differential relative to $F$ such that

$$
 \operatorname{div}_X(\omega)+\phi^*\{x_0=0\}\ge0 .
$$

In particular the hypothesis is on the whole smooth open model,
including any exceptional divisors over the affine base.
For each $v\in S$ write, using possibly different functions,

$$
 \omega=f_v\,d\log z_{v1}\wedge\cdots\wedge d\log z_{vn},
 \qquad n=\dim X .
$$

Then at the sequence points

$$
 \boxed{\sum_{v\in S}-\log |f_v|_v
     \le \sum_{p\notin S} v_p(x_0)\log p+o(l).} \tag{2}
$$

We normalize $|p|_p=1/p$. If $\omega$ is regular one may omit
$\phi$ and use $x_0=1$.

**Proof.** Use the same absolute construction. Take as base form
the wedge of the logarithmic differentials of a transcendence
basis of the small coefficient field. Wedge it with $\omega$
to obtain $\Omega$ on the total space. Each displayed expression
for $\omega$ now holds absolutely with the base logarithmic
differentials appended, since terms involving base differentials
drop out. Resolve the graphs of $\phi$ and of the affine coordinates
viewed in projective lines. Take an enlarged reduced normal
crossings divisor $D'$ including zeros and poles of all the
functions inside logarithmic differentials. We can blow up
further in the open variety for this step. Regular top forms
pull back regularly, and logarithmic differentials have at most
simple boundary poles in their wedge. Consequently, for
$L=\operatorname{div}(\Omega)+D'$,

$$
 L-\operatorname{div}(f_v)\ge0 .
$$

Thus at $v\in S$ the local height of $L$ is at least
$-\log |f_v|_v-O(1)$.

Outside $S$ use regularity before adding $D'$. On the whole
projective model the divisor

$$
 \operatorname{div}(\Omega)+\phi^*\{x_0=0\}
       +\pi^*A_B+c\,D_\infty
$$

is effective for a suitable effective base divisor $A_B$ and
fixed $c$. Here $`D_\infty`$ is the sum of the pullbacks of infinity
from the affine coordinates. Indeed, away from these divisors and
the base boundary the initial proper model over $Z$ has the stated
regularity. Properness ensures that every divisorial valuation
centred above that affine open has a centre on the initial model.
Any vertical poles, including poles of the base form, are covered
by $A_B$. The finite local contributions of these two error terms
total $o(l)$ by the base and denominator bounds.

At the remaining places the local height of $D'$ pays the
truncated count for $D'$, including any new components meeting
the point in reduction. The finite local height of the projective
hyperplane is
$(v_p(x_0)-\min_i v_p(x_i))\log p$ up to model constants.
Hence

$$
 h_L-N^{(1)}_S(D')\ge
 \sum_{v\in S}-\log |f_v|_v
 -\sum_{p\notin S}v_p(x_0)\log p-o(l).
$$

All local comparisons use fixed models over $\mathbb Q$, with
bounded total change for different height presentations.
Apply (V) to the enlarged pair and let $\epsilon$ tend to zero.
This proves (2).

<a id="conic"></a>

## 3. The relative differential of a conic

We record a geometric fact used in Lemma 2. Let $B$ be smooth
with a regular top form $\eta$, and let $q(x,y,z)$ be a ternary
quadratic with regular coefficients on $B$. Assume rank three
generically and rank at least two at **every** geometric point.
On the projective conic over $B$ consider

$$
 \omega=\eta\wedge\frac{x\,dy-y\,dx}{x q_z} .
 \tag{3}
$$

Cyclically permuting the variables in the numerator and in the
partial derivative gives the same expression, keeping the extra
factor $x$ fixed. This follows from Euler's identity and $dq=0$
after wedging with $\eta$. Then on any smooth resolution the
poles of $\omega$ are bounded by the pullback of the hyperplane
$x=0$.

To verify this, trivialize the hyperplane bundle by a coordinate
which is a unit in the chart. After removing the indicated pole
we have the ordinary hypersurface residue against the base form.
At a smooth point of a fibre use a nonzero partial derivative.
Near a rank-two vertex split off a nonsingular binary block of
the quadratic matrix, complete the square and make an étale
change of basis. In the chart of the remaining coordinate the
equation is

$$
 uv=f(b),\qquad b\in B,\qquad f\not\equiv0 .
$$

Up to a regular unit the residue is $\eta\wedge du/u$.
On a smooth resolution any divisor over $u=0$ maps into
$f=0$ on the base. The restriction of the base top form to
that divisor vanishes since the image has smaller dimension than
$B$. Thus the potential simple pole has zero residue. This
argument works for arbitrary vanishing orders of $f$ and proves
the assertion. In particular it needs no squarefree-value estimate
for the discriminant.

<a id="covers"></a>

## 4. Consequences for algebraic points above the parameters

Continue to assume (V). We use two geometric theorems in the
form stated in [Fujino, *On quasi-Albanese maps*, Theorems 6.3
and 9.3](https://arxiv.org/pdf/2402.04595). The first is
subadditivity of logarithmic Kodaira dimension for irreducible
general fibres of dimension one. The second says a finite
surjective cover of a torus from a normal variety of log Kodaira
dimension zero is étale. We use these geometric statements after
base change to an algebraic closure. One may work over the complex
numbers by descending the finite data to a finitely generated
field of characteristic zero and embedding it into $\mathbb C$.
Log plurigenera on a fixed smooth compactification with normal
crossings boundary commute with algebraically closed field extension.

### Finite extensions

Let $X$ be as in Lemma 1 with a dominant generically finite
morphism to $\mathbb T$. Normalize $\mathbb T$ in the function
field of $X$. The resulting finite cover has logarithmic Kodaira
dimension at least zero, since the pullback of a torus log volume
form is a nonzero log top form. Its log Kodaira dimension is at most zero
by (1). Indeed $X$ maps to the normalization by
normality, and log pluricanonical sections on a resolution of the
normalization pull back on a common resolution. Thus the finite
cover is étale by Theorem 9.3.

After base change to $\bar F$, a connected finite étale cover of
a split torus is dominated by a power map. Over $\mathbb C$ this
follows from the finite-index subgroups of $\mathbb Z^s$ by the
comparison for finite étale covers. Hence after adjoining suitable
roots of the torus coordinates the extension splits over $\bar F$.
Using the divided powers $t_i$ of Section 2 and linear disjointness
gives

$$
 F(X)\ \subset\ F(t_1,\ldots,t_s) \quad\text{inside }\mathscr K .
 \tag{4}
$$

Indeed all roots of the defining equations of the finite separable
extension lie in $\bar F(t_1,\ldots,t_s)$, and its intersection
with $\mathscr K$ is $F(t_1,\ldots,t_s)$.

### One additional divisor parameter

Suppose instead that $X$ has relative dimension one over
$\mathbb T$ and a nonconstant function $j$ on the geometric
generic fibre which is regular and invertible there. Normalize
the torus in the relative algebraic closure of $F(\mathbb T)$
in $F(X)$, a finite extension. Resolve the normalization and
take a compatible proper smooth modification of $X$. The base
again has log Kodaira dimension at least zero. The general fibres
are geometrically irreducible curves by the choice of relative
constant field. They have log Kodaira dimension at least zero
since $j$ defines a nonconstant map to $\mathbb G_m$.
By Theorem 6.3 and (1), both dimensions must be zero.
Thus on the geometric generic fibre the smooth completion has
genus zero and exactly two points have been removed. Indeed a
nonconstant unit needs both a zero and a pole, and the log
canonical degree is $`2g_{\rm curve}-2`$ plus the number of
removed points. In particular $j$ has one zero and one pole.

We need a real consequence of this description. Order the fields
by the original rational sequences and suppose $j>0$. Over a
real closure of the relative constant field the completed curve
has a real point with $j>0$. The assertion is a finite system
of polynomial equalities and strict inequalities, true in a
real closure of $F(X)$ at the generic point, hence true over
the smaller real closed field by real closed field transfer.
A smooth genus-zero curve with a rational point is a projective
line. The two omitted points are individually rational since
one is the unique zero and the other the unique pole. In a
coordinate with these points at zero and infinity we have
$j=c t^d$ with $d\ge1$. Thus

$$
 \boxed{\text{every positive value of }j\text{ occurs over the real closure}.}
 \tag{5}
$$

For any additional rational maps it suffices to omit finitely
many values of $j$. In particular, if the generic point gives
a projective point of a conic depending on the base and $j$,
then that conic must have a real point for arbitrarily large
positive $j$ with the base fixed.

<a id="division"></a>

## 5. Laurent divisibility, independent of (V)

Suppose $A,B$ are relatively prime nonzero Laurent polynomials
in the $t_i$ of (4), with coefficients in $F$. Then

$$
 \sum_{p\ne2,5} \min\big(v_p(A(\mathbf t)),v_p(B(\mathbf t))\big)_+
                       \log p=o(l),
 \qquad x_+=\max(0,x).
 \tag{6}
$$

Here is a proof allowing the coefficients to vary. Clear Laurent
monomials separately to give relatively prime ordinary polynomials.
Inside monomials of total degree at most $d$ take the subspace
generated by the monomial multiples of $A,B$ of degree at most
$d$. Its codimension is $O(d^{s-2})$ for $s\ge2$.
Indeed its dimension is
$N(d-a)+N(d-b)-N(d-a-b)$ with $a,b$ the two degrees and
$N(k)=\binom{k+s}{s}$ for $k\ge0$.
The intersection uses the multiples of $AB$ by coprimality.
For $s=1$ the codimension vanishes for large $d$.

Choose a basis of this subspace consisting of these multiples.
After evaluation it is independent over $F$. Fix $d$ large.
Clear small common denominators outside $2,5$ and divide all
entries by the common divisor there. This divisor has logarithm
at least the left side of (6) minus $o(l)$. At infinity, 2
and 5 separately, order the monomials by decreasing local size
and row reduce to a basis with distinct leading monomials.
The resulting linear forms on the original basis have small
coefficients. The local product is bounded by the product of
the pivot sizes times $\exp(o(l))$, with the common scaling
of the vector included. All monomial sizes cancel across the
three places by the product formula except for omitted pivots.
Each omitted term costs $\exp(O(dl))$ with the implied constant
independent of $d$. Thus if the left side were $\ge\eta l$ for
some $\eta>0$, the logarithm of the product over all places
and forms would be at most

$$
 O(d^{s-1}l)-\eta l\big(N(d)-O(d^{s-2})\big)+o(l).
$$

This is impossible for large fixed $d$ by the
[small-coefficient Subspace Theorem estimate](a1-two-denominators.md#subspace).
The divided vector is still independent, of logarithmic height
$O_d(l)$. Denominators at 2 and 5 may be cleared by a common
$S$-unit without changing the product. This proves (6).

If $A/B$ is integral outside $2,5$ up to small denominators,
then (6) makes $B$ a Laurent unit. In fact the logarithmic size
outside $2,5$ of a nonzero Laurent polynomial, divided by
$l\log 10$, tends to the difference between the largest and
smallest limiting exponents of its terms. This follows from
dominance of the largest at infinity and the smallest at both
finite places. Negative valuations outside $2,5$ cost only
$o(l)$ from the coefficients. The difference is strictly positive
unless there is just one term.

In particular if $j,h$ are integers prime to 10 with
$jh=1+10E$, $E$ a positive power of 10 with positive limiting
exponent, and $j,h\in F(\mathbf t)$, then they are polynomials
in a **single** torus character with nonzero constant terms.
Indeed write $E=c W^d$, $W$ a primitive character of positive
limiting exponent and $c\in F$ positive. Extend $W$ to a basis
of the character lattice. Factor $1+10cW^d$ over $\bar F$.
Any Laurent divisor is a monomial times a polynomial in $W$
with nonzero constant term. The monomial has limiting exponent
zero by the valuation at 2, so it is constant. The coefficients
descend to $F$. Moreover $j,h$ are positive at every positive
real $W$ in the ordered field, since neither has a positive
zero and both are positive at the given point.

<a id="split"></a>

## 6. A complementary factor of a binomial under (V)

There is a stronger version of (5) when the two complementary
divisors are positive integers. Suppose $U,V$ are such integers,

$$
 UV=aT+b,\qquad a,b\in F^\times,\qquad
 T\text{ a torus monomial of positive limiting exponent}.
 \tag{7}
$$

Assume the valuations of $U,V$ at 2 and 5 are $o(l)$.
Let $X$ be as in Lemma 1 with $U,V$ among the affine coordinates,
and suppose $F(X)$ is finite over $F(\mathbb T,U)$.
After a fixed division of the torus powers there are just two
possibilities.

1. $U,V$ are polynomials in a single character as at the end of
   Section 5, and all the coordinates are rational over the
   divided torus.
2. $U$ is transcendental over the torus and all the coordinates
   are rational over the divided torus **and $U$ itself**.

To prove this, if $U$ is algebraic use (4), then Section 5.
The argument there works verbatim with $aT+b$ since its nonzero
coefficients are small. Otherwise use the curve argument in
Section 4. The finite normalization of the torus in the relative
constant field has log dimension zero too, so the same finite
cover theorem and division of powers apply to that field.
The unique zero and pole of $U$ on the completed genus-zero
curve are individually rational over the relative constant field,
even before taking a real closure. Consequently

$$
 U=c(\mathbf t)s^d
$$

for a coordinate $s$ on this projective line, with
$c(\mathbf t)\in F(\mathbf t)^\times$ and $d\ge1$. In particular
$s$ belongs to $\mathscr K$.

Suppose $d>1$. Apply (V) on the three-pointed projective line
to $-aT/b$ with marks $0,1,\infty$. The point has height
$\log T+o(l)$ and is generic over $\mathbb Q$. The primes
meeting zero or infinity outside $S$ have total log weight
$o(l)$, and the mark 1 uses only primes of $UV$ and small
coefficients. Thus

$$
 \log\operatorname{rad}(UV)\ge\log T-o(l).
$$

Since $\log(UV)=\log T+o(l)$, primes occurring with multiplicity
at least two contribute $o(l)$ **with multiplicities**.
Factor $aT+b$ over $F$ in the divided Laurent ring, normalizing
each factor to be a polynomial in the primitive character with
constant term 1. The factors are distinct. Write
$c(\mathbf t)$ as their integral powers times a fraction coprime
to them. Outside $S$, (6) discards overlaps of any two factors
or with that coprime fraction at a cost $o(l)$ in the simple
primes of $UV$. Small coefficients and their denominators also
cost $o(l)$ at these primes.

At each remaining prime of $UV$ exactly one factor occurs,
with valuation 1. The valuation of $U$ is 0 or 1 and is
congruent modulo $d$ to the exponent of that factor in $c$.
Thus each such factor has a fixed assignment to $U$ or to $V$.
If its exponent gives neither residue it has no remaining prime.
It follows that $U$ divided by the product of the factors assigned
to it has height $o(l)$. Indeed at the omitted primes outside $S$
the sums of the absolute valuations times $\log p$ are $o(l)$
for $U$ and for the individual factors, since their product is
(7) up to a small constant and their denominators are small
outside $S$. At 2 and 5 the individual valuations are $o(l)$
by the constant terms and the positive exponent of the character.
This makes $U$ algebraic over the torus, a contradiction.
Hence $d=1$, giving the second alternative.
