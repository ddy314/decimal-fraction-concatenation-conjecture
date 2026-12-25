# Two missing points and a torus base

<a id="lemma"></a>

## 1. A relative coordinate lemma under (V)

Use the [sequence fields](window-torus.md#scale) and
[the constant-term lemma](window-curve.md#statement).
We assume **[(V)](window-torus.md#scope)** throughout.
Take an affine locus over the decimal torus $\mathbb T$
as in that lemma, with regular coordinates $f_1,\ldots,f_n$
integral outside $S$ up to small denominators. Include among
them $b,x$ whose evaluated values are coprime integers.
Let $X$ be a smooth model projective over the affine locus.
Suppose the relative dimension is one and the smooth
geometric generic fibre is a projective line missing
exactly two points. We can use the normalization of the
affine curve on this fibre. In particular the regular
coordinates have no poles there.

After a fixed division of the decimal powers the relative
constant field may be taken to be $K=F(\mathbb T)$, the
rational function field of the new torus. Then the following
hold.

1. The two points are either individually rational over
   $K$, or become rational over a quadratic extension
   **of the constants** $F$ after a further division.
2. In the split case one can take a fibre coordinate $t$
   such that every $f_j$ belongs to
   $F[\mathbb T][t,t^{-1}]$, where $F[\mathbb T]$ is
   the Laurent polynomial ring. Moreover **$b,x$ have
   no common nonunit factor in this whole ring**.
3. If the two points are nonreal conjugates in the ordering
   of the sequence, every nonzero regular function $f$ on
   the model satisfies
   $$
     \log_{10}|f|_\infty\ \ge\
            \max(v_2(f),v_5(f))-o(l). \tag{1}
   $$
   Here $l$ is the length scale. The same bound holds for
   a nonzero Laurent polynomial in divided decimal powers.

The coprimality in part 2 includes factors pulled back
from the torus. It matters when a real specialization
varies both the torus and the relative coordinate.

### The constant field and the horizontal factors

The finite normalization of the torus in the relative
constant field has log Kodaira dimension at least zero.
The generic open curve has log Kodaira dimension zero.
By [subadditivity for curve fibres and the finite-cover
argument](window-torus.md#covers) the base has log Kodaira
dimension zero, so its field embeds into divided powers
inside the sequence field. Adjoin those powers and their
inverses to the tuple, keeping the component selected by
the sequence, and rename the torus. After base change the
geometric generic fibre is unchanged, and the relative
constant field is $K$ by geometric integrality over the
old relative constant field. We may repeat this after
further fixed divisions.

The functions $b,x$ cannot have a simultaneous zero on
the geometric generic open curve. Indeed we can remove
their common zero locus on $X$ while retaining
[the bound on log Kodaira dimension](window-torus.md#dimension).
To check the change, take a compactification resolving
this additional boundary. Outside $S$ and the primes of
total log weight $o(l)$ in that proof, properness gives
reduction on the original open model. The two evaluated
integers are coprime, so the reduction avoids the removed
locus. Thus the truncated boundary count is still $o(l)$,
which is all that proof needs. A removed geometric point on
the open generic curve would now give at least three missing
points. Subadditivity over the torus would give positive log
Kodaira dimension, a contradiction. This excludes horizontal
common factors.

<a id="vertical"></a>

## 2. Vertical divisors with multiplicity one

Write $\eta$ for the wedge of the torus logarithmic
differentials. Let $\Psi$ be the relative squared top form
$$
 \Psi=(\eta\wedge d\log z)^{\otimes 2}
$$
of [the curve calculation](window-curve.md#form), where $z$
puts the two ends at zero and infinity over their field
of definition. It is regular on $X$.

For **every** irreducible nonunit $P$ in $F[\mathbb T]$
there is a prime divisor $D$ on $X$ dominating $P=0$ with
$$
 \operatorname{ord}_D P=1,\qquad
 \operatorname{ord}_D\Psi=0,\qquad
 \min(\operatorname{ord}_D b,\operatorname{ord}_D x)=0 .
 \tag{2}
$$

We give the height argument for existence. Work on the open
part of $X$ where $\Psi$ is nonvanishing and $b,x$ do not
both vanish. If $P$ had no zero there, $1/P$ would be
regular on that open set. Its evaluated denominator outside
$S$ would have log size $o(l)$ by
[the argument for (2) of the constant-term lemma](window-curve.md#height),
as follows. On the absolute open family, outside a fixed
base divisor, the poles of $1/P$ are supported on zeros of
the absolute squared form or on the common zero locus.
On the complement of that common zero locus, a fixed multiple
of the divisor of zeros of the form therefore bounds the
poles. For the local height inequality on the entire model,
one can resolve the ideal $(b,x)$ and add a fixed multiple
of its effective pullback divisor to this bound. Its local
heights outside $S$ have sum $o(l)$, since at good places
the local contribution is the common valuation of $b,x$,
and only the base and affine denominator errors occur in
spreading out the comparison. Equivalently, on the model
resolving the ideal the pullback divisor of that ideal has
local equation the common factor of the two regular functions.
The local errors from their poles at the boundary are
bounded by fixed multiples of the same base and affine
infinity divisors as in the curve lemma. Its proof bounds
the remaining contribution from zeros of the form by $o(l)$.
This proves the denominator assertion.

But $P$ has at least two terms, so
[Laurent divisibility](window-torus.md#division) rules out
a small denominator for $1/P$. Thus $P$ has a zero on
the indicated open set, and we can take a component $D$
of its zero divisor meeting that set.

To see dominance and multiplicity one, work first over
the field splitting the two ends. At a divisor upstairs
whose centre on the torus has codimension $c$, take
$c$ local parameters on the base vanishing at its generic
point. If their orders upstairs are $m_i>0$, the wedge
$\eta\wedge d\log z$ has order at least $\sum m_i-1$.
Indeed differentiating a function of order $m_i$ gives
that order after factoring out at most one logarithmic
differential of a local uniformizer in the entire wedge.
We can complete the parameters by functions regular at
the centre, in characteristic zero. If the ramification
index over $D$ is $e$, every $m_i\ge e$. The order of
the squared form upstairs is $2(e-1)$ by the ramification
formula and nonvanishing on $D$. Hence $c=1$, and taking
$P$ as parameter gives $m_1=e$. This proves (2).
The argument works without any base change when $z$ is
defined over $K$.

<a id="split"></a>

## 3. The two end fields

If the points are conjugate over $K(\sqrt A)$ for
$A\in K^\times$, the top form $\eta\wedge d\log z$
changes sign under the conjugation. The factor relating
the conjugate coordinate to $1/z$ belongs to the base
extension and disappears in the wedge. Thus $\Psi$ is $A$
times the square of a rational top form downstairs. At
each $D$ of (2) this forces $\operatorname{ord}_P A$ even.
Factorization in the Laurent ring now makes $A$ a constant
times a monomial times a square. Dividing the torus powers
by two removes the monomial, proving part 1.

If the points are rational, choose the coordinate $z$ over
$K$. Each $f_j$ is a Laurent polynomial in $z$ with coefficients
in $K$. At a prime $P$ of the torus, choose $D$ as in (2)
and set $u=\operatorname{ord}_D z$. The residue of $z/P^u$
on $D$ is transcendental over the function field of $P=0$.
In fact we may replace $d\log z$ by $d\log(z/P^u)$ in
the wedge. If the residue were algebraic, its differential
would be dependent on the base differentials restricted to
$P=0$, and the top form would vanish on $D$. Here the
base differential normal to $P=0$ pulls back with a unit
coefficient by multiplicity one.

It follows by taking residues that
$$
 \operatorname{ord}_D\left(\sum_i c_i z^i\right)
 =\min_i\big(\operatorname{ord}_P c_i+i u\big)
 \qquad(c_i\in K).
$$
Thus replacing $z$ by $P^u t$ in the expressions for
the $f_j$ makes every coefficient integral at $P$, with
one coefficient of $b$ or $x$ a unit there. This is necessary
at only finitely many primes, those with a denominator or
a common factor of the coefficients of $b,x$. Perform these
rescalings simultaneously by putting $z=t\prod_P P^{u_P}$,
taking zero exponents at all other primes. This proves
part 2 together with the horizontal argument.

### Nonreal ends

Take a real closure of the ordered field $K$. The smooth
completed conic has a real point by transfer from the generic
point with its given ordering. In the nonreal case choose
a coordinate sending the conjugate ends to zero and infinity
and a real point to one. Conjugation takes this coordinate
to its reciprocal. For a real regular $f=\sum c_i z^i$
we have $`c_{-i}=\bar c_i`$, so the constant term of $f^2$
is $\sum_i c_i\bar c_i>0$ if $f\ne0$. It is a Laurent
polynomial in divided decimal powers by
[the constant-term lemma](window-curve.md#statement).
For a nonzero such polynomial its largest limiting exponent
is at least its smallest, and these give respectively the
normalized real logarithm and both normalized valuations.
Applying the local bounds of that lemma to $f^2$ gives
(1). This proves part 3.

<a id="equality"></a>

## 4. Equality at one finite place

There is a stronger consequence when one regular function
attains the bound (1) at a prime. We give it in a form
that includes a sign test.

In the nonreal case of part 3 suppose $f$ is regular and
$$
 \log_{10}|f|_\infty\le o(l),\qquad
 v_p(f)\ge-o(l)\qquad(p=2\ \text{or}\ 5). \tag{3}
$$
Then either $f\in F$, or, after a fixed division of the
torus powers, the following description holds.

* Over an extension of the small constants the affine
  coordinates are Laurent polynomials in the torus and
  one extra parameter $t$. We may include $f$ as an
  additional regular function in this list. Coprimality
  of $b,x$ holds in the Laurent ring. The real locus of
  the parameter can be written $|t|=1$ over a real closure.
* The function $f$ depends **only on $t$**. At the chosen
  prime $v_p(t)=o(l)$ in any extension of the evaluation.
  For each regular coordinate $q\ne0$ the limiting
  $p$-valuation divided by $l$ is the smallest normalized
  exponent of its torus monomials, with like torus
  monomials grouped using Laurent polynomials in $t$
  as coefficients.

For the case $f\in F$ the assertion about $t$ is unnecessary.
In particular if $q$ is regular and
$$
 v_p(q+f)\ge\delta l
 \quad\text{for some fixed }\delta>0, \tag{4}
$$
then for a fixed angle $t$ the value of $q$ tends to $-f$
when the torus tends to zero in the direction of the
length exponents, in the nonconstant case. One may use
a nearby integral direction so that every monomial of
$q+f$ has strictly positive order. In the split Laurent
description without any relative parameter, (3) simply
gives $f\in F$, and (4) gives the same limit using just
the torus. For $f\in F$ on a nonreal curve one may also
apply (1) directly to $q+f$.

### Proof

After Section 3 the splitting extension is $F'/F$ on
constants, quadratic and nonreal in the given ordering.
We may apply the Laurent coordinate construction of Section 3
over $F'$. Indeed above each prime of the torus over $F$
choose $D$ of (2). After extending the constants, the
components of its pullback still have multiplicity one
and are away from the zeros of the squared form and the
common locus of $b,x$ at their generic points. They
dominate the prime or primes above the given one,
using conjugation if needed. This is an étale base change.
The same rescaling therefore gives Laurent coefficients
over $F'$ for all regular functions in the finite list.
The horizontal coprimality was geometric.

Write $z$ for this coordinate and $\bar z=A/z$ for its
conjugate, with $A\in K^\times$. For any regular coordinate
$q$ write
$$
 q=\sum_j m_j,\qquad m_j=a_j z^j,\qquad
 a_j\in F'[\mathbb T].
$$
Every term has real absolute value at most
$`|q|_\infty\exp(o(l))`$ and $p$-valuation at least
$v_p(q)-o(l)$ at each extension of the place. To check
this, use the [derivative estimate](window-curve.md#height)
for $`\partial=z\,d/dz`$. The bound for $\partial q/q$
comes from its square downstairs, and iterating on
even derivatives gives the same bounds for any fixed
derivative, including odd orders. Each $m_j$ is a fixed
rational linear combination of those derivatives by
interpolation on the finite set of integer exponents.

For $q=f$ the opposite modes are conjugate. Their product
$`a_j a_{-j}`$ lies in $F[\mathbb T]$ and satisfies (3).
It must be in $F$ since the largest limiting exponent
is nonpositive and the smallest nonnegative. The same
holds for the constant term of $f$. Unless $f\in F$
there is a nonzero pair, and each coefficient in every
nonzero pair is a unit of $F'[\mathbb T]$, hence a
monomial times a constant. From $`a_{-j}=\bar a_j A^j`$
it follows that $A$ itself is a monomial times a constant.
The constant is positive in the given ordering by
$z\bar z=A$ at the evaluated point.

Take square roots of the monomial by a fixed division
of powers and of its positive constant by a constant field
extension. Absorb the scaling into $t=z/\sqrt A$.
Then $\bar t=1/t$. The new opposite coefficients of $f$
are conjugate Laurent monomials with constant product,
so their torus exponents are zero. At the chosen prime
the two terms of each such pair have valuations at least
$-o(l)$ and their product has valuation $o(l)$. A nonzero
pair with $j\ne0$ now gives $v_p(t)=o(l)$. Here the fixed
algebraic extensions of the small field have valuations
of size $o(l)$ on any fixed nonzero element, by the local
root bounds for its polynomial and the reciprocal polynomial.

Finally for any $q$ the bounds on the individual modes
still apply after this rescaling, since the evaluated modes
are unchanged. Within each $a_j$ the torus exponents are
separated, and $v_p(t)=o(l)$. The term bounds and the
triangle inequality therefore identify $v_p(q)/l$ in
the limit with the least torus exponent. This proves the
assertions and the stated consequence of (4).
