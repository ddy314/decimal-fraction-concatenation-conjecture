# A1. Common primes at the JS boundaries

<a id="result"></a>

## 1. The near-beta families under (V)

We assume [the height inequality (V)](window-torus.md#scope).
Write $`\alpha=\log_{10}2`$, $\beta=1-\alpha$ locally in this
note. Use $h=2k+r$, $b=b_1=10^h-w$, $b_2=10^\nu$,
$m=m_3$, $n=n_3=m-g$ and the notation of
[the complementary divisibilities](a1-contact-windows.md#complement).
In particular $B$ is the part of $b$ prime to 10, $j$ that
of $b_3$, $P=10b+1$, and $D=\gcd(B,j)$.

Consider the following families with $d_2=m-1$.

* The **near-beta part of the first contact wall**, including $i=v_2(b)\ge\nu$.
* Both [first shells](a1-contact-windows.md#shells) with
  $b_2=10^\nu$, $i,v_5(b)<\nu$ and $d_2=m-1$. This includes
  the **whole** curvature shell for these depth hypotheses.
  The condition $d_2=m-1$ is [automatic](a1-contact-windows.md#shallow)
  on radius and on curvature with $s=2k+1$, $k\ge g$.

**Under (V), all these families are finite.** This includes
both sides of $d_5=g$ and requires no cutoff on $r$ or $w$.
The result is ineffective and does not prove emptiness.

We first give restrictions on the **denominators alone**, prior
to using the numerator equation. Here one imposes the boundary
length bounds and the common input below. In the high case
Sections 5 and 6 then exclude every resulting infinite sequence
of exact lifts.

1. The low case $d_5\le g$ in all three regions is **finite**.
2. In the high case $d=d_5>g$, any infinite sequence with
   $k\to\infty$ satisfies

$$
 \boxed{\begin{aligned}
  \alpha(3d-g)&\le\log_{10}\operatorname{rad}D+o(k),\\
  (2-5\alpha)d&\ge \nu-\alpha g-o(k).
 \end{aligned}} \tag{1}
$$

   In particular for every fixed $\epsilon>0$ the range
   $d\le(\frac{1-\alpha}{2-5\alpha}-\epsilon)g$ on the wall is
   finite, and $(1-\alpha)/(2-5\alpha)>1.41$.
   Also every prime in $D$ is $1\bmod4$ by the
   [common divisor test](a1-contact-windows.md#finite).
3. There is an algebraic dependence involving just the three
   quantities

$$
 10^h,\quad b,\quad \frac{b_3}{10^{m+\nu}} . \tag{2}
$$

   Precisely, over the field of coefficients of logarithmic height
   $o(k)$, the last two quantities are independent but the three
   together are dependent, in the sequence sense of Section 2.
   On the wall a second radical bound, with $J=j/D$, is

$$
 \boxed{2k+\alpha n\le
   \log_{10}\operatorname{rad}\big(D(P/J)\big)+o(k).} \tag{3}
$$

There is no numerical cutoff in these assertions. The arguments
use both directions of divisibility and do not require a table
of possible $w$ or a bound on the number of prime factors.

### Common input

Put
$$
 H=10^h,\quad X=2\cdot 5^{m-d_5},\quad v=j/X=u\,10^{-\nu}.
$$

Here $v$ denotes a rational number, distinct from the integer
$\nu-g$ in the wall calculation. In each family,
$k,g$ are comparable by the [boundary bounds](a1-boundary-depth.md#bounds)
and the shell inequalities. On curvature we use
$2g+1\le3k$ and $2k+1\le4g$, with no ordering of $k,g$. The lengths are $O(k)$ by
[C03](common.md#c03), and $\nu\ge g+1$. We have

$$
 \begin{gathered}
 0<w<10^r,\quad 1/10\le u<1,\quad
 j\mid BP,\quad B\mid j(X+j),\\
 v_2(v)=-1,\qquad v_5(v)=-(m-d_5),\qquad
 v_2(P+2v)=n-1 .
 \end{gathered} \tag{4}
$$

Indeed the [depth test (5)](a1-contact-windows.md#complement)
gives the last equality for $i<\nu$. For $i\ge\nu$ on the
wall let $t=i-\nu$. Then $t<r/\alpha-g<g/8$ since
$2^i\le w$ and $3r<g$. In the same depth test
$s'_2-1\ge 2m-3-2t>n$ for large $g$, which gives precisely
the same equality. On the wall the
[5-adic beta exclusion](a1-contact-windows.md#wall) gives
$d_5<m$. On either shell $d_5=m$ would give $X=2$
since $d_2=m-1$, contradicting $X>10^\nu$.
Thus $m=3d$ in every high case.

The bounds $X>10^\nu$ and $m-d_5\le m=g+n$ show
$\beta n\ge\alpha g-O(1)$. We can therefore use both $n$
and $m-d_5$ as lengths at least a fixed positive multiple of
$k$ along any sequence. The set with bounded $k$ is finite
by the displayed bounds on the lengths.

<a id="curve"></a>

## 2. An independence test on a curve

Use [the sequence fields](window-torus.md#scale) with length
scale $k$, and write $F$ for the small field. Logarithmic
heights are $O(k)$ throughout. A nonzero value is exponentially
small at a place if its absolute value there is below
$\exp(-c k)$ for some fixed $c>0$ along the ultrafilter.
Use the reciprocal convention for exponentially large.

We will use the following consequence of (V). Suppose an
affine tuple is integral outside $S=\lbrace\infty,2,5\rbrace$
up to small denominators. On its locus over $F$ suppose there
are two regular functions which are exponentially large at two
respective places. Suppose also that the poles so detected
must be distinct on a smooth completed curve if the locus has
dimension one. Then in dimension one no **nonzero rational
function over $F$** on the curve can be exponentially small
at a third place where every point removed from the curve
is excluded by boundedness of the two regular functions.

Here is a proof and a precise way to distinguish poles. In
dimension one normalize the affine curve and take its smooth
completion. The rational point sequences lift at the generic
point. At each of the three places, the valuations
$-\lim\log|\cdot|_v/k$ are trivial on $F$ and satisfy the
nonarchimedean triangle inequality, even for the real place,
by taking logarithms in the usual triangle inequality.
They are finite on nonzero functions by the height bounds.
A nontrivial one has a closed centre on the proper smooth
curve. It is a positive multiple of the order at that point,
since the local ring is a discrete valuation ring. In particular
a function having a pole for one valuation and no pole for
another distinguishes their centres.

The open normalization is finite over the affine curve.
Each centre showing exponential growth of an affine coordinate
is a missing point. There are at most two geometric missing
points by [Lemma 1](window-torus.md#dimension), since otherwise
the log canonical degree is positive. With two distinct centres,
the genus must be zero and both points are individually
$F$-rational. The open normalization is therefore a split
multiplicative group. Its coordinate $s$ and $s^{-1}$ are
integral over the affine ring. Thus their evaluated denominators
outside $S$ have logarithmic size $o(k)$, by their monic equations
and the finite list of small coefficients. Write
$`s=c\,2^a5^b`$ with $c\in F^\times$, $|a|+|b|=O(k)$.

A nontrivial valuation at the third place must now have centre
at a point of this multiplicative group by the stated boundedness
condition. Hence the limiting valuation of $s$ there is zero.
A nonzero polynomial in $s$ cannot be exponentially small
there. Indeed, the nonzero terms of the polynomial are
independent over $F$ as $s$ is transcendental. Apply the
[small-coefficient Subspace Theorem estimate](a1-two-denominators.md#subspace)
to the monomials of $2^a5^b$ occurring in it. At the third
place replace one coordinate by the polynomial, and elsewhere
use the coordinates. The product for the coordinates alone is
one by the product formula. Such exponential smallness would
violate the estimate. The same follows for rational functions
by the size bound on the denominator at this place. A trivial
valuation already gives the conclusion. This proves the test.

### Application to $b,v$

Take the affine coordinates
$$
 b,\quad v,\quad bP/v,\quad v(1+v)/b .
$$
These are integral outside $S$ by (4). If $b,v$ were dependent
over $F$, their locus would be a curve since $b$ has positive
limiting height. At infinity $b$ has a pole while $v$ has a
zero. At 5, $v$ has a pole. At 2 neither $b$ nor $v$ has a
pole. The two missing points would thus be exhausted, whereas
$P+2v$ is nonzero and exponentially small at 2 by (4).
Consequently $b,v$ are independent over $F$.

<a id="differential"></a>

## 3. The cost of the common primes

For either the preceding affine locus or the locus with $H,H^{-1}$
adjoined, take a smooth model projective over that affine locus.
Use the form
$$
 d\log b\wedge d\log v
$$
in the first case and wedge also with $d\log H$ in the second
case, **if the three coordinates are independent**. These are
nonzero top forms in the respective dimensions.

On the smooth open model these forms have at most simple poles
and only over $b=v=0$. Indeed, along a prime divisor where
$b$ vanishes but $v$ is a unit, the regularity of $v(1+v)/b$
makes $v=-1$ on that divisor. The residue therefore vanishes.
Where $v$ vanishes but $b$ is a unit, the regularity of $bP/v$
makes $b=-1/10$ on the divisor, again killing the residue.
The extra torus differential is regular.

In the [top differential test](window-torus.md#volume) this
allows an outside cost of just $\log\operatorname{rad}D+o(k)$.
For clarity, in that proof include the polar locus in the
enlarged normal crossings divisor. The sum of the divisor
of the form and this boundary is already effective over the
affine open. At a prime outside $S$ away from the polar locus
the ordinary regularity of the form pays the whole truncated
count, as in Lemma 2. At a prime meeting the polar locus the
loss is at most the single truncated contribution $\log p$,
even when several components meet. Such a prime has both
$b,v$ zero in reduction, hence divides $D$. This comparison
also holds on the absolute models used there. Over a smaller
coefficient base the poles of the wedge with the base form
are still logarithmic and confined to the same locus. Errors
from shrinking the base or clearing denominators contribute
$o(k)$ as in Lemma 2. Equivalently one uses the two divisor
comparisons from that proof, with regularity for the ordinary
form off the polar locus and for the log form everywhere on
the open model.

At 2 we may replace $d\log v$ in the wedge by
$d\log(P+2v)$ with multiplier $(P+2v)/(2v)$, since
$`dP=10\,db`$. This gives gain $(n-1)\log 2$. At 5 we use
the original expression. In dimension two we keep it at
infinity as well. By the independence proved in Section 2,
$$
 \alpha n\le \log_{10}\operatorname{rad}D+o(k). \tag{5}
$$

If $d_5\le g$ in any of these regions, the
[5-adic depth comparison](a1-contact-windows.md#complement)
gives $n\le2g$ and $d_5\ge n/2$. Then $D\le j$ gives
$$
 \alpha n\le\beta(g+n/2)-\nu+o(k)
 \le-\alpha g+\beta n/2+o(k).
$$
This is impossible since $n\le2g$ and $4\alpha>1$.
The low case is finite. In the high case $m=3d$ and
$`\log_{10} j=2\beta d-\nu+O(1)`$, so (5) gives (1).

### Removing a free parameter

If $H,b,v$ were independent, use the three-dimensional form
above. At infinity replace $d\log b$ by $d\log w$ with
multiplier $-w/b$ in the wedge with $d\log H$. This time
the bound gives
$$
 2k+\alpha(3d-g)\le
   \log_{10}\operatorname{rad}D+o(k)
   \le \min(h,2\beta d-\nu)+o(k). \tag{6}
$$

This is impossible simultaneously on all three boundaries.
Indeed put $\theta=3\alpha/(2\beta)$, so $0.64<\theta<0.65$.
Bound the minimum by $(1-\theta)h+\theta(2\beta d-\nu)$.
After cancellation (6) would give
$$
 2k\le(1-\theta)h+\alpha g-\theta\nu+o(k)
 \le 0.36h+o(k).
$$
Here $\nu\ge g+1$, while $h\le 3.5k$ follows from $r\le g/3$
on the wall, $r\le3g$ on radius and $r\le2k-g$, $2k+1\le4g$
on curvature. This proves the asserted dependence (2).

<a id="second"></a>

## 4. Two separated poles on the contact wall

Set $t=b/H$, $s_0=v/P$. We first check that $t,s_0$ are
independent over $F$. Otherwise normalize the affine $t$-line
in $F(t,s_0)$. This is a finite morphism, so the curve test
of Section 2 applies. More explicitly one may use $t$ and
a finite list of integral algebra generators as the affine
tuple. Their denominators are small outside $S$ by the monic
equations since $t$ is integral there. The only missing points
are poles of $t$.

Both 2 and 5 give poles of $t$. Indeed $i\le r/\alpha$
and $v_5(b)\le r/\beta$, each separated from $h=2g-r$
by a positive multiple of $g$. They are distinct poles
because $s_0$ has a pole at 5 and none at 2. At infinity
$t$ is bounded, but $1-t=w/H$ is nonzero and exponentially
small. This contradicts the curve test.

By (2) the locus of $H,b,v$ has dimension exactly two. Use
the nonzero top form
$$
 d\log(b/H)\wedge d\log(v/P)
$$
on the same affine model as in Section 3 with $H,H^{-1}$
included. To locate possible poles, include the projective
graph of $s_0=v/P$ and take a smooth resolution. At $b=0$
with $v$ a unit we have $P=1$, $v=-1$ and the residue
vanishes. The other poles are confined to $b=v=0$ or a
pole or zero of $s_0$. Outside $S$ the zeros of $s_0$ use
only primes of $D$ and its poles only primes of $P/J$.
Indeed $j=DJ$, $J\mid P$, and $(D,P)=1$ by (4).
The same truncated comparison bounds the cost by
$\log\operatorname{rad}(D(P/J))+o(k)$.

At infinity replace $d\log t$ by $d\log(1-t)$ with
multiplier $-(1-t)/t$. At 2 replace $d\log s_0$ by
$d\log(1+2s_0)$ with multiplier $(1+2s_0)/(2s_0)$.
These give gains at least $2k\log 10-O(1)$ and
$(n-1)\log 2$ respectively. Using the original expression
at 5 proves (3).

<a id="conic"></a>

## 5. Algebraicity of the projective solution in the high cases

We now prove **finiteness** also in the high cases of Section 1.
Take an infinite sequence as there. Use the decimal torus of
all the digit powers occurring below, including
$$
 H=10^h,\quad G=10^g,\quad Z=10^k,\quad E=10^\nu,\quad
 T=10^n,\quad L=10^{2k+s}=10EGZ .
$$
We keep $v=j/X$ as an affine coordinate. In particular the
torus here uses decimal powers only. The identities of
[JS5](a1.md#a1-04) and the [bounds on the integer](a1-contact-windows.md#shells)
give, after fixing $\mathcal K$,
$$
 \begin{gathered}
 x=a_1,\qquad y=a_2,\qquad z=a_3,\qquad
 \lambda=10^{s-r-g-1},\\
 C=\tfrac12+10^{-r-1}(1-G^{-1})+\mathcal K10^{-N},\\
 y=\lambda(x-10G b)+10^s(Z^2-C),\qquad
 y> L(1-1/(2Z^2)) . \tag{7}
 \end{gathered}
$$
Indeed $x-10G b\ge 10G w$ and
$C-10^{-r}<1/2$ since $\mathcal K\le5$ and $N\ge r+g+1$.
The constant term $10^s(Z^2-C)$ is nonzero.

The function $b$ must be transcendental over $F(\mathbb T)$.
If $b,v$ were both algebraic, take their affine locus over
the torus. Then $v$ would be a Laurent polynomial by
[the finite-cover argument](window-torus.md#covers) and
[Laurent divisibility](window-torus.md#division), since
$b,v$ are integral outside $S$. This contradicts $v_2(v)=-1$
and $v\asymp10^{-\nu}$ at infinity. If just $b$ is algebraic,
use a smooth model of the affine locus with the four coordinates
of Section 2 over the torus. The top form
$\eta_0\wedge d\log v$, with $\eta_0=\bigwedge_i d\log T_i$
for a torus basis, is regular. Indeed $v$ is a unit over the
generic point of the torus by $bP/v$, and vertical residues
vanish by the base form. Since $\eta_0\wedge db=0$, we gain
$(n-1)\log 2$ at 2 just as in Section 3, with no cost in
[the differential test](window-torus.md#volume). This is
impossible. Consequently $H,b$ are independent and (2)
makes $v$ algebraic over $F(\mathbb T,b)$.

### The projective coordinates

Scale the original three ratios and their norm by $EG$. Write
$$
 X_1=EG x/b,\qquad X_2=G y,\qquad X_3=z/(T v),
 \qquad \rho=EG\mathcal R,\quad
 A=10bZ,\quad B_0=1/G,\quad C_0=P+v .
$$
The sphere and the word are
$$
 X_1^2+X_2^2+X_3^2=\rho^2,\qquad
 A X_1+B_0 X_2+v X_3=C_0\rho . \tag{8}
$$
We claim that the projective point is algebraic over the
denominator field $F(\mathbb T,b,v)$.

Otherwise take a smooth resolution of the affine locus of
$\mathbb T,b,v$, with base form $\eta=\eta_0\wedge db$.
Use (8) as a projective conic on this base. Since $B_0$ is a
unit one can eliminate $X_2$ everywhere. The restriction of a
nonsingular four-variable quadratic form to a hyperplane has
rank at least two. It has rank three generically, since
$A^2+B_0^2+v^2>C_0^2$ at the given points by $b\ge1$,
$Z\ge10$ and $0<v<1$. Consequently the
[relative conic form](window-torus.md#conic) with pole $X_1=0$
is available on a resolution. Up to signs the same form is
$$
 \begin{aligned}
 \omega
 &=\eta\wedge
   \frac{X_1\,dX_3-X_3\,dX_1}
        {2X_1(C_0 X_2-B_0\rho)}\\
 &=\eta\wedge
   \frac{X_2\,dX_3-X_3\,dX_2}
        {2X_1(C_0 X_1-A\rho)} .
 \end{aligned} \tag{9}
$$
The first expression follows by eliminating $X_2$ and
dividing the conic residue by the unit $B_0$. The second
follows from (8) on the generic fibre, equivalently by
eliminating $X_1$ where $A\ne0$. In particular a zero of
$P+v$ requires no additional pole.

### The estimates in (9)

At infinity we have $X_1\asymp EG^2$,
$X_2\asymp \rho\asymp EG^2 Z$, $X_3\asymp E$ by the digit
intervals. In particular $A\rho-C_0X_1\gg bZ\rho$.
Use the second expression with $d\log(X_3/X_2)$.
Replace $db$ in the base form by $-dw$ in the wedge with
$\eta_0$. Including the cost $w<10^r$ this gives gain at least
$$
 (h+k+2g-r)\log 10-O(1).
$$

At 2 and 5 use $`db=b\,d\log b`$ and the first expression
with $d\log(X_3/X_1)$. The coefficient apart from the base
factor is $X_3/(2(C_0X_2-B_0\rho))$.

* At 2 the depths of $X_2,X_3$ are $g,1-n$ respectively,
  since the fractions are reduced. The depth of $X_1$ is
  at least $g+\nu-i>0$ by the bound on $i-\nu$ in Section 1.
  Thus $\rho$ has depth $1-n$. As $v_2(C_0)=-1$, the
  coefficient has valuation $g-1$.
* At 5 the depths of $X_2,X_3$ are $g,2d-n=g-d$,
  while $X_1$ has depth at least $g$. Thus $\rho$ has
  depth $g-d$. The two terms of $C_0X_2-B_0\rho$ have
  depths $g-2d$ and $-d$, respectively. Since $d>g$ the
  coefficient has valuation $d$.

Outside $S$ multiply the four coordinates by $BJ$ with
$J=j/D$. This clears all three $X_i$ there since $BJ$
is a multiple of both $B$ and $j$, and hence clears $\rho$
by the sphere. The first coordinate now costs at most
$\log(xJ)$ outside $S$. By (5),
$$
 \log_{10} J\le(2-5\alpha)d-\nu+\alpha g+o(k)
              \le (2-5\alpha)d+o(k).
$$
Since $x\ll10^{h+g}$, the [top differential test](window-torus.md#volume)
requires
$$
 k+g-r+\alpha g+\beta d\le(2-5\alpha)d+o(k).
$$
But $k+g\ge r$ in all three regions. On radius use $r\le3g$,
$k\ge2g+2$, and on curvature use $r\le2k-g$ and $k\le2g$.
Since $\beta>2-5\alpha$, this is a contradiction. It proves
the claim about the projective point.

By (7), the scale of the original triple is determined by
the projective point and the denominators. In fact $y-\lambda x$
equals $10^s(Z^2-C)-10G\lambda b$, nonzero by transcendence
of $b$. Thus $x,y,z$ themselves are algebraic over the
denominator field.

<a id="last"></a>

## 6. The last curve

Take a smooth resolution of the affine locus of the torus,
the four affine coordinates in Section 2, and $x,y,z$. All
the affine coordinates are integral outside $S$. By Section 5
it has relative dimension one over the torus. As in
[the relative curve argument](window-torus.md#covers), pass
to the relative algebraic closure of the torus field, resolve
the finite normalization of the torus there, and use a common
proper modification. The base has log Kodaira dimension at
least zero. By [Lemma 1](window-torus.md#dimension) and
logarithmic subadditivity for curve fibres, the geometric
generic curve has log Kodaira dimension at most zero.
Since $b$ is regular and nonconstant on it, it has a missing
point. Hence its completion has genus zero and there are
either one or two geometric missing points.

### One missing point

The unique point at infinity is rational over the relative
constant field. We thus have an affine line with $b,v,x,y,z$
polynomials. Use the ordering induced by the original sequence
and extend it to a real closure of that constant field.
There is a real parameter value where $b,v>0$, by transfer
from the generic point. In fact both are positive on the whole
real line. At a first boundary of such an interval, if $b=0$
the polynomial $v(1+v)/b$ requires $v=0$ or $-1$, and if
$v=0$ the polynomial $bP/v$ requires $b=0$ or $-1/10$.
Only the simultaneous zero is compatible with continuity.
But near such a zero $A^2+B_0^2+v^2-C_0^2$ is strictly negative
by $G>1$, contradicting (8) at nearby ordinary points.
Here and below the inequalities are polynomial inequalities
over a real closed field after clearing denominators, so the
interval and limit arguments also apply in this ordering.

Let the parameter tend to positive infinity. Then $b$ tends
to infinity. By (8), the triangle inequality gives
$$
 |\rho|\le Z |X_1|,\qquad
 |y|\le E\sqrt{Z^2-1}\,|x|/b . \tag{10}
$$
Indeed $|X_2|,|X_3|\le|\rho|$ and $B_0<1$, so one can subtract
$(1+v)|\rho|$ from the word bound. By (7),
$x=10G b+\lambda^{-1}(y-10^s(Z^2-C))$. Thus (10) bounds
$y$ as $b\to\infty$, and the polynomial $y$ is constant.
Now $x/b\to10G$ gives
$$
 |y|\le 10EG\sqrt{Z^2-1}
       < L(1-1/(2Z^2)),
$$
contradicting (7). The last inequality uses
$\sqrt{1-a}<1-a/2$ for $0<a<1$.

### Two missing points

Use the [constant-term lemma](window-curve.md#statement).
Write the two functions
$$
 v,\qquad F_1=P+2v-10H=1-10w+2v
$$
as Laurent polynomials in a parameter on the geometric generic
curve. Every positive power of $v$ has zero constant term by
$v_2(v)=-1$ and $v\asymp10^{-\nu}$. The same holds for
$F_1$ because
$$
 \log_{10}|F_1|_\infty\le r+O(1),\qquad
 v_2(F_1)\ge\min(n-1,h).
$$
Indeed $\min(n,h)-r$ is at least a fixed positive multiple of
$k$ by (1), $r\le3g$ and $h=2k+r$. In detail,
$d\ge 1.41g-o(k)$ and $n=3d-g\ge3.23g-o(k)$.
A nonzero constant term from the lemma would be a Laurent
polynomial in divided **decimal** powers whose smallest limiting
exponent exceeds its largest. The same comparison works for
$v^a F_1^b$ for any fixed nonnegative $a,b$ with $a+b>0$.
Here the exponents $a,b$ are local to this comparison.

We recall the elementary one-variable fact used to read these
vanishings. A Laurent polynomial $f(t)$ in characteristic zero
whose every positive power has zero constant term has its
support entirely on one open side of zero, unless $f=0$.
For a proof one may embed the field of its finitely many
coefficients into $\mathbb C$ after restricting to the field
they generate over $\mathbb Q$. Suppose the extreme exponents
are $-a<0<b$. For small nonzero complex $u$ consider
$$
 t^a(1-uf(t)).
$$
It has $a$ roots inside the unit circle and $b$ outside.
On the circle write $1-uf$ as a scalar times a product of
factors $1-\xi/t$ for the inside roots and $1-t/\xi$ for
the outside roots. The scalar tends to one as $u\to0$, since the inside roots
tend to zero and the outside roots to infinity.
The mean of $\log(1-uf)$ is zero by its power series, and
so is the mean of the logarithm of each factor. Hence the
scalar is one. Comparing coefficients of $t^{-a}$ shows
that the product of the inside roots is a fixed nonzero
multiple of $u$. Continue this identity along a path to
infinity avoiding the finitely many branch values of the roots.
Every root stays bounded as $u\to\infty$ since after division
by $u$ the limiting polynomial has nonzero leading coefficient.
This contradicts the product identity. The case of an extreme
exponent equal to zero already fails for the first power.

Orient the parameter so that $v$ has only positive powers.
The same must hold for $F_1$ if nonzero. Otherwise a suitable
positive power of $v$ times a positive power of $F_1$ would
have smallest exponent zero and nonzero constant term.
It follows that $b,v$ are polynomials and that
$$
 b(0)=H-1/10,\qquad v(0)=0 . \tag{11}
$$
The zero and pole ends of $v$ distinguish the two missing points.
They are therefore individually rational over the relative
constant field, so we may take the parameter defined there.

Work on the real half-line containing a point with $b,v>0$.
As in the one-point case both stay positive on that whole
half-line. At its unbounded end $b\to\infty$, so (10) and
(7) again bound $y$. At zero, if $y$ has a pole then (7)
gives $x/y\to1/\lambda$. Now (10) would require
$$
 H-1/10\le E\sqrt{Z^2-1}/\lambda
       =H\sqrt{1-Z^{-2}}<H-10^r/2 ,
$$
which is impossible. Thus $y$ is a Laurent polynomial bounded
at both ends and is constant. This gives exactly the same
contradiction to (7) as in the one-point case.

Both possible curves have been excluded. This proves finiteness
of every near-beta family in Section 1 under (V).
