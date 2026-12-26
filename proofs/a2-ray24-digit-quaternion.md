# Effective avoidance of curves by quaternion lattice vectors

The two norm maps of a [quaternion lift](a2-ray24-digit-quaternion-templates.md)
have a common one-dimensional fiber in projective space. Eliminating
along this fiber sends any pair of coprime equations to a relation
on the norm coordinates. One must also treat two exceptional lines
where that projection is undefined. A second elimination there makes
the estimate apply to **every primitive vector** satisfying the
linear congruences, with no size assumption and no norm equality.
For imprimitive vectors it applies throughout any fixed multiple
of the natural short-vector scale.

The resulting [second-minimum gap](a2-ray24-digit-quaternion-planes.md)
also treats a single small equation defining a rational plane.
It bounds the number of independent short vectors on that plane.

As a concrete consequence, at a legal solution no lifted vector
in any of the 480 templates lies on a rational projective line
of Plücker height at most four. The [finite calculation](#all-lines-of-height-at-most-four)
uses a bound on the exponent and recovers the exponent directly
from a small number of local roots.

## The two congruences

Keep $s,r,K,F,L,A,d_\pm,\pi_2,\pi_5,e,f,t$ as in the
[template proof](a2-ray24-digit-quaternion-templates.md). Write
$$
 E=3n+j,\quad 0\le j\le2,\qquad
 \pi=\pi_2\pi_5,\quad T=\pi^{2n},\quad
 \eta=\begin{cases}\pi_2^{-1}&j=0,1,\\ \pi_5&j=2.\end{cases}
$$
Thus $e=2j\bmod3$ and $\gamma=\eta T$.
At each of $p=2,5$ choose the place where $\pi$ is a unit.
Use the normalized valuation $v_p(p)=1$ on any extension to $L$.
For a vector $v\in\mathbb Z^4$ use the four linear forms
$$
 a=v_0+s v_1+r v_2+sr v_3,\quad
 b=a^\tau,\quad c=a^\sigma,\quad d=a^{\sigma\tau}.
$$
Put
$$
 \lambda=-128 s t,\qquad
 \mu_+=64 A f\eta,\qquad \mu_-=64 A f^\tau\eta .
$$
These three constants belong to $\mathbb Z[s,r]$ and have
absolute values below $C=10^{34}$ at every complex embedding,
as checked over the entire table. Their valuations at 5 are at
most 200 and at 2 at most 500 by taking absolute norms.

Use the lattice defined by
$$
   v_p(\lambda c-\mu_+ T b),\quad v_p(\lambda d-\mu_- T a)
                     \ \ge\ E-1,\qquad p=2,5.               \tag{1}
$$
At 5 take both extensions to $L$ for the lattice definition.
In the primitive-vector estimate one extension over 5 suffices.
For a lift $u$ choose $v$ to be the primitive integral vector
in its rational direction in the indicated basis. In fact any
integral representative of that direction satisfies (1). Indeed
the ratios
$$
       U=\frac{\lambda d}{\mu_- a},\qquad
       V=\frac{\lambda c}{\mu_+ b}
$$
at a solution are exactly
$$
       T\frac{-2s k}{X-sk}
          \left(1+\frac{d_\mp z}{A k}\right),                \tag{2}
$$
respectively, by the two norms. Here $X-sk$ has order zero at 5
and one at 2, whereas $X+sk$ has orders $2E,2E-3$. Thus both
ratios agree with $T$ to order at least $E-1$. This argument
does not require any denominator from the template to be a unit.

For **every** nonzero rational vector one has $U\ne V$.
Indeed equality would make $a c/f$ rational, contrary to
[anisotropy at 13](a2-ray24-digit-quaternion-templates.md#correction-ideals-and-the-two-unit-choices).

## A degree and height bound for all curves

Let $P_1,P_2$ be coprime homogeneous integral polynomials in the
four rational coordinates, of positive degrees $d_1,d_2$ and
coefficient sums $H_1,H_2$ in absolute value. Set
$$
 \begin{aligned}
 D&=d_1d_2,\qquad m=6D,\qquad J=1+200(D+1),\\
 B&=(d_1+d_2)!\,(10^{4d_1}H_1)^{d_2}(10^{4d_2}H_2)^{d_1},\\
 H_*&=\big(B^2(2C^3)^D\big)^4,\qquad
 \kappa=\begin{cases}3&\epsilon_2=-\epsilon_5,\\1&\epsilon_2=\epsilon_5.\end{cases}
 \end{aligned}
$$
**Theorem.** If a primitive vector in (1) satisfies
$P_1(v)=P_2(v)=0$, then
$$
     \boxed{\kappa E <
     154000 m^4(1+\log m)^2\,(m+J+\log H_*).}               \tag{3}
$$
More generally one may take precision $E-1-l$ at 5 in (1)
by adding $l$ to $J$, for any integer $l\ge0$.
For a nonzero vector of (1) with $\|v\|_\infty\le M\sqrt z$,
$M\ge1$, primitivity may be dropped by adding
$2000+\lceil2\log_5 M\rceil$ to $J$.

For each fixed pair of degrees, (3) is an effective power lower
bound on $H_1^{d_2}H_2^{d_1}$ up to an explicit constant.
Any projective curve given by a family of bounded-height equations
with no common hypersurface is covered. Indeed after choosing one
nonzero equation, combine the others to avoid each of its at most
$d_1$ irreducible factors. To equalize degrees one may use all
monomial multiples at the largest degree, since no nonconstant
factor divides every monomial of a fixed degree. For the linear
combination the grid $\{0,\ldots,d_1\}$ in each coefficient
suffices by the union bound on proper linear subspaces.

### Eliminating the free ratio

Throughout, coefficient sums are bounded at every complex embedding.
Pass to $a,b,c,d$ by the inverse linear change multiplied by
6324. Its rows have coefficient sum at most $10^4$, since the
inverse uses the four signed sums divided by $4,4s,4r,4sr$.
The transformed polynomials are coprime over $L$, have coefficients
in $\mathbb Z[s,r]$ and coefficient sums bounded by $10^{4d_i} H_i$.

In each polynomial replace $(a,d)$ by $(w a,w d)$ and cancel
the lowest power of $w$. Denote the original lowest and highest
degrees in $(a,d)$ by $l_i,h_i$ and put $b_i=h_i-l_i$.
If either $b_i=0$ that polynomial is already bihomogeneous.
Otherwise take the resultant in $w$. It is nonzero, since the
change is invertible over the Laurent polynomial ring in $w$,
and the inputs after cancellation have no common factor $w$.
It vanishes at our point by $w=1$. By homogeneity of the
Sylvester determinant, its degrees in $(a,d)$ and $(b,c)$ are
$$
 l_1 b_2+l_2 b_1+b_1 b_2,\qquad
 (d_1-h_1)b_2+(d_2-h_2)b_1+b_1 b_2 .
$$
Each is at most $D$, by expanding $h_1 h_2$ and
$(d_1-l_1)(d_2-l_2)$. In both cases this gives a nonzero
bihomogeneous form $R$ of coefficient sum at most $B$.

Consequently
$$
          G(U,V)=R(\lambda,\lambda,\mu_+ V,\mu_- U)
$$
is nonzero, has degree at most $D$ in each variable, coefficient
sum at most $B C^{2D}$ and vanishes at the two ratios. Divide
out the largest power of $V-U$. The quotient still vanishes
because $U\ne V$. Its restriction to the diagonal gives a nonzero
polynomial $G_0(T)$ of degree at most $2D$ and coefficient sum
at most $2^D B C^{2D}$. Indeed this restriction is the first
nonzero coefficient in the expansion of $G(T,T+w)$ in $w$.
The quotient has integral coefficients by monic division.

Write $N=E-1-l$ and choose the larger of $v_5(a),v_5(b)$,
say $h=v_5(a)$. The other case interchanges the pairs.
If $N-h-200>0$, (1) gives two integral ratios agreeing with $T$
to that precision. In every case
$$
                   v_5(G_0(T))\ge\max(0,N-h-200).             \tag{4}
$$
This would lose precision if both coordinates of one projective
pair were small at 5.

### Recovering the lost precision

Assume $N>200$, the other case of (3) being immediate.
We have $v_5(b)\le200$. Otherwise $a,b$ both have order above
200, forcing $c,d$ to have positive order by (1). The inverse
change has unit denominators at 5, contradicting primitivity.

Eliminate $d$ directly from the same two transformed polynomials.
If one is independent of $d$, use it. Otherwise take the resultant
in $d$. This gives a nonzero homogeneous polynomial in $a,b,c$
vanishing at the point with coefficient sum at most $B$. Its
degree is at most $D$, since for degrees $i,j$ in the eliminated
variable it is $d_1 j+d_2 i-i j$. Remove every factor $a$, using
$a\ne0$, and call the resulting degree $D'$ and the polynomial
$R_1$. The binary form $R_1(0,b,c)$ is nonzero and its value
has order at least $h$. Therefore
$$
 G_1(T)=R_1(0,\lambda,\mu_+ T),\qquad
 v_5(G_1(T))\ge \min(h,N)-200D.
$$
Indeed $b^{D'}G_1(T)$ agrees with
$\lambda^{D'}R_1(0,b,c)$ modulo $5^N$. This nonzero polynomial
has coefficient sum at most $B C^D$. When $v_5(b)>v_5(a)$ one
instead eliminates $c$, removes factors $b$, and uses the
$(a,d)$ ratio.

The product $P=G_0G_1$ has order at least $E-J-l$ by (4).
Take $P P^\tau$ to obtain a polynomial in $\mathcal O_K[T]$,
then multiply by its transform under $T\mapsto-T$ and write
the even result as a polynomial in $W=T^2=\pi^{4n}$.
Its degree is at most $m$, its coefficient sum at most $H_*$,
and its order at least $E-J-l$. Applying the
[polynomial two-logarithm estimate](a2-ray24-gram-elimination.md#a-polynomial-at-a-power)
proves (3) when $J+l\le E$. Otherwise (3) is immediate.
This argument uses both projections even if the two equations
contain one or both exceptional lines in their common zero set.

### Imprimitive short vectors

The nonzero integer
$$
      q_v=\frac{\mu_- a c-\mu_+ b d}{2r\eta}
         =64 A\,\frac{f^\tau a c-f b d}{2r}
$$
is integral by the table denominators. Its absolute value is
at most $10^{45} M^2 z$ by the coefficient bounds.
The linear combination of the errors in (1) with multipliers
$\mu_- a,-\mu_+ b$ is $2r\eta\lambda q_v$. Thus at $p=2,5$,
if $m_p$ is the common order of the rational coordinates,
$$
                v_p(q_v)\ge E-502+m_p .
$$
The product of the two prime powers is at least
$10^{-502}z\,2^{m_2}5^{m_5}$. Comparison gives
$m_5\le2000+\lceil2\log_5 M\rceil$, as asserted after passing
to the primitive direction. This use of the nonzero quaternion
norm is why no primitivity assumption on short vectors is needed.

### A single polynomial with fixed bidegree at an actual lift

At an actual lift both ratios in (2) have the full precision.
Consequently one nonzero polynomial $R(a,b,c,d)$, homogeneous
separately in $(a,d)$ and $(b,c)$, suffices. If both degrees are
at most $D\ge1$ and its coefficients in $\mathbb Z[s,r]$ have
sum of absolute values at most $B$ in each embedding, (3) holds
with $m=4D$, $J=1$ and $H_*=(2^D B C^{2D})^4$. Use $G_0$ alone.
A repeated factor on the diagonal causes no difficulty because
of the exact inequality $U\ne V$. This special case uses the
determination of both local ratios by a single power in (2).

## All lines of height at most four

Let $w=(w_{01},w_{02},w_{03},w_{12},w_{13},w_{23})$ be the
primitive Plücker vector of a rational projective line in the
coordinates $v_0,\ldots,v_3$. Use height $\|w\|_\infty$.
For every template, at $E>2418705$ no primitive vector of (1)
lies on a line of height at most four. In fact this remains true
if both precisions in (1) are relaxed to $E-2000$.
Thus the [existing interval certificate](a2-ray24-gap.md#window-certificate)
gives the assertion at legal lifts for every $E\ge3$.

View $a,b,c,d$ as rows of four coefficients and form
$$
  P(T)=\left\langle
  \frac{(\lambda c-\mu_+ T b)\wedge(\lambda d-\mu_- T a)}
       {2r},\,w\right\rangle \in\mathbb Z[s][T].             \tag{5}
$$
Indeed the two factors in the numerator are conjugate under
$\tau$, so if the first is $x+r y$, (5) pairs $y\wedge x$
with $w$. This polynomial of degree at most two is nonzero.
Otherwise over an algebraic closure the line would meet every
line cut out by the two factors. The latter lines are pairwise
disjoint for distinct finite $T$, because their intersection
would have $a=b=c=d=0$. All lie on $\mu_- a c-\mu_+ b d=0$.
Thus the rational line would lie on this quadric, contradicting
anisotropy at 13.

A primitive vector on the line extends to a basis of its saturated
integral lattice. Evaluating the numerator on this basis gives
$$
                       v_p(P(T))\ge E-2001\qquad(p=2,5).      \tag{6}
$$
The loss of one allows for the denominator at 2.
For heights at most four both complex coefficient sums of $P$
are below $10^{100}$, for example by bounding the sums of the
entries of the two rows by $1000 C$ each. The polynomial
$P(T)P(-T)$ in $W=T^2$ therefore gives
$$
 E<154000\cdot16(1+\log2)^2(2+2001+200\log10).
$$
In particular $n=\lfloor E/3\rfloor<2^{33}$. For the original
precision $E-1$ one can use $2$ in place of $2001$.

The [checker](../checks/ray24/digit_agent_quaternion_lines.py)
enumerates primitive vectors up to sign using
$w_{01}w_{23}-w_{02}w_{13}+w_{03}w_{12}=0$.
The following steps work with the evaluated coefficients of
$P(T)=a_2 T^2+a_1 T+a_0$.

* At 2 the discriminant must be a square modulo $2^{48}$, since
  it equals $(2a_2 T+a_1)^2-4a_2 P(T)$. The test retains zero
  and uncertain high valuations, and otherwise checks parity
  of the valuation and the odd part modulo eight.
* At 5 compute the three coefficients modulo $5^{300}$ and cancel
  their common power of 5, verified to have exponent at most 224.
  The remaining equation must hold modulo $5^{72}$. If the leading
  coefficient is a nonunit, the linear coefficient must be a unit
  and there is a single simple root modulo 5. Otherwise complete
  the square. A zero discriminant modulo $5^{72}$ forces the square
  root to vanish modulo $5^{36}$. For valuation $2b<72$ take
  the two Hensel lifts of the unit square root and multiply by
  $5^b$. Odd valuations cannot occur. These procedures give at
  most two possible values of $T$ modulo $5^{36}$.
* For each sign pair put $\omega=\pi^2$. Its order $o$ modulo
  5 is one or two and $v_5(\omega^o-1)=1$, checked directly.
  Thus its order modulo $5^{36}$ is $o5^{35}$. The checker
  recovers the possible exponent $n$ in $T=\omega^n$ in blocks
  of five base-five digits, verifying the exact power at the end.
  At most one exponent in the required range can give a specified
  residue.

There are 11,738 lines and 480 templates. Of 5,634,240 pairs,
2,018,592 pass the dyadic test. No recovered exponent lies in the
range $806235\le n\le 2^{33}$, which contains the required range.
The [independent checks](../checks/ray24/digit_agent_quaternion_identities.py)
compare the wedge computation in both local rings for every template,
count the primitive lines by convolution, and exercise the lifting
procedure on multiple roots. This conclusion uses no conjectural distribution
of the lifted roots.

The two-equation theorem does not force the existence of a small
curve through a given point. A single general equation can project
dominantly onto the entire surface of norm coordinates. In particular
the result leaves open the existence of an isolated legal lift.
