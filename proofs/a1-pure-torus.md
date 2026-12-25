# A1. A conditional reduction for all pure equal prefixes

<a id="statement"></a>

## 1. The remaining slopes under (V)

This note assumes **[(V)](window-torus.md#scope)**, the truncated
height inequality of the December 2026 preprint. The
[explicit estimates](a1-balanced-windows.md#pure),
[complementary sign bound](a1-pure-depth.md#small-k) and
[strict half-slope argument](a1-moving-slope.md#result) are independent
of this hypothesis.

Take $b_1=b_2=10^e$, $b_3=10^{e+\delta}j$, $e\ge1$,
$(j,10)=1$ and set $L=e+\mathrm{digits}(j)$. Under (V) we obtain

* **Finiteness for every fixed $g$**, including $g=0$ and $g=1$,
  with arbitrary $e,\delta,k$ and arbitrary splitting of $j$.
* For every fixed $\epsilon>0$ there are only finitely
  many lifts with $2g\le L-\epsilon e$. Also no sequence
  with $e\to\infty$ has $k/e\to0$.
* On any sequence of lifts with $e\to\infty$ on which the
  length ratios converge, those limits satisfy

$$
 \boxed{
 \frac{L}{e}\to\ell\in\mathbb Q\cap[1,2],\qquad
 \frac ge\to\gamma\in\mathbb Q,\quad 2\gamma\ge\ell,\qquad
 \frac ke\to\kappa\in\mathbb Q_{>0}.} \tag{1}
$$

The second assertion gives $k\ge c e$ for some $c>0$ outside a finite set.
The proof does not give a cutoff or exclude every remaining
rational slope. It reduces the exceptional sequences to
**one-variable rational identities**, even when all numerators
and the coprime part of the third denominator move.

The [real and dyadic norm comparison](a1-pure-norm.md#result)
sharpens (1) for $\delta\le g$ and gives a parity restriction
for every $g$. On prescribed arithmetic rays a
[separate homogeneous argument](a1-pure-rays.md#result)
can give the rational point reduction unconditionally.

### The conic

Use $E=10^e$, $M=10^\delta$, $G=10^g$, $Z=10^k$ and
$Q_0=10E+1=hj$. The divisibility is [A1-K07](a1.md#a1-k07).
Set

$$
 \begin{gathered}
 n=n_3=L+\delta-g,\qquad B=10EGZ,\qquad
 i=\min(n,L,2\delta),\\
 P=10^{n-i},\quad R=h10^{L-i},\quad T=10^{2\delta-i},\\
 A=Rj^2,\qquad C=RM^2+2T .
 \end{gathered}
$$

For $x=a_1,\ y=a_2,\ H=EMj\mathcal R,\ U=(H-a_3)/M^2$,
the [word and sphere](a1-balanced-windows.md#conic) give integers
and homogeneous equations

$$
 RH=P(Bx+y)-TU,\qquad a_3=H-M^2U,\qquad
 q=A(x^2+y^2)-2P(Bx+y)U+CU^2=0 .
 \tag{2}
$$

The corresponding determinant test over any ordered field is

$$
 \begin{aligned}
 (Ax-PBU)^2+(Ay-PU)^2&=P^2\Delta U^2,\\
 \Delta&=B^2+1-G^2Q_0^2-2G^2Q_0 j/10^L .
 \end{aligned} \tag{3}
$$

Indeed $AC/P^2=G^2Q_0^2+2G^2Q_0j/10^L$. For an actual
lift $\Delta>0$ by $B=10EGZ$, $Z\ge10$ and $Ej<10^L$.
At a real specialization with $A\ne0$ the sign $\Delta<0$
precludes even a projective point.

Take an unbounded sequence. The [bounds (8) and (9)](a1-balanced-windows.md#pure)
give $e\to\infty$ after taking a subsequence and all lengths
$O(e)$. Indeed $L\le2e+2$, $g\le e+2L$ and
$\delta\le\max(g,L)$. Use [the fields $F,\mathscr K$](window-torus.md#scale)
with length scale $e$. Form the torus $\mathbb T$ from the five
powers $E,10^L,G,M,Z$. All the remaining decimal powers above
are Laurent monomials times small coefficients after fixing the
regime in [A1-K06](a1.md#a1-k06). The projective point
$[x:y:U]$, the integers $j,h$ and all the torus parameters
have logarithmic heights $O(e)$.

<a id="relative"></a>

## 2. The point on the conic is algebraic over the denominators

Suppose first $[x:y:U]$ is generic on the conic over
$F(\mathbb T,j)$. We show that this contradicts
[the top differential test](window-torus.md#volume).
There are two possible bases.

* If $j$ is transcendental over $F(\mathbb T)$, take the smooth
  affine variety over the torus given by $hj=10E+1$. Use the
  base form $\eta=(\bigwedge d\log T_i)\wedge d\log j$.
  This is regular even above $j=0$. One can take $d\log E$
  as one of the torus differentials up to a constant change
  of basis, and $d(10E+1)\wedge d\log j=dh\wedge dj$.
* If $j$ is algebraic, take a smooth resolution of the affine
  locus of $(\mathbb T,j,h)$, projective over that locus.
  Use the regular base form $\eta=\bigwedge d\log T_i$.

The conic has rank at least two everywhere over either base.
When $A\ne0$ use the upper binary block, and when $A=0$
use the $y,U$ block since $P$ is a unit. It is generically
smooth by (3). Its projective family and a smooth resolution
are projective over the indicated affine locus. The affine
coordinates used for integrality are $j,h$ and the torus
coordinates with their inverses.

By [the rank-two calculation](window-torus.md#conic) we can use

$$
 \omega=\eta\wedge\frac{x\,dy-y\,dx}{x q_U}
$$

with only the hyperplane $x=0$ charged at finite places outside
$S=\lbrace\infty,2,5\rbrace$. The choice of $x$ uses the actual integer
representative, so this cost is at most $\log x$.

At 2 and 5 use the cyclic expressions for the same form.
Both $x,y$ are units. If $\delta\ge g$, $R=h$ is a unit and
$q_x/2=Ax-PBU$ is a unit at both primes since $10\mid B$.
Use $d\log(U/y)$ with coefficient $yU/(x q_x)$.
If $\delta<g$, we have $P=1$, $10\mid R$ and $U$ a unit
at both primes by [A1-K06](a1.md#a1-k06). Hence
$q_y/2=Ay-U$ is a unit. Use $d\log(U/x)$ with coefficient
$\pm U/q_y$. The finite places in $S$ therefore contribute
at least $-O(1)$ to the left side of the differential test.

At infinity use $d\log(a_3/x)$. The coefficient up to sign is

$$
 f_\infty=\frac{a_3}{2((RM^2+T)j^2y-PH)} . \tag{4}
$$

Indeed in the chart $x=1$ differentiate (2) along the fibre.
The relevant Jacobian is
$((RM^2+T)q_y+Pq_U)/R=2((RM^2+T)j^2y-PH)$.
There is no loss from cancellation, since

$$
 \frac{PH}{RM^2j^2y}=\frac{\mathcal R}{GQ_0 r_2}
 \le\frac{2}{GQ_0}
$$

by $r_1<11G$, $r_3<10/G$ and $r_2\ge GZ$.
It follows from the digit intervals and $x<11EG$ that

$$
 \log_{10}\frac{1}{|f_\infty|x}
 \ge L-i+\delta+g+k-O(1).
$$

Here $j$ has $L-e$ digits and $h j=10E+1$.
The right side grows at least linearly in $e$. If $\delta>g$
then $2\delta=L$. Otherwise $2g\ge L$.
This contradicts [Lemma 2](window-torus.md#volume) after
converting logarithms. Hence the projective point is algebraic
over $F(\mathbb T,j)$ in every regime.

<a id="factor"></a>

## 3. The factor $j$ is algebraic over the torus

Take the locus of the torus parameters, $j,h$ and the
projective point in $\mathbb T\times\mathbb A^2\times\mathbb P^2$,
with a smooth resolution. It is projective over the affine
coordinates, so [Lemma 1](window-torus.md#dimension) applies.
If $j$ were transcendental over the torus, this variety would
have relative dimension one by Section 2. On its generic
fibre $j$ is invertible since $hj=10E+1$. Thus the
[real consequence (5)](window-torus.md#covers) would give a
projective point for arbitrarily large positive $j$ with
$E,G,Z,10^L$ fixed in the ordered base field. These parameters
are positive, so (3) becomes strictly negative. This is impossible.
We conclude that $j$ too is algebraic.

Now the same variety is generically finite over the torus.
By [(4)](window-torus.md#covers), after a fixed division of
the exponent lattice we have rational functions for $j,h$
and the projective point. By [Laurent divisibility](window-torus.md#division)
there is a primitive character $W$ such that $E=c W^d$,
$c>0$, $d\ge1$, and $j,h$ are polynomials in $W$ with nonzero
constant terms, positive on the positive axis.

<a id="rank"></a>

## 4. A single scale and the sign obstruction

Consider positive real values of all the divided torus coordinates
over a real closure of $F$. The rational projective point forces
$\Delta\ge0$ throughout that orthant. Indeed any strictly negative
value persists on an open box, which cannot be covered by the
proper closed locus where the rational functions fail to give a
projective point.

For a monomial write its exponent vector in bold. In particular
write $\mathbf e,\mathbf g,\mathbf k$ for $E,G,Z$.
Take any integral direction orthogonal to
$\mathbf b=\mathbf e+\mathbf g+\mathbf k$, and substitute the
corresponding integral powers of a positive indeterminate.
Then $B$ is constant. By (3) both $G$ and $GE$ must stay bounded
as that indeterminate tends to infinity and to zero, since
$GQ_0$ is bounded by $\sqrt{B^2+1}$. Their two exponents in the
direction must vanish. Thus $\mathbf g,\mathbf e$ and
$\mathbf k$ are all proportional to $\mathbf b$.

Write $d_j=\deg_W j$. The height of $j$ gives
$L/e\to1+d_j/d$ by dominance at infinity. Hence the character
of $10^L$ is on the same line, by independence of the limiting
exponents. The character of $M$ is also on that line since
$2\delta=L$, $\delta=g$ or $\delta=L-g$. The torus therefore
has rank one. We can use a positive parameter $t$ of positive
limiting exponent and write all the powers as positive constants
in $F$ times nonnegative integral powers of $t$.

If $2\gamma<\ell$, the last term of (3) tends to minus infinity
at $t=0$, since $j(0)>0$ and $Q_0(0)=1$. This proves
$2\gamma\ge\ell$. In particular $G$ has positive exponent.
If $\kappa=0$ then $Z\in F$ is constant as a function of $t$.
From (2) the ratios $r_2/r_1=y/x$ and $r_3/r_1=a_3/(Mjx)$
are rational functions in $t$ over $F$. On the original
sequence the former is bounded above and below by constant
multiples of $Z$, and the latter is $O(G^{-2})$. Their
orders at infinity are therefore zero and strictly negative
respectively. By the word,

$$
 \frac{\mathcal R}{r_1}
   =\frac{10 E^2 Z+(E/G)(y/x)+(Ej/10^L)(r_3/r_1)}
          {10 E^2+E+Ej/10^L}
$$

since $a_3/(G10^n)= (Ej/10^L)r_3$. The limit is $Z$.
Thus the sphere would make $Z^2-1$ a square in $F$.
But every $Z=10^k$, $k\ge1$, has $Z^2-1\equiv3\bmod4$,
impossible even for a rational square. This proves the strict
positivity of $\kappa$ and finishes (1). Compactness of the
bounded length ratios gives the finiteness assertions.
