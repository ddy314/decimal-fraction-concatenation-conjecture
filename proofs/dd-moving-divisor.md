# DD. A conic with an arbitrary common divisor

<a id="result"></a>

## 1. Removing the free point of the conic

Assume [(V)](window-torus.md#scope). Use the
[odd one-digit data](dd-dyadic-gap.md#result) with $t=m_2\to\infty$,
$n=n_3\ge2$, $c=b_3$ fixed, and put
$$
 \begin{gathered}
 T=10^{t+1},\qquad L=10^{n_2+n-t-1},\qquad Z=10^n,\\
 B=b_1=DX,\qquad b=b_2=DY,\qquad D=\gcd(B,b),\\
 \beta=TB+10b+c=RXY,\qquad x=a_1,\quad y=a_2,\quad z=a_3,\quad
 \alpha=TLx+Zy+z .
 \end{gathered} \tag{1}
$$
Use the [small field](window-torus.md#scale) $F$ at scale $t$
and the torus of $T,L,Z$, with function field $K$ over $F$.

We claim that
$$
              \boxed{[x:y:z]\text{ is algebraic over }K(B,b).} \tag{2}
$$
In particular this step of the reduction still holds for an
**exponentially large** $D$ and does not require adjoining $D$
to the field on the right. There is no condition on the growth
of $n$, on the surplus or on the dyadic depth.
If both $B,b$ are algebraic over $K$, we also obtain
[the Laurent conclusion below](#laurent). Algebraicity of
the two denominators in general remains a separate question.

All lengths here are $O(t)$. Indeed $X\le10b+c$ by
[the divisibilities](dd-odd-depth.md#two) and $D\le b$,
so $m_1=O(t)$. Use [DD-01](dd.md) for $n$ and the
[positive gap estimate](dd-odd-torus.md#results) for $L$,
which needs only that the other lengths are $O(t)$.
We may use $\log D\gg t$ by
[the dyadic obstruction](dd-dyadic-gap.md#result).

<a id="form"></a>

## 2. The differential

Suppose (2) fails. The point is then generic on the conic
$$
 q_0=\alpha^2-\beta^2\left(\frac{x^2}{B^2}+
                         \frac{y^2}{b^2}+\frac{z^2}{c^2}\right)=0 .
$$
This conic is nonsingular generically by the rank-one determinant
formula, since $(BTL)^2+(bZ)^2+c^2-\beta^2>0$ at the given point.

Let $\eta_0$ be the wedge of the torus logarithmic differentials.
Append the following differentials to make $\eta$, using
$j=\operatorname{trdeg}_K K(B,b)$:
$$
 \begin{array}{c|c|c}
  j&\text{additional factor}&\text{coefficient in log coordinates}\\ \hline
  2&D\,d\log B\wedge d\log b&D\\
  1&dM,\quad M\in\{B,b\}\text{ transcendental over }K&M\\
  0&1&1
 \end{array} \tag{3}
$$
If $D$ is transcendental over $K(B,b,[x:y:z])$, append
$d\log D$ as well. The desired nonzero top form is
$$
              \omega=\eta\wedge
       \frac{R}{D^2}\frac{y\,dz-z\,dy}{x(q_0)_x}. \tag{4}
$$
The subscript $x$ indicates a partial derivative in homogeneous
coordinates. In particular $R/D^2=\beta/(Bb)$ is independent
of the choice of common factor.

### Regularity after allowing the pole at $x=0$

Take as affine coordinates the torus and its inverses,
$D,X,Y,R$. Include the projective coordinates $[x:y:z]$
and resolve the closure over the affine locus. We show that
the polar divisor in the open model is bounded by the
pullback of $x=0$, as required by
[the differential test](window-torus.md#volume).

For a choice of scale $D_1$, put
$$
  X_1=B/D_1,\qquad Y_1=b/D_1,\qquad R_1=\beta/(X_1Y_1).
$$
Use $D_1=1$ on $D\ne0$, and $D_1=B$ where $X,Y$ are
units. These open sets cover the affine locus, since at
$D=0$ one has $RXY=c$. All four scaled functions are
regular on their respective charts. They belong to the
field $K(B,b)$.

Work on a smooth resolution of the base of these scaled
functions. Equivalently take the resolution of their affine
locus, including the torus. Put $a=\alpha/R_1$ and in the new
projective coordinates $[x:y:a]$ use
$$
 \begin{aligned}
       z&=R_1a-TLx-Zy,\\
       q_1&=D_1^2 a^2-Y_1^2x^2-X_1^2y^2
                      -(D_1 X_1Y_1 z/c)^2 .
 \end{aligned} \tag{5}
$$
This is $D_1^2 q_0/R_1^2$ after substitution. It has rank at
least two **everywhere**. If $D_1 X_1 Y_1\ne0$ this follows
from the diagonal ternary form and a rank-one update. Otherwise
exactly one of the three factors vanishes, by
$R_1 X_1Y_1=D_1(TX_1+10Y_1)+c$.
The two remaining squares are independent. The projective
map back to $[x:y:z]$ is regular on (5). A base point would
require $R_1=0$, $x=y=0$, hence $D_1=0$, which contradicts
the same identity. Its hyperplane $x=0$ is the original one.

Up to sign the fibre expression in (4) is the residue
$`(y\,da-a\,dy)/(x(q_1)_x)`$ modulo base differentials.
Indeed the linear substitution has determinant $R_1$
and the quadratic is scaled by $D_1^2/R_1^2$, giving
precisely the multiplier $R_1/D_1^2=R/D^2$ for the old
residue in (4).

For $j=2$ on $D\ne0$ the base form
$\eta_0\wedge d\log B\wedge d\log b$ is regular also
above $B b=0$. On the scaled model $B=0$ forces
$b=-c/10$, and $b=0$ forces $B=-c/T$. In either case
the logarithmic residue vanishes, since $d\log T$ is in
the torus span. The coefficient $D$ is a unit in this
chart. On the other chart rewrite the added factor as
$$
            D\,d\log B\wedge d\log b
                  =X^{-1}dB\wedge d\log(Y/X).
$$
Here $Y/X$ is an invertible scaled function, so the base
form is again regular up to a unit from the original model.
For $j\le1$ the base form already uses regular functions.
If there is an extra $d\log D$, it uses a unit on the
first chart and can be replaced by $-d\log X$ on the
second chart, since $d\log B$ wedges to zero against the
base form.

Now [the conic residue lemma](window-torus.md#conic)
applies to (5). The extra units above introduce no poles.
More explicitly one can pull the scaled models back to
common resolutions of the graphs of the two rational maps.
The scaled affine coordinates are regular on the corresponding
chart, and the scaled resolutions are proper above them.
Thus at every divisor over the chart their pullbacks are
defined at its generic point. The extra logarithmic
differential, if present, is regular there. This proves
the required bound on the poles of (4), also when $D$ is
algebraic over the point of the conic.

<a id="local"></a>

## 3. Two finite pivots and a real estimate

At 2 and 5 use
$$
             q=D^2q_0=D^2\alpha^2-R^2(Y^2x^2+X^2y^2)
                                  -(D\beta z/c)^2 .
$$
The factor in (4) is now $R$ when using the derivative of $q$.
All coefficients of $q$ are integral locally up to a bounded
denominator. At each of these primes the matrix has a binary
principal block with entries and inverse entries of bounded
denominator.

* At 2 the block in $x,y$ is invertible modulo 2.
* At 5, if $c\ne5$, $\beta$ is a unit and the same block works.
  For $c=5$ use [the three patterns](dd-odd-windows.md#five).
  In the unique-five and equal positive depth cases $X,Y$ are
  units and $v_5(R)=1$. In fact in the unique-five case
  $10^t B+b\equiv-1\bmod25$, and in the equal positive case
  $5\mid b$. The $x,y$ block divided by 25 is invertible
  modulo 5 since $n\ge2$. In the remaining case
  $v_5(B)=v_5(\beta)\ge2$ and $5\nmid b$, so $D,Y,R$ are
  units. The $x,z$ block is invertible modulo 5.

### Why the gradient costs only a constant

Diagonalize using the two indicated pivots by completing squares,
say $q=a_1' u^2+a_2' v^2+a_3' w^2$. The two first coefficients
have bounded valuations and the linear substitutions in both
directions have bounded denominators. The operations are rational
functions of the base data and have determinant a unit.
Indeed in the listed blocks one can take a diagonal entry
as the first pivot. The ratios used in completing squares are unchanged
if we remove the common scalar $D^2$ and work on $q_0$.
Thus the change of variables itself depends only on $B,b$
and the torus. Its base differentials wedge to zero against
$\eta$ even when $D$ depends algebraically on the conic point.

If $v_p(u)\le v_p(v)$ use the log differential of $w/v$
in the cyclic residue formula. Up to sign its coefficient,
including the pole factor but before the base factor, is
$$
                    \frac{R v w}{2x a_1' u}.
$$
For the reverse inequality exchange $u,v$. These coordinates
are nonzero as rational functions by genericity on the conic.
Since the initial coordinates are integers, the coefficient
has valuation at least $-v_p(x)-O(1)$ in either choice.
This works even arbitrarily near a rank-two vertex. The last
column of (3) has nonnegative valuation.

At infinity the first carrier gives
$$
 \frac{R^2Y^2 x}{D^2 TL\alpha}
       =\frac{\beta}{BTL}\frac{x/B}{\alpha/\beta}
       <4/L^2 .
$$
Thus $|q_x|\gg D^2 TL\alpha$. With $d\log(z/y)$ in (4),
$yz<TL$ and $R<111D^2$, the absolute value of the whole
coefficient is $\ll M_0/(x\alpha)$, where $M_0$ is the
entry in the last column of (3).

Apply [the differential test](window-torus.md#volume).
The contribution of $\log x$ at infinity pays the two losses
at 2 and 5 and the outside cost of the hyperplane $x=0$.
We get $\log(\alpha/M_0)\le o(t)$. But $\alpha\gg TB$ by
the word and sphere, and $M_0\le\max(B,b)$ with $b<T$ and
$B\ge D$. Since $\log D\gg t$ this is impossible, proving (2).

<a id="laurent"></a>

## 4. Consequences when both denominators are algebraic

Suppose now both $B,b$ are algebraic over $K$. We claim
$$
 \boxed{\quad n=o(t),\qquad
     \liminf\frac{\log L}{t}>0,\qquad
     v_5(B)+v_5(b)=o(t).\quad} \tag{6}
$$
Here a lower limit is taken on a subsequence with convergent
normalized lengths. The quantities
$$
           D,X,Y,R,\quad B,b,\quad x,y,\alpha/R
$$
are Laurent polynomials in divided torus coordinates with
coefficients in $F$. Every exponent in their support has
nonnegative limiting size exponent. Furthermore $B,b,D,X,Y,R$
have nonzero constant terms, and the largest monomial of $b$
is a small multiple of $T$.

Indeed by (2) take the affine locus of $B,b$ over the
torus together with the projective point, resolving its
closure above the affine coordinates. The
[finite-cover argument](window-torus.md#covers) makes these
coordinates rational functions on a divided torus.
[Laurent divisibility](window-torus.md#division) gives Laurent
polynomials for $B,b$. Their lowest terms have exponent zero
by the dyadic units, since at both 2 and 5 the lowest term
dominates. Their valuations at 5 are therefore $o(t)$ as
well. The largest term of $b$ has the same limiting size
exponent as $T$ by the digit length, so represents the
same character.

### Recovering the actual common divisor

Choose a Laurent gcd $G$ of $B,b$ over $F$ and normalize
its lowest term to be 1 by a Laurent unit. The
[common-divisor estimate (6)](window-torus.md#division)
on the two coprime quotients shows $D/G\in F^\times$ at the
sequence point. In detail, outside 2 and 5 the total positive
common valuation of the two quotients has logarithmic weight
$o(t)$ and their negative valuations cost $o(t)$ from the
coefficient denominators. The minimum of the two valuations
is exactly $v_p(D/G)$. At 2 and 5 both $G$ and $D$ have
valuations $o(t)$. This proves the assertion by the product
formula. It gives $D,X,Y$ in the Laurent ring and then $R$
by integrality and Laurent divisibility. Their lowest exponents
are zero by oddness.

### Real signs and the two length limits

The rational conic point implies
$$
           \Delta=(BTL)^2+(bZ)^2+c^2-(TB+10b+c)^2\ge0
$$
on the entire positive orthant over a real closure of $F$,
by continuity from ordinary points. The two polynomials
$B,b$ are strictly positive there. To see this, start at a
point with both positive, available by the ordering of the
sequence and real closed field transfer. At a first zero
along a segment either $D$ vanishes or one of $X,Y$ does.
If only $X$ or $Y$ vanishes, $\beta=0$ forces the other
denominator negative. If the denominators vanish together,
then on approaching from the positive side the negative
linear term $-2c(TB+10b)$ in $\Delta$ dominates all quadratic
terms. This is also impossible.

Choose an integral direction towards zero which sends every
monomial of strictly positive limiting exponent in these
finite supports to zero. This exists by rational approximation
of the vector of limiting exponents. Both $B,b$ tend to their
positive constant terms. If $n/t$ had positive limit then
$Z\to0$ as well, and with $T\to0$ and $L$ bounded we would
get $\Delta\to c^2-(10b(0)+c)^2<0$. Here $b(0)$ denotes
the constant term. Consequently $n=o(t)$, so $z\in F$.
The two numerator blocks $x,y$ are now rational on the torus
by (2) and Laurent polynomials by integrality.

Also $c^2\alpha/R$ is an integer. At a prime with
$v_p(D)>v_p(c)$ we have $v_p(R)\le v_p(c)$ by (1). At
every other prime apply
$$
 D^2(\alpha/R)^2=Y^2 x^2+X^2 y^2+(DXYz/c)^2
$$
and $v_p(D)\le v_p(c)$. This gives the Laurent assertion for
$\alpha/R$ as well. The nonnegative size exponents follow by
dominance of the lowest term at 2.

Finally suppose $\log L=o(t)$, so $L\in F$. The largest
terms of $x,y$ have the same characters as $B,b$ respectively.
For $y$ this is the digit constraint. For $x$ use
$\alpha/\beta\asymp y/b+z/c$ from the carrier bound and
$\alpha=TLx+Zy+z$, since $B$ has positive limiting exponent.
Taking the leading terms of the word and sphere gives
$$
             (L^2-1)u^2=v^2+(z/c)^2
$$
with $u,v\in F$ the ratios of leading coefficients and
$u\ne0$. This is impossible by rational specialization
since $L^2-1\equiv3\bmod4$. This proves (6).
