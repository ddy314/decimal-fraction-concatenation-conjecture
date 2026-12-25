# DD. Odd one-digit tails over a torus

<a id="results"></a>

## 1. Results conditional on (V)

We assume the same [truncated height inequality (V)](window-torus.md#scope)
as in the [pure A1 reduction](a1-pure-torus.md). The
[local divisibilities](dd-odd-depth.md#two) and the
[two slope bounds](dd-odd-slope.md) are independent of this
hypothesis.

Let $B=b_1$, $b=b_2$, $c=b_3$ be odd, $c\le9$, $n=n_3>1$,
$t=m_2$, $D=\gcd(B,b)$ and $k=n_2+n-t-1>0$. Consider
$t\to\infty$, $\log D=o(t)$, **at arbitrary dyadic depth**.
Under (V) we prove

$$
 \boxed{n=o(t),\qquad
 \liminf\frac{\log B}{t}>0,\qquad \liminf\frac{k}{t}>0.} \tag{1}
$$

On any subsequence on which the ratios converge, the limits of
$`(\log_{10}B)/t`$ and $k/t$ are rational. The remaining problem
requires a polynomial identity in one variable. This gives, in
particular, **finiteness** in the possible [tail-5 progression](dd-odd-depth.md#five)

$$
 t\equiv33\bmod42,\qquad b=(10^{t+1}+3)/49,\qquad
 B=(10b+5)/3,\qquad n=2 .
$$

The [dyadic coefficient descent](dd-dyadic-gap.md#result)
subsequently rules out the one-variable identity in full,
giving $t\ll\log(2D)$ under (V).
No explicit cutoff or emptiness of that progression is asserted.
The [two binomial tests and second height scale](dd-power-test.md#result)
give further conclusions, including $n\ll1+\log(DU)$ at every depth.

### Parameters

Set $T=10^{t+1}$, $L=10^k$, $Z=10^n$, $x=a_1$, $y=a_2$, $z=a_3$,
$B=DX$, $b=DY$. By [the two divisibilities](dd-odd-depth.md#two)
and [the factorization](dd-odd-slope.md#statement),

$$
 \begin{gathered}
 \beta=TB+10b+c=RXY,\quad R<111D^2,\qquad
 UV=10D^2 T+cR,\\
 RY=DT+U,\qquad RX=V+10D,\qquad UX=10DY+c .
 \end{gathered} \tag{2}
$$

Here $R,U,V$ are odd positive integers. The word and sphere give

$$
 \begin{aligned}
 \alpha&=TLx+Zy+z,\\
 q&=D^2\alpha^2-R^2\big(Y^2 x^2+X^2 y^2+(DXYz/c)^2\big)=0 .
 \end{aligned} \tag{3}
$$

Write

$$
 \Delta=(BTL)^2+(bZ)^2+c^2-\beta^2 .
$$

It is positive since $TLB>\beta$. A real projective point of
(3) requires $\Delta\ge0$ whenever $X,Y$ are nonzero, by
Cauchy–Schwarz.

All lengths are $O(t)$. Indeed $X\le10b+c$ gives
$m_1\le t+o(t)+O(1)$ and [DD-01](dd.md) gives $n=O(t)$.
We have $L/Z<r_2<100L/Z$, $r_3\asymp Z$ and

$$
 \frac{r_1}{\mathcal R}<\frac{\beta}{BTL}<2/L,\qquad
 \mathcal R\asymp r_2+r_3,\qquad r_1\ll Z .
$$

The integer $D\alpha-RXy=DRXY(\mathcal R-r_2)>0$ now bounds
$L$ by a constant times $DRXY Z^3$, since
$\mathcal R-r_2\le(r_1^2+r_3^2)/r_2$. These estimates also give
$n_1=O(t)$.

Use [the sequence fields](window-torus.md#scale) with scale $t$
and the torus of $T,L,Z$. We may fix $c$ and suppose all length
ratios converge. Here $D,R$ belong to $F$ and
$v_p(U),v_p(V)=o(t)$ for $p=2,5$ by (2).

<a id="generic"></a>

## 2. Ruling out a free point on the conic

Suppose $[x:y:z]$ is generic on (3) over $F(\mathbb T,U)$.
For transcendental $U$ take the smooth base (2) over the torus,
using the regular top form

$$
 \eta=\bigwedge_i d\log T_i\wedge d\log U .
$$

At $U=0$ regularity follows as in
[the A1 calculation](a1-pure-torus.md#relative), using
$d(10D^2T+cR)\wedge d\log U=dV\wedge dU$.
For algebraic $U$ take a resolution of the affine locus of the
torus and $U,V$ with the pullback of $\bigwedge_i d\log T_i$.
The base and conic resolutions are projective over the affine
coordinates given by $U,V$ and the torus coordinates and inverses.
The identities (2) hold on both models.

When $XY\ne0$ the quadratic matrix in (3) has rank at least
two by the diagonal term and rank-one update. When $XY=0$,
the two factors cannot vanish simultaneously by $UX=10DY+c$.
The remaining nonzero diagonal square is independent of $\alpha$,
so the rank is two. Thus by [Section 3](window-torus.md#conic)
we can use

$$
 \omega=\eta\wedge\frac{y\,dz-z\,dy}{x q_x} .
$$

At infinity, with $d\log(z/y)$ the coefficient is $yz/(x q_x)$.
Since $RY=\beta/X$ and $r_1/\mathcal R<2/L$,

$$
 \frac{R^2Y^2x}{D^2TL\alpha}
    =\frac{\beta}{BTL}\frac{r_1}{\mathcal R}<4/L^2 .
$$

Thus $|q_x|\gg D^2 TL\alpha$, and $yz<TL$ gives
$`\log_{10}(|q_x|/(yz))\ge\log_{10}\alpha-O(1)`$.

At $p=2,5$ let $m_p$ be the minimum of the three numerator
valuations. Use projective coordinates divided by $p^{m_p}$
locally. If a partial derivative at this normalized point has
valuation at most $b_p$, the cyclic log expression contributes
at least $-(v_p(x)+b_p)\log p$ to the left side of
[Lemma 2](window-torus.md#volume). Indeed the two coordinates
in its numerator are integral and the pole costs at most
$v_p(x)$. Together with the outside cost and the $x$ at infinity,
this gives the necessary inequality

$$
 \log_{10}\alpha\le b_2\log_{10}2+b_5\log_{10}5+o(t)
 \tag{4}
$$

where $b_p$ here denotes a local loss, separate from the
denominators. We can also use a base derivative in the
transcendental case, as explained next.

### When $U$ is transcendental

Use partial differentiation $\partial=U\partial_U$ holding the
torus fixed, so $\partial V=-V$. In the chart $x=1$,
differentiating $q=0$ replaces $d\log U$ and the one fibre
differential by $d\log(y/x),d\log(z/x)$ with coefficient
$\pm yz/(\partial q)$ in homogeneous coordinates. In particular
the valuation of $\partial q$ at normalized coordinates is
also an admissible loss in (4).

At 2, the [primitive sphere](dd-odd-windows.md#depth) makes
$z$ odd and $x,y$ even after normalization. We have

$$
 \partial X=-V/R,\qquad \partial Y=U/R,\qquad
 R^2\partial(XY)=10DU-DTV .
$$

The last expression has dyadic valuation one. In $\partial q$
the term with $z^2$ has valuation two while the others have
valuation at least three. Thus $b_2=2$ works.

At 5, if $5\mid B$ then $x$ is a unit and $Y$ is a unit
whenever $v_5(B)\ge v_5(b)$. In that case $q_x/2$ has
valuation $2v_5(R)=o(t)$, since $TL$ has depth at least $t$.
If $v_5(b)>v_5(B)$ then $y$ and $X$ are units.
Here $v_5(RY)=v_5(\beta)-v_5(X)=v_5(c)$ since $5\mid b$.
In fact $c=5$ when $5\mid Y$, and $v_5(R)=0$, so the
$Z\alpha$ term in $q_y/2$ is deeper than the unit term.
If the two depths are equal and positive the first argument
applies.

It remains that $5\nmid Bb$. Then $X,Y,D$ are units.
If $c\ne5$, $\beta$ is a unit. A unit $x$ or $y$ at the
normalized point gives a unit partial after dividing by 2.
If only $z$ is a unit, then $q_z/2$ has depth one since
$v_5(\beta^2-c^2)=1$ and $n\ge2$.
If $c=5$, then $z$ is a unit, $v_5(R)=v_5(U)=1$ by
[the tail-5 test](dd-odd-windows.md#five). In $\partial q$ the
term from $z^2$ is a unit since $v_5(\partial(XY))=0$.
The other terms have depth at least two as $X,Y$ are units,
$\partial X,\partial Y$ are integral and $5\mid R$.
Thus $b_5=o(t)$ in all cases. This contradicts (4) since
$\alpha\ge TL$.

### When $U$ is algebraic

Apply the finite-cover argument of
[Section 4](window-torus.md#covers) to the **base alone**.
It applies by Lemma 1 to the resolution of its affine locus.
Thus $U,V$ are rational in divided torus coordinates. By
[Laurent divisibility](window-torus.md#division) and (2) they
are polynomials in a primitive character $s$ with $T=a s^d$,
$a\in F$ positive, $d\ge1$, with nonzero constant terms.
Both constants are positive since $UV>0$ for $s\ge0$ and
both factors are positive at the original point.
Consequently $X,Y$ have positive constant terms as well. Their
valuations at 2 and 5 are $o(t)$, by dominance at zero.
The 5-adic loss above is still available except possibly for
$c=5$, $5\nmid Bb$, and the dyadic argument with $\partial$
is no longer available.

We bound both losses at once. The quadratic matrix in (3) has
determinant $\Delta$ times a nonzero factor of valuation $o(t)$
at either prime, by the rank-one determinant formula. Multiplying
the gradient by the adjugate shows we may take
$b_p=v_p(\Delta)+o(t)$ since some normalized coordinate is a unit.

If $n/t$ has positive limit, the constant term of $\Delta$ in
the valuation at either prime is $c^2-(10b_0+c)^2\ne0$, with
$b_0=b(0)>0$. More precisely the difference has valuation at
least a fixed positive multiple of $t$ whereas the displayed
constant is small and nonzero. Thus both losses are $o(t)$.
If $n=o(t)$, $Z\in F$ and the corresponding constant is

$$
 b_0\big((Z^2-100)b_0-20c\big).
$$

Only its vanishing needs attention. Even then $b_p\le t+o(t)$.
To see this, omit $(BTL)^2$, which has valuation at least
$2t-o(t)$, and consider the remaining polynomial in $s$.
If $0<\deg U<d$, the first nonconstant term of $b$ occurs before
degree $d$ and is multiplied by $20c$ in the expansion, since
$((Z^2-100)b_0-20c)=0$. Otherwise write $b=b_0+b_1' T$.
The coefficient of $T$ in the remaining polynomial is

$$
 20c b_1'-2(10b_0+c)B(0).
$$

For constant $U$ one has $B(0)/b_1'=10+c/b_0$, and for
constant $V$ one has $B(0)/b_1'=c/b_0$, directly from (2).
Both give a negative coefficient. Thus the first surviving
exponent is at most $d$ and the valuation bound follows.

Now (4) would force $`\log_{10}\alpha\le t+o(t)`$.
Since $\alpha\ge TLx$ this requires $k,\log x=o(t)$.
But then $q_x/2=D^2 TL\alpha-R^2Y^2 x$ itself has valuation
$o(t)$ at both primes, again contradicting (4).
This proves algebraicity of the projective point over the
denominators.

<a id="algebraic"></a>

## 3. Reduction to polynomials

Apply the [binomial splitting argument](window-torus.md#split)
to the locus of $U,V,[x:y:z]$ over the torus, using a resolution
projective over the affine coordinates. We first exclude the
alternative that $U$ stays transcendental. It would give a
rational projective point over the divided torus and the
indeterminate $U$. Hence $\Delta$ would be nonnegative on all
positive real specializations, by the same open-box argument
as for [pure prefixes](a1-pure-torus.md#rank). The real field
can be a real closure of $F$.

Take a direction in the divided torus in which $T$ goes to
zero while $L,Z$ remain bounded. Such an integral direction
exists by rational approximation to the vector of limiting
exponents, since $T$ has positive limiting exponent and
any of $L,Z$ with limiting exponent zero is constant on the
torus. Keep $U>0$ fixed. In the limit $b=DU/R$,
$B$ stays bounded and

$$
 \Delta\longrightarrow (Z_0^2-100)(DU/R)^2-20cDU/R ,
$$

where $Z_0$ is the limiting value on that direction. This is
negative for sufficiently small positive $U$. Thus we have the
algebraic alternative. As in Section 2 write $T=a s^d$ and
$U,V$ as polynomials in $s$ with positive constant terms.

The same specialization with these polynomials now gives
$n=o(t)$. Otherwise $Z_0=0$ and $b(0)>0$, again impossible.
In particular $Z,z$ belong to $F$. Consequently $x,y$ themselves are
rational functions over the divided torus by the projective
point and the last coordinate $z$. By integrality and
[Section 5](window-torus.md#division) they are Laurent polynomials.
Every term has nonnegative limiting exponent, since otherwise
the unique smallest exponent would force negative valuation at 2.

Write $`\lambda=\lim(\log_{10}B)/t`$, $\kappa=\lim k/t$.
Then $\lambda=\deg(V)/d\in[0,1]$. If $\lambda>0$ the character
of $L$ is proportional to that of $T$. Indeed otherwise specialize
$L$ to zero in (3) with $s$ fixed, by moving in the other
direction. The resulting necessary inequality is

$$
 (bZ)^2+c^2\ge (TB+10b+c)^2
$$

for every positive $s$. It fails as $s$ tends to infinity since
$\deg b=d$ and $\deg B>0$.

In this case $\kappa>0$ as well. If $\kappa=0$, then $L\in F$.
Since $B$ has positive degree, $TB/\beta$ tends to 1 at infinity
and $(Zy+z)/\beta$ tends to zero by $`y\asymp_{\ast} T`$.
Here $`\asymp_{\ast}`$ allows a factor $10^{o(t)}$ in either direction.
The estimates of Section 1 and the word give $`x\asymp_{\ast}B`$,
so at infinity $r_1,r_2$ have nonzero limits $a_1',a_2'$ in $F$.
The sphere would give

$$
 (L^2-1)(a_1')^2=(a_2')^2+(z/c)^2 .
$$

This is impossible since $L^2-1$ is 3 modulo 4 and cannot be a
sum of two rational squares. Thus for $\lambda>0$ the torus has
rank one and $\kappa$ is positive rational.

<a id="short-first"></a>

## 4. The case of a short first denominator

Suppose $\lambda=0$. Then $X,V,B,x$ are small by (2) and
$r_1\ll Z$. In particular $X$ is constant, and

$$
 Y=\frac{DTX+c}{RX-10D}
$$

is affine in $T$ with positive coefficients. Write

$$
 W_\pm=D\alpha\pm RXy .
$$

By (3) we have two polynomial identities,

$$
 \begin{aligned}
 W_+W_-&=R^2Y^2(x^2+(DXz/c)^2),\\
 (RX-DZ)W_+ +(RX+DZ)W_-&=2DRX(TLx+z).
 \end{aligned} \tag{6}
$$

These Laurent polynomials have no nonconstant common factor.
Indeed it would divide $Y$ and $y$ by the difference. A
nonconstant Laurent factor up to monomial units would have
exponentially large prime-to-10 numerator by the width argument
in [(6) of the torus note](window-torus.md#division). The
cofactors have small denominators away from 2 and 5, contradicting
$(y,b)=1$.

If the characters of $T,L$ are independent, use a primitive
coordinate $s$ for $T$ and another coordinate $v$.
Since the product in (6) depends only on $s$, each factor is a
single power of $v$ times a Laurent polynomial in $s$. These
powers are opposite, while the right side of the second line
has two distinct powers of $v$, one zero. Equality is impossible,
even if $RX-DZ=0$.

Thus $T=a s^d$, $L=l s^m$ with $m\ge0$ and $a,l>0$. All the
Laurent polynomials $`x,y,W_\pm`$ are ordinary polynomials by
the nonnegative exponents. Since $W_+,W_-$ are positive and
$W_++W_-=2D\alpha$, one has $\deg W_+=d+m$ by the digit
lengths and $x\in F$. The first equation in (6) gives
$\deg W_-=d-m$. In particular $m\le d$.

Rescale $s$ by a positive constant over a real closure so
$Y$ is proportional to $1+s^d$. Every root of either $`W_\pm`$
is on the unit circle and has multiplicity exactly two by
coprimality and (6). The monic versions $`P_\pm`$ therefore have
constant term 1 and are self-reciprocal. Indeed complex
conjugation permutes their roots and agrees with inversion there,
and any real root is $-1$. The second equation becomes

$$
 A P_+ + C P_- = B_1 s^{d+m}+B_0,\qquad C\ne0 .
$$

Here $A,C,B_1,B_0$ are local constants. If $m=0$, comparison
of the constant and leading coefficients makes the right side
a multiple of $1+s^d$. At a root of $P_+$ we would have
$P_-=0$, impossible.

If $m>0$ then $A=B_1$, $A+C=B_0$. Subtract the reciprocal
equation in degree $d+m$ to obtain

$$
 (1-s^{2m})P_-=1-s^{d+m}.
$$

The right side has only simple roots. Thus $P_-$ must be
constant, giving $m=d$. But then $P_+=(1+s^d)^2$ has a
nonzero middle coefficient, impossible since $A=B_1\ne0$.
This excludes $\lambda=0$ and completes (1) by subsequences.

<a id="five"></a>

## 5. Irreducible factors and the progression for $c=5$

We now have $s$ as the only variable and $L=l s^m$ with $m>0$.
Suppose also $\log U=o(t)$, so that $X,Y$ have the same
positive degree $d$. We claim that both $X,Y$ must be reducible
over $F$ in this coordinate.
For $Y$, use the first equation of (6), which also holds when
$X,x$ vary. If $Y$ were irreducible, it could not divide both
signs. Otherwise it divides $Xy$, while $(X,Y)=1$ by (2)
and $(y,b)=1$ excludes a common polynomial factor as in
Section 4. Hence $Y^2$ divides a single $`W_\pm`$ as a polynomial.
On evaluation, the losing part of $Y$ for this sign has size
$10^{o(t)}$. To see this, the polynomial quotient has small
denominator at evaluation, whereas for $p\mid Y$ the smaller
of the two valuations is at most $v_p(R)$ by the difference
$2RXy$. The square of the part assigned to the opposite sign
therefore divides $R$ times that small denominator. For the plus sign this
contradicts the [second factor estimate](dd-odd-depth.md#second).
For $X$ the same argument with $D\alpha\pm RYx$ contradicts
[the first factor estimate](dd-first-factor.md#result).
Here we use the bounds with $Z$ retained, valid regardless
of dyadic depth. For the minus sign of $Y$ use the estimate
$W_-/Y^2\ll DRX Z^3/(YL)$ in the
[proof of (9)](dd-odd-depth.md#signs), which is already
impossible with a small denominator since $\kappa>0$ and
$\log U=o(t)$.

In the progression in Section 1 we have $D=1$, $U=3$ and
$49Y=T+3$. After division of powers $T=10^a s^d$ with $a$
a fixed nonnegative integer. The polynomial $10^a s^d+3$
is irreducible over $F$ by Eisenstein at 3. Indeed a nontrivial
factorization over $F$ would specialize to rational factorizations
of the same degrees along the ultrafilter. This contradiction
proves finiteness of the progression under (V).
