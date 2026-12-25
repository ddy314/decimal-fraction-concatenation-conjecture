# A1. A dyadic sign and a displacement inequality on the pure rays

<a id="result"></a>

## 1. Consequences for pure equal prefixes

In the [pure family](a1-pure-torus.md#statement) with $e\ge1$,
assume [the truncated inequality (V)](window-torus.md#scope).
Then all but finitely many lifts have
$$
 \boxed{j\equiv3\bmod4,\qquad e\ \text{even}.} \tag{1}
$$
In particular the family $\delta=g+1$ is finite at all
depths. Moreover there exists an absolute $\epsilon>0$ such
that, outside a finite set,
$$
 \boxed{\delta\le g\quad\Longrightarrow\quad
                 2g\ge L+\epsilon e.} \tag{2}
$$
This separates the two sides of the equality in
[the original limiting inequality](a1-pure-torus.md#statement).
On the other side $\delta>g$ one still needs
$L=2\delta$ and $\delta-g=o(e)$ on any infinite sequence
by that inequality. No effective threshold is obtained.

The [odd-prime and angular tests](a1-pure-inert.md#result)
further separate $L/e$ from 2 and give two displacement
restrictions on these polynomial identities.

The argument after the reduction to one variable is independent
of (V). It compares the real and dyadic sizes at the *same*
normalization of the word, where $10EGZ$ has size one.

<a id="norm"></a>

## 2. The polynomial data

Suppose we have an infinite sequence of lifts with convergent
length ratios as in [the reduction](a1-pure-torus.md#rank).
Use the decimal powers
$$
 M_0=10^{e+1},\quad G=10^g,\quad Z=10^k,\quad
 W=10^L,\quad B=M_0 GZ,\quad Q_0=1+M_0 .
$$
Over the field of coefficients of logarithmic height $o(e)$
we have one variable $s$ evaluated at growing decimal powers,
with
$$
 M_0=10^{a} s^d,\quad G=10^b s^f,\quad
 Z=10^c s^p,\quad W=10^h s^l.
$$
The four degrees are fixed positive integers. In particular
$$
 \gamma=f/d,\qquad \kappa=p/d,\qquad \ell=l/d,\qquad
 1\le\ell\le2,\quad 2\gamma\ge\ell .
$$
The exponents $a,b,c,h$ are integer sequences of size $o(e)$.
The divisor $j$ is a polynomial in $s$ of degree $l-d$
with $j(0)=j_0>0$ and divides $1+M_0$. By
[the two squares in (3)](a1-pure-torus.md#statement),
$$
 \Delta=1+B^2-G^2 Q_0^2-2G^2 Q_0 j/W \tag{3}
$$
is a sum of two squares of rational functions. Division by
the coordinate $U$ is legitimate since $H>a_3$. In particular
this is a polynomial since $2f\ge l$.

Specialize these identities to rational coefficient identities
on a set in the ultrafilter. Positivity of $j_0$ follows also
from the absence of positive real roots of $1+M_0$ and
positivity at the original argument. Its dyadic valuation
is zero and $j_0\equiv j\bmod4$ at those indices. Indeed
every positive-degree term at the original argument has
valuation growing at least linearly in $e$, because the
coefficients have small height and $`\log_{10}s=(e+1-a)/d`$.

Write $J=j/j_0$. Two facts about $J$ will be used. First
its leading coefficient is exactly $10^{a(l-d)/d}$. All roots
have absolute value $10^{-a/d}$ and the constant term is one.
Positivity on the positive axis fixes the sign. In particular
$a(l-d)/d$ is integral since this power of 10 is rational.
Second, if $s$ has any irrational dyadic weight and $M_0$
has weight $x$, the leading term of $J$ for **least** weight is
its constant term when $x>0$, and its highest term when
$x<0$. Indeed weights add in a product, and the unique
leading term of $1+M_0$ is either its constant term or its
highest term. In either case the two polynomial factors must
both use the corresponding extreme terms. Thus the leading
coefficient in this weighted sense has odd part $1\bmod4$.

<a id="comparison"></a>

## 3. Opposite requirements at the balanced point

Define
$$
 \xi=\frac{e+1+g+k}{1+\gamma+\kappa},\qquad
 x=e+1-\xi,\quad y=g-\gamma\xi,\quad z=L-\ell\xi .
$$
We claim
$$
 \boxed{ y+\min(0,x)<0,\qquad
         z\ge1+(\ell-2)\min(0,x)\ge1,\qquad
         j_0\equiv3\bmod4 .} \tag{4}
$$

For the real comparison multiply the original value of $s$
by $10^{-\xi/d}$. Then $B=1$, $M_0=10^x$ and $G=10^y$.
As $\Delta$ is a sum of squares and $j$ is positive, we have
$$
 10^y(1+10^x)<\sqrt2 .
$$
If $y+\min(0,x)\ge0$, the left side is at least two.
This proves the first inequality.

For the dyadic comparison give $s$ the weight
$`\log_{10}s-\xi/d`$ using its original decimal argument in
the logarithm. We may perturb this weight arbitrarily little
to an irrational number. Before perturbation $B$ has weight
zero, and $M_0,G,W$ have respective weights $x,y,z$.
The weights of the last two terms of (3), computed by limits
from irrational weights, are
$$
 A=2y+2\min(0,x),\qquad
 C=1+2y-z+\ell\min(0,x).
$$
Here $A<0$, whereas $1$ and $B^2$ have weight zero.
The third term of (3) cannot lead alone, since its leading
coefficient has odd part $3\bmod4$. This uses the
[dyadic rule for rational function norms](dd-power-test.md#shift).
Thus $C\le A$, giving the middle inequality of (4).

The two weights of the negative terms have distinct slopes
on each side of the possible break at $x=0$. Their differences
in slope, measured with respect to the weight of $M_0$, are
$\ell$ on the side $x>0$ and $2$ on the side $x<0$.
Consequently at arbitrarily close irrational weights one
of these terms leads strictly, and it must be the last.
Its coefficient has odd part $-j_0\bmod4$ by the two facts
about $J$ in Section 2. The dyadic rule now gives (4).

### Deductions

If $e$ is odd then $10^{e+1}+1$ is one more than a square.
Every odd prime dividing it is $1\bmod4$, contrary to (4).
This proves (1) by subsequences. If $\delta=g+1$ and
$g\ge1$, [the local condition](a1.md#a1-k05) gives
$j\equiv1,9\bmod20$, again impossible. Bounded $g$ was
already treated by [the torus reduction](a1-pure-torus.md#statement).

If $2\gamma=\ell$, (4) gives
$$
 g<\gamma\xi\le\frac{\gamma}{\ell}(L-1)=\frac{L-1}{2}.
$$
For $\delta=g$ we have $L\le2g-1$, and for $\delta<g$
we have $L=g+\delta<2g$ by [the three regimes](a1.md#a1-k06).
Thus equality of limiting slopes is impossible in either
case. If there were no uniform separation as in (2), a
sequence with $(2g-L)/e\to0$ would have a convergent
subsequence of all the length ratios by the bounds used in
Section 2. This would give equality, proving (2).

<a id="second"></a>

## 4. The scale of the displacements

There is a further restriction under (V). In Section 2 scale
$s$ by a power of 10 to make $0\le a<d$. Along the sequence
of polynomial identities,
$$
 \boxed{\max(|b|,|c|,|h|)\ll1+\operatorname{ht}(j_0),} \tag{5}
$$
where $\operatorname{ht}$ is logarithmic rational height.
The bound here is along the chosen sequence, with the fixed
degrees of Section 2, and can be taken on a set in the
ultrafilter. In particular if either $j$ or $(10E+1)/j$
is bounded, the displacements of $g,k,L$ from
$\gamma(e+1),\kappa(e+1),\ell(e+1)$ respectively are bounded
there. For the first case $j=j_0$ is constant. For the second
case $j_0$ is the reciprocal of the constant cofactor.

To prove (5), suppose we have instead rational coefficient
identities with $v=\max(|b|,|c|,|h|)\to\infty$ and
$\operatorname{ht}(j_0)=o(v)$. All coefficients of $J$ come
from a fixed finite set, since $J$ is a normalized factor of
$1+10^a s^d$ with $a$ bounded. By the leading coefficient
computed in Section 2 and the original digit interval of $j$,
$$
 \log_{10} j_0=L-\ell(e+1)+O(1)=h-\ell a+O(1).
$$
In particular $h=o(v)$. Use (V) at the new scale $v$ with
the decimal torus of $10^b,10^c$. The coefficients of $M_0,W,j$
are now in the small field.

As in [the second DD scale](dd-power-test.md#second-scale)
factor the polynomial (3) as a Gaussian norm. Its leading
term is that of $B^2$ since $p>0$ and $\deg j=l-d$.
After division by this leading coefficient the polynomial
is monic, of fixed degree, with coefficients of height
$O(v)$ and total logarithmic denominator outside $2,5$
of size $o(v)$. Take one monic factor whose product with
its conjugate gives this monic polynomial. Every coefficient
is an elementary symmetric function of a fixed number of
roots, so the monic equation and local root bounds in the DD
argument apply to all coefficients. Their real and imaginary
parts are rational, algebraic over the new decimal torus in
the sequence field, with height $O(v)$ and small denominators
outside $2,5$. The [finite-cover argument](window-torus.md#covers)
makes them rational over divided torus coordinates.

Thus (3) is a sum of two squares identically over this torus
**and** the independent variable $s$. Use the
[real rank argument](a1-pure-torus.md#rank) on their product.
On the positive orthant $J$ is positive and $GQ_0$ is bounded
above by $\sqrt{1+B^2}$. Every integral direction keeping $B$
fixed must keep both $G$ and $GM_0$ fixed by taking both
ends of the direction. It follows that $M_0,G,Z$ all have
proportional characters. But $M_0$ involves just $s$, so
$10^b,10^c$ must be constant on the new torus, contrary to
the choice of $v$. This proves (5).

### Fixed divisors or cofactors

For any fixed bound on $\min(j,(10E+1)/j)$, under (V)
**finitely many arithmetic rays cover all but finitely many
length tuples** $(e,g,k,\delta,L)$ of lifts. Here a ray
means a tuple of integral affine functions of a common
nonnegative integer with $e$ increasing. Indeed every
unbounded sequence with $e$ tending to infinity has an
infinite subsequence on a single ray by the rational slopes,
(5) and the three formulas for $\delta$. Rational slopes
with bounded displacement give only finitely many offsets
for each degree tuple. If no finite list covered all but
finitely many length tuples, enumerate the countably many
rays and choose one tuple of increasing $e$ outside each
successive initial list. This contradicts the subsequence
conclusion, since bounded $e$ gives a finite set by the
[balanced bounds](a1-balanced-windows.md#balanced).

Each resulting ray with limiting slopes as in Section 1
satisfies the strict inequality in
[the unconditional ray argument](a1-pure-rays.md#result).
Thus on a fixed such ray the projective numerator point is
already controlled by the ordinary Subspace Theorem. This
does not require a bound on the common divisor of the
three numerators.
