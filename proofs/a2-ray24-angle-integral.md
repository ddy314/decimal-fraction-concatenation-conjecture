# Decimal parameters in a rank-one subgroup of an angular fibre

Assume one legal point at $z=10^E$, $E\ge2418706$ and put $L=\log z$.
We use [the angular lattice and its forms](a2-ray24-angle-joint.md#the-two-points)
with determinant $75z$ or $225z$. Write $T=\sqrt P$ for the
Euclidean length of a vector and $T_2$ for the second minimum.
The elliptic curve and its discriminant factors are
$$
 \begin{gathered}
 \mathcal E:\quad y^2=x(x^2+a x+b),\qquad
 a=-31(PD-2Ac^2),\qquad b=775^2 A c^4 B,\\
 b'=a^2-4b=31^2 P^2\Delta,\qquad \mathfrak D=b^2 b',\\
 A=3264P-625\mu^2,\qquad B=P-\mu^2,\qquad
 D=2639c^2+f^2P,\qquad f=496,\qquad \Delta=D^2-4f^2 c^2 A .
 \end{gathered}
$$
The point at infinity is $O$ and $\mathcal T=(0,0)$. Keep the forms
fixed on a single direction. Call a rational triple $(v,N,W)$ a
decimal point if, for an integer $e$,
$$
 v=10^e/2,\qquad N^2=A v^2-31P,\qquad
 W^2=D v^2+2fc v N-31c^2 .                                  \tag{1}
$$
For $e\ge1$ both $N,W$ are integers. Set
$$
 G=D N v+fc(N^2+A v^2),\qquad
 R(v,N,W)=(A W^2,-A W G).
$$
This is the [covering point](a2-ray24-angle-joint-sections.md#the-covering-map)
translated by $\mathcal T$. In particular the initial triple is
$(t,n,Z)$, with $t=z/2$, and $R(t,n,Z)=\mathcal P+\mathcal T$.

**Theorem.** Use any angular vector satisfying
$$
 T\le z^{1.01},\qquad |\mathfrak D|\ge z^{-1/40}T^{24},\qquad
 u=c/125,\ n\ \text{odd},\qquad v_2(B)=3 .                    \tag{2}
$$
On this single elliptic curve the decimal points in
$$
                 e\ \ge 3E/4                    \tag{3}
$$
have infinite order under $R$. If two images are dependent modulo
torsion, the triples agree up to the sign of $W$. This applies to
**rational multiples** modulo torsion, without any primitivity
assumption on $\mathcal P$.

In particular a decimal point in (3) in the saturation of
$\langle\mathcal P,\mathcal Q,\mathcal T\rangle$ in
$\mathcal E(\mathbb Q(\sqrt{-31}))$ gives exactly the original
$t,n,\pm Z$. The point $\mathcal Q$ is the anti-invariant point in
(4) below. It even suffices to require $N,W$ in $\mathbb Q(\sqrt{-31})$
when testing this saturation. The same uniqueness holds for every
rational decimal point in (3) if the specialized rational rank is
one.

Such a vector always exists with $T\le 10^8 T_2$. In the ball
$T\le z^{0.5005}$, among the directions meeting the two parity
conditions in (2), at most 24 can fail the discriminant bound.

## The two formal groups

Put $s^2=-31$, and set
$$
   \mathcal Q=(-31 A c^2,31s AP f c^2),\qquad
   x(2\mathcal Q)=-\frac{31\cdot2639^2 c^4}{4f^2},\qquad
   x(2\mathcal Q+\mathcal T)
       =-\frac{31\cdot2500 f^2 AB}{2639^2}.                  \tag{4}
$$
These follow by duplication and $x(H+\mathcal T)=b/x(H)$, using
$A-625B=2639P$.

In fact $\mathcal Q$ has infinite order on **every smooth rational
direction**, with no size or parity restriction. Use a rational
scaling of the direction to make its two Gaussian coordinates
13-integral and primitive at 13. The forms $c,\mu$ are integral
there since $6h$ is a unit, where $h=25t$. The determinant of
$B=P-\mu^2$ in the Gaussian plane is $1-S/h^2=-d/h^2$, with
$S=3264t^2-31$, $d=2639t^2-31$. Since $d\equiv8\bmod13$ is a
nonsquare, $B$ is anisotropic on reduction, so $A\equiv625 B$
and $B$ are units. Thus the last abscissa in (4) has valuation
$-2$. The point is in the formal group over the unramified
quadratic extension of $\mathbb Q_{13}$ and is nontorsion.
Indeed, in the coordinate $-x/y$ the invariant differential has
integral series with constant coefficient one. Its integral has
first term of valuation one at this point and every higher term
has strictly higher valuation, since $i-v_{13}(i)>1$ for $i>1$.
This integral is additive by invariance of the differential.

Consequently a rational point in the saturation in the theorem
satisfies a relation with $\mathcal P$ alone modulo torsion.
Subtract its conjugate relation and use $\overline{\mathcal Q}=-\mathcal Q$
to see this.

Now work at 2 under (2), taking either embedding of $s$ into
$\mathbb Q_2$. We have $P$ odd by (1) for the initial point,
$A=2639P+625B$ odd, $a$ odd and $v_2(b)=3$.
For a pole of $x$ define its depth by $d_2(H)=-v_2(x(H))/2$,
with $d_2(O)=\infty$. These are the orders of the parameter
$-x/y$ at the identity. Points of depth at least $j\ge1$ form a
subgroup. An odd multiple preserves positive depth by the linear
term of the group law. Doubling increases it by exactly one, by
$$
              x(2H)=\frac{(x^2-b)^2}{4x(x^2+a x+b)} .        \tag{5}
$$
In fact $4H$ is in this subgroup of positive depth for every
$H\in\mathcal E(\mathbb Q_2)$. For integral nonzero $x$ of order
$j=0$ or $j\ge3$, doubling gives a pole or $O$. For $j=1,2$,
the new order is $2\min(2j,3)-2-2j=0$. This also proves that
all rational torsion is killed by four.

For (1) in (3) both $N,W$ are odd, $v_2(G)=4$, and (5) gives
$d_2(2R)=5$, proving infinite order. There is a unique choice of
$\epsilon=\pm1$ for which
$$
                      d_2(R-\epsilon\mathcal Q)=e-1.          \tag{6}
$$
Indeed $v_2(x(R)-x(\mathcal Q))=e+4$, since
$W^2+31c^2=v(D v+2fcN)$. Both ordinates have order four.
Choose the sign for which the sum of the ordinates has order
five. The slope for the difference has order $1-e$, proving (6).
For the other sign the sum has strictly higher order. Also (4)
gives $d_2(2\mathcal Q)=5$. In particular
$d_2(4j\mathcal Q)=6+v_2(j)$ for $j\ne0$.

## An elementary lower bound for the generator

Use the height $\widehat h(H)=\lim_{i\to\infty}4^{-i}h(x(2^iH))$,
where $h$ is logarithmic projective height and $x(O)=\infty$.
We prove the estimates
$$
 \widehat h(H)> z^{-4/25}\quad (H\in\mathcal E(\mathbb Q)
                       \text{ nontorsion}),\qquad
 \widehat h(R)< z^{1.02}\quad\text{in (3)}.                 \tag{7}
$$
Only a very weak lower bound is needed, but it must be uniform in
the moving coefficients and it must apply to a possible generator
outside the known group of sections.

Use the homogeneous pair of (5),
$$
 F(X,Y)=((X^2-bY^2)^2,4XY(X^2+aXY+bY^2)).
$$
Write $g_v(M)=\lim_i4^{-i}\log\|F^i(M)\|_v$ for a pair $M$ with
the sup norm. These limits sum to $\widehat h$ by the product
formula. Indeed the pair has no common projective zero, so the
one-step error is bounded on the local unit sphere and is zero
away from the primes of $2\mathfrak D$. We use
$\widehat h(jH)=j^2\widehat h(H)$. To recall a proof, the three
coefficients of the sum and difference quadratic in
[the parallelogram argument](a2-ray24-angle-joint-rank.md#the-parallelogram-identity)
are bihomogeneous of degrees $(2,2)$ with no common zero on this
smooth fibre. Their projective height is $2h(x(H))+2h(x(J))+O(1)$
by the same unit-sphere argument, and differs from the sum of the
two root heights by $O(1)$ by Gauss's lemma and the real quadratic
root bound. Double both inputs repeatedly to obtain the
parallelogram identity, hence the formula for integer multiples.

A change $x=r x_0$ sends $(a,b)$ to $(a/r,b/r^2)$. The associated
local functions satisfy
$$
          g_v((x,1))=\log|r|_v+g_{v,0}((x/r,1)),               \tag{8}
$$
since $F\circ\operatorname{diag}(r,1)=
r^3\operatorname{diag}(r,1)\circ F_0$.

At infinity put $r=10^{12}T^4$, so $|a/r|,|b/r^2|\le1$ by
$A\le3264T^2$, $|\mu|<2.3T$ and $|c|<10T$. Write
$\delta=|\mathfrak D|/r^6\le5$. On the real unit sphere the
rescaled pair has norm between $\delta/10000$ and 16. To see
the lower bound, temporarily use $a,b$ for the rescaled
coefficients. For $|x|\ge2$ use the first entry. For $|x|\le2$
and $|x|\le |b|/4$ it again suffices. Otherwise put
$U=x^2+ax+b$, $V=x^2-b$. Then $|b|\le4|x|$, $|U|\le7|x|$ and
$$
           x^2 b'=(V+U)^2-4x^2 U.
$$
These give $|b^2 b'|\le 400\max(|V|^2,4|xU|)$ before dividing
by $\max(1,|x|)^4$. Thus
$$
 \log\max(r,|x|)+\tfrac13\log(\delta/10000)
       \le g_\infty((x,1))\le\log\max(r,|x|)+\tfrac13\log16 . \tag{9}
$$
For $R$ use $|W|^2<2\cdot10^6 v^2T^2$ from (1) and the same bounds,
so $|x(R)|\le r v^2$. All finite contributions for integral $x$
are nonpositive. Therefore
$$
            \widehat h(R)\le \log r+2e\log10+1 .               \tag{10}
$$
Apply the [uniform Pell estimate (7)](a2-ray24-angular-effective.md#uniform-estimate-and-applications)
to the first square of (1), with its variable $z$ there equal
to $10^e$. It gives
$e\log10<10^8 T\log^2(200T)$ for each decimal point, including
when $A$ is a square. Since $T\le z^{1.01}$ and $L>5500000$,
(10) gives the upper bound of (7).

For an odd prime $p$ write $w_p=\min(v_p(a),v_p(b)/2)$ and
rescale over an extension by $r_p$ of valuation $w_p$ as in (8).
Use valuation $v_p(p)=1$ throughout. The new coefficients are
integral and at least one is a unit. We claim there is a positive
integer $q_p\le6v_p(\mathfrak D)$ at each odd prime of
$\mathfrak D$ such that $q_p H$ and all its multiples have
nonsingular reduction on this rescaled model.

Here are details of the local assertion. If the new cubic is smooth,
take $q_p=1$. Otherwise its reduction has a double and a simple root.
If the new $b$ is nonunit the double root is at zero. If $b$ is a
unit, translate the coordinate by an actual root
$(-a+\sqrt{b'})/2$ of the rescaled quadratic factor. In either case
we have a model $y^2=x(x^2+\alpha x+\beta)$ with $\alpha$ a unit
and $m=v_p(\beta)>0$. In the first case $m$ is the rescaled order
of $b$, and in the second it is half the rescaled order of $b'$.
In particular $2m\le v_p(\mathfrak D)$. These transformations use
only a fourth root for the scaling and possibly a square root for
translation. The transformed **abscissas** of rational points have
orders in $\tfrac12\mathbb Z$, since the scaling of $x$ may be
taken to be a square root of a rational power of $p$ and the
translation uses $\sqrt{b'}$ divided by that same scaling.

Nonsingular reduction is a subgroup by the chord law on the smooth
locus of a nodal cubic. Explicitly the nonsingular finite points on
the reduction are parametrized by $y/x$, with the two tangent
values removed, and the ratio of the differences from those two
values is multiplicative under the chord law. In lifting this law
a secant reducing to a vertical line gives a pole or $O$, and a
secant through two lifts of the same smooth reduction reduces to
the tangent, by subtracting the two cubic equations. The pole
case follows from the group law at $O$.

There are at most $4m+2$ cosets on the transformed rational
subgroup. Points with $v_p(x)\ge m$ are all in a single coset
by translation by $(0,0)$ on this last model, which takes $x$
to $\beta/x$. For $0<j=v_p(x)<m$ there are at most two cosets
for each $j$, according to the sign of the reduction of
$y/x=\pm\sqrt{\alpha}$ modulo the maximal ideal. Indeed the line
for the difference of two points with the same sign has slope
of negative order if the ratio of the abscissas reduces to one
(unless the points agree). Otherwise its reduction is a tangent
value times $(r_0+1)/(r_0-1)$ for a nonzero residue $r_0\ne1$.
Its square cannot be $\alpha$, since $p$ is odd. The difference
therefore has nonsingular reduction in both cases. Counting also
the nonsingular class proves the claim by taking the order of
the class of $H$.

Let $q$ be the least common multiple of these $q_p$, or one for
an empty list. Since
$$
 \sum q_p\le6\log|\mathfrak D|/\log 3<150L ,
$$
we have $\log q<0.065 L$. Indeed put $M=\lceil2\sqrt{150L}\rceil$.
The least common multiple up to $M$ has logarithm at most
$3M$, by rounding up to a power of two and using
$\operatorname{lcm}(1,\ldots,2j)\mid
\binom{2j}j\operatorname{lcm}(1,\ldots,j)$ at each step.
The terms above $M$ cost at most $150 L\log M/M$. The numerical
comparison holds at $L=5500000$ and the ratios decrease, using
$2\sqrt{150L}\le M\le 2\sqrt{150L}+1$.

Set $J=2^{2+\lceil L/(100\log 2)\rceil}q$. For nontorsion $H$
the point $JH$ is finite. At each odd prime its local contribution
on $(x(JH),1)$ is at least $-w_p\log p$, by (8) and nonsingular
reduction of all doubles. Indeed there is no common zero of the
duplication pair at a nonsingular reduction in odd characteristic.
Also $6w_p\le v_p(\mathfrak D)$. At 2 its contribution exceeds
$L/50$, since $4qH$ has positive depth and the local function at
a pole equals $\log|x|_2$. Combining with (9) gives
$$
 \widehat h(JH)\ \ge\
      L/50+\tfrac16\log\delta-\tfrac13\log10000>1
$$
by (2). As $\log J<0.076L$, this proves (7).

## Saturation and separation

Suppose $R_1,R_2$ are dependent modulo torsion. Their images in
the torsion-free quotient generate a cyclic group. Lift a generator
to a rational point $H$, and write $R_i=m_i H$ modulo torsion.
Order the exponents so $e_1\le e_2$. By (7),
$0<|m_i|<z^{0.59}$. We have $4(m_2 R_1-m_1 R_2)=O$.

First we show $e_2<e_1+E$. Both points lie on a small real arc at
the identity after the scaling in (9). Indeed
$|b|\le r^2$, $|b'|\le 5r^2$ and $|\mathfrak D|/r^6\ge
10^{-72}z^{-1/40}$. Consequently
$$
 A/T^2\ge z^{-1/25},\qquad |\Delta|/T^4\ge z^{-1/25}.
$$
For the first bound use $|b|/r^2\ge\sqrt{\delta/5}$ and
$|b|/r^2\le A/T^2$, and for the second use $|b'|/r^2\ge\delta$
and $b'=31^2 P^2\Delta$. Moreover
$$
 \left(D+\frac{2fcN}{v}\right)\left(D-\frac{2fcN}{v}\right)
       =\Delta+124 f^2 c^2 P/v^2 .
$$
Each factor is at most $10^7 T^2$ in absolute value. The right side
has absolute value at least $|\Delta|/2$. Subtracting $31c^2/v^2$
from the first factor and using (1) gives
$W^2/v^2\ge z^{-1/20}T^2$. Thus $X_i=x(R_i)/r$ satisfies
$$
              z^{-1/10}10^{2e_i}\le X_i\le 10^{2e_i}.
$$
For the scaled cubic $y^2=F_0(x)=x^3+(a/r)x^2+(b/r^2)x$ use
the signed local coordinate at the identity with magnitude
$$
       |\ell_i|=\int_{X_i}^{\infty}\frac{dx}{2\sqrt{F_0(x)}} .
$$
The sign distinguishes the two arcs. For $x\ge4$,
$x^3/2\le F_0(x)\le2x^3$, so
$10^{-e_i}/2\le|\ell_i|\le 2z^{1/20}10^{-e_i}$.
The resulting interval at $O$ contains $(-1/4,1/4)$ and the
coordinate is additive while sums stay in it. Indeed the
differential $dx/(2y)$ is translation invariant, so translation
adds the initial coordinate as long as the translated arc stays
in the chart. It cannot reach the boundary before its coordinate
does. Each sum of $4|m_j|$ copies of either point stays in this
interval by (3). The relation gives
$|m_2\ell_1|=|m_1\ell_2|$, whence
$10^{e_2-e_1}\le4z^{1/20+0.59}<z$.

Now (6) implies
$$
 d_2\big(4(m_2\epsilon_1-m_1\epsilon_2)\mathcal Q\big)
                         \ge \min(e_1,e_2)+1 .
$$
A nonzero coefficient of $4\mathcal Q$ has absolute value
at least $2^{e_1-5}$. If $e_1\ge3E$ this exceeds $2z^{0.59}$.
Otherwise $e_2<4E$, so (10) gives $\widehat h(R_i)<14L$
and (7) gives $|m_i|< z^{0.09}$. Again
$2^{e_1-5}>2z^{0.09}$. Hence
$\epsilon_1 m_1=\epsilon_2 m_2$. The torsion difference
$\epsilon_1 R_1-\epsilon_2 R_2$ has positive depth by (6)
and must be zero. Equality in (6) now gives $e_1=e_2$.
The common abscissa gives $W_1^2=W_2^2$, and (1) recovers $N$
uniquely since $c\ne0$.

Suppose now $N,W$ are allowed in $\mathbb Q(s)$ while $v$ is
decimal as in (3), and $R$ belongs to the indicated saturation.
The lower bound on $A/T^2$ gives $N^2>0$, so $N$ is rational.
Then $W^2$ is rational and the same estimate from the product
involving $\Delta$ gives $W\ne0$. If $W$ is nonreal then
$\bar W=-W$, so $\bar R=-R$. Adding a saturation relation to its
conjugate shows the coefficient of $\mathcal P$ is zero.
Thus $R$ and $\mathcal Q$ would be dependent. Pass to the rational
twist $(x,y)\mapsto(-31x,-31s y)$ with coefficients
$-31a,31^2 b$. The two images are rational, and the isomorphism
preserves depths at 2. The proof of (7) applies unchanged on this
twist with $r$ replaced by $31r$, since $\mathfrak D$ acquires the
factor $31^6$, $\delta$ is unchanged, and the parity and
$\sum q_p<150L$ bounds persist. The twisted abscissas are integral,
since $W^2$ is integral, and for the image of $\mathcal Q$ one
has $|x|\le31r$. Thus (10) holds for both with the new $r$.

Write $R=m H$ and $\mathcal Q=jH$ modulo torsion on the twist.
As before, $4(jR-m\mathcal Q)=O$ gives
$2^{e-5}\mid j\epsilon-m$ by (6). Both coefficients have size
below $z^{0.59}$, and below $z^{0.09}$ if $e<3E$, so
$j\epsilon=m$. This makes $R-\epsilon\mathcal Q$ torsion,
contradicting its finite positive depth in (6). Here (6) only
requires the coordinates locally at 2, where $W$ is an odd unit
in either embedding. This proves the assertion over the quadratic
field.

## Choosing directions

In the orthonormal coordinates $(x,y)$ along $(U,-W_g)/k$ and
$(W_g,U)/k$, where $g^2=U+iW_g$, we have
$$
 c=5ky/(6t),\qquad
 \mu=((C-hk)x+X y)/(kh),\qquad
 P=x^2+y^2,\qquad C=744z^2/5 .
$$
On the unit circle with $x>0$ and $1/2000<y<1/500$, the window
$5.39<k/z<5.49$, $-139<X/z^2<-119$ gives
$1.15<\mu<1.23$, $1/250<c<1/50$. In particular
$A>2000$, $|B|>1/4$, $\Delta>10^{10}$ and
$|\mathfrak D|>1$ on this arc.

The determinant of the two integral forms $u,n$ on the lattice is
$-\delta_0 X$, $\delta_0=1$ or $3$, odd. From
$$
 \mu X=6S u+(C/h-k)n,\qquad S P=n^2+h^2\mu^2,\qquad
 X^2=S k^2-(C-hk)^2
$$
we obtain $B\equiv 12u(kn+93u)/k^2\bmod16$.
Prescribe $u\equiv1\bmod4$ and $kn+93u\equiv2\bmod4$.
These conditions pick one coset modulo four times the lattice.
Round to this coset from the vector of length $10^7 T_2$
with positive first coordinate and $y/T=1/1000$.
The rounding error has norm at most $4T_2$, using a reduced basis.
The result lies in the indicated arc after normalization and meets
(2), since $T_2\le225z$ by the index. Dividing by any common
factor in the lattice coordinates preserves the parity tests
because that factor is odd, and preserves the homogeneous
discriminant ratio.

Finally, in the specified ball the sine of the angle between any
two directions is at least $75 z^{-1/1000}$ by the determinant.
If 25 directions failed the discriminant bound, interpolate the
binary form $\mathfrak D$ of degree 24 at unit representatives
of these directions. Each Lagrange polynomial is a product of 24
linear determinants divided by the corresponding determinants at
the interpolation point. This would bound the sup norm on the
unit circle by
$$
                  25 z^{-1/40}(z^{1/1000}/75)^{24}<1,
$$
contradicting the arc just exhibited.

## Scope

This is a restriction on a single specialized curve. Its rank-one
conclusion includes divisions in the specialized Mordell-Weil
group, which need not lift to sections. It does not prove that
the specialized rank is one, nor exclude the original integral
point itself. The [fixed-field construction](a2-ray24-angle-integral-isolation.md)
removes both the subgroup and exponent restrictions on a separate
family of longer directions. For the full group of sections there
are [integral and degree classifications](a2-ray24-angle-integral-sections.md)
and [uniform arithmetic and coefficient heights](a2-ray24-angle-integral-heights.md).
The [exact checks](../checks/ray24/angle_agent_integral.py)
test the identities, valuation tables and quantitative estimates.
