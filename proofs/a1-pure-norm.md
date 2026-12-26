# A1. A dyadic sign and a displacement inequality on the pure rays

<a id="result"></a>

## 1. Consequences for pure equal prefixes

In the [pure family](a1-pure-torus.md#statement) with $e\ge1$,
assume [the truncated inequality (V)](window-torus.md#scope).
There is an absolute $\epsilon>0$ such that, outside a finite set,
$$
 \boxed{\begin{gathered}
               L\le(2-\epsilon)e,\qquad
               \log_{10}((1+10^{e+1})/j)\ge\epsilon e,\\
 \delta\le g\quad\Longrightarrow\quad 2g\ge L+\epsilon e .
 \end{gathered}} \tag{1}
$$
For $\delta>g$ one still needs $L=2\delta$ and $\delta-g=o(e)$
on any infinite sequence by the [original limiting
inequality](a1-pure-torus.md#statement). The bounds are ineffective.

There is also a parity test. With convergent length ratios
write $\ell=\lim L/e$, $\gamma=\lim g/e$, $\kappa=\lim k/e$.
On the resulting polynomial identities, set
$R=L-\ell(e+1)$, which is an integer. Then
$$
 \boxed{R\notin\{0,1,2\}\quad\Longrightarrow\quad
                     j\equiv3\bmod4,\qquad e\text{ even}.} \tag{2}
$$
Here and in the [local root tests](a1-pure-inert.md#result)
the statement about identities holds on a set in the chosen
ultrafilter. Independently, [the word modulo 20](a1.md#a1-k05)
gives this parity for all $\delta\ge g+2$.

**Correction to the earlier norm test.** A unique lowest term
of a Gaussian norm need not have its coefficient in the norm
group. See the [counterexample and gap lemma](window-dyadic-norm.md#gap).
The arguments below prove (1) without that assertion. We restrict
the former general parity conclusion to the stated hypotheses.
In particular (2) alone does not settle $\delta=g+1$.

The argument after reduction to one variable is independent
of (V). It compares the real and dyadic sizes at the same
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

## 3. Two inequalities at a balanced point

Use
$$
 \begin{gathered}
 \xi=(e+1+g+k)/(1+\gamma+\kappa),\\
 x=e+1-\xi,\quad y=g-\gamma\xi,\quad z=L-\ell\xi,\qquad
 R=L-\ell(e+1).
 \end{gathered}
$$
The leading coefficient of $J$ found above gives
$a(\ell-1)\in\mathbb Z$, so $R\in\mathbb Z$. We claim
$$
 \boxed{y+\min(0,x)<0,\qquad
   w:=z+(2-\ell)\min(0,x)>0.} \tag{4}
$$
For the real comparison multiply the original value of $s$
by $10^{-\xi/d}$. Then $B=1$, $M_0=10^x$ and $G=10^y$.
Since $\Delta\ge0$ and $j$ is positive,
$$
                     10^y(1+10^x)<\sqrt2 . \tag{5}
$$
If $y+\min(0,x)\ge0$ the left side is at least two.

For the dyadic comparison use weight $\lambda$ on $M_0$,
that is $(\lambda-a)/d$ on $s$, and write $v$ for the
Gauss valuation. Put
$$
 P=GQ_0,\qquad C=G j/W,\qquad
 w_\lambda=v(P/C)=R+\ell\lambda+(2-\ell)\min(0,\lambda).
$$
At $\lambda=x$ we have $v(B)=0$ and $v(P)=y+\min(0,x)<0$.
For every weight where $v(P)<\min(0,v(B))$, we have
$$
                         w_\lambda>0 . \tag{6}
$$
To prove this, first take $\lambda$ irrational. Normalize
the three ratios on the [sphere](a1-pure-torus.md#statement)
by their common norm and denote the resulting rational functions
by $X_1,X_2,X_3$. The word and sphere become
$$
             \sum X_i^2=1,\qquad P=BX_1+X_2-C(1-X_3).
$$
All three valuations are nonnegative. Otherwise the negative
minimum $m$ must occur at least twice by the sphere. Then in
$$
 (1+X_1+X_2+X_3)^2
       =2(1+X_1+X_2+X_3+X_1X_2+X_1X_3+X_2X_3)
$$
the right side has valuation $1+2m$. If all three valuations
are equal the three products still have nonzero sum in the
initial form, since after division by one of them all reduce
to 1 in $\mathbb F_2$. This would give value $1/2$ in the
group $\mathbb Z+\mathbb Z(\lambda-a)/d$, impossible.
Thus $v(C)\le v(P)$ by the word. This gives $`w_\lambda\ge0`$
on the indicated open interval by continuity. The function
is strictly increasing there, proving (6) and (4).

Suppose $2\gamma=\ell$ and $\delta\le g$. We have $L<2g$
by [the three regimes](a1.md#a1-k06). If $x\ge0$, (4)
gives $g<\gamma\xi<L/2$, a contradiction. If $x<0$, (4)
gives $R>-2x>0$. At the original decimal argument we have
$j\ge10^{L-e-1}$ and $J=10^{(\ell-1)(e+1)}(1+o(1))$
by the leading coefficient and the small heights.
Thus $j_0\ge(1-o(1))10^R$. But $2f=l$ and evaluating
the polynomial (3) at zero gives
$$
                 0\le\Delta(0)=1-2j_0\,10^{2g-L},
$$
which is impossible. This rules out equality of limiting slopes.

<a id="sign"></a>

### Extracting a sign with an error bound

At the balanced weight write
$$
        a_*=-2v(P)=-2(y+\min(0,x)).
$$
In particular (5) gives
$$
              a_*>2\log_{10}(1+10^{|x|})-\log_{10}2 .
              \tag{7}
$$
We give two sufficient tests.

* If $w\ge1$ and $a_*+w-1>1$, then $j_0\equiv3\bmod4$.
* If $w<1$, $a_*>w$, and either $x<0$, or $R<0$,
  or $\ell=2$, then the identity is impossible.

For the first test perturb $\lambda$ slightly upwards from
$x$, choosing it irrational with $`w_\lambda>1`$. In (3) divide
by $-2PC$. We get
$$
       1+P/(2C)-(1+B^2)/(2PC).
$$
The second term has positive weight, and the last has weight
greater than 1 by the strict hypothesis and continuity.
Now $P/(2C)=W(Q_0/j)/2$ is a polynomial with strictly
positive exponents. Also $-2PC$ is a monomial times $Q_0J$.
After division by its lowest term this last product is 1
plus positive-weight terms, all on one side of exponent zero
by Section 2. If both factors use positive exponents we combine
them. The [one-sided factorization](window-dyadic-norm.md#split)
therefore requires the odd part of the selected monomial to be
$1\bmod4$. This odd part is $-j_0\bmod4$. Notice that the
estimate on the omitted term is needed here.

For the second test take a sufficiently close irrational weight
so all strict comparisons persist. Put $U=(1+B)/P$.
Then $(1+U^2)$ is a Gaussian norm, and
$$
  \frac{\Delta}{P^2(1+U^2)}
                  =-1-2C/P+E,\qquad v(E)>1 . \tag{8}
$$
Indeed $`\min(0,2v(B))-2v(P)>w_\lambda>0`$. The error numerator
after removal of $-1-2C/P$ has terms
$2(1+B+B^2)/P^2$ and $2(C/P)U^2$. Both have weight greater
than 1. For $x<0$ the Laurent expansion of $C/P=j/(WQ_0)$
has strictly negative powers, by expansion at infinity.
For $\ell=2$ this ratio is a negative power times a constant.
Otherwise in the remaining case $R<0$ we have $x>0$ by (4).
Expand $J/Q_0$ at zero. At weight $\lambda=0$ its coefficients
including the degree weights are integral, by Section 2 and
formal inversion. Thus all terms of $2C/P$ of nonnegative
degree have weight at least $1-R>1$ at the chosen positive
weight. The other terms have positive weight by $`w_\lambda<1`$.
By [the same factorization](window-dyadic-norm.md#split), (8)
would give a norm with constant factor $-1\bmod4$, impossible.

For $R\le-1$ we have $x>0$ and $`a_*>2x-\log_{10}2>w`$.
If $w\ge1$ then $x\ge1$ and $a_*>1$. For $R\ge3$ and $x\ge0$
we have $w\ge3$. For $R\ge3$ and $x<0$, (7) and $w=R+2x$
give $a_*+w-1>1$, so the second test also applies if $w<1$.
This proves (2) since $j\equiv j_0\bmod4$ and odd $e$ makes
$1+10^{e+1}$ one more than a square, all its prime factors
being $1\bmod4$.

<a id="cofactor"></a>

### The full-degree divisor

Finally suppose $\ell=2$. Then $j=j_0 Q_0$, so $h_0=1/j_0$
is a positive odd integer. Each prime $p_0\equiv3\bmod4$ of
$h_0$ has even valuation there. To see this give $s$ a sufficiently
small positive irrational weight with coefficient valuation at
$p_0$. The term $-2G^2Q_0^2/(W h_0)$ in (3) alone leads, and
its coefficient valuation must be even since conjugation preserves
the integral valuation over this inert prime. Hence $h_0\equiv1\bmod4$.

Here $R\le0$ by the digit bound $L\le2e+2$. By (2) we only
need $R=0$, so $w=2x>0$. At the real balanced point put
$N=10^x$. Since $j$ has $L-e$ digits at the original argument,
$j_0\ge10^{e+1}/(1+10^{e+1})>0.99$ for $e\ge2$.
The full real inequality from (3) gives
$$
       10^{a_*}\ge \frac{(1+N)^2}{2}(1+1.98/N^2).
$$
For $N\ge\sqrt{10}$ the right side is increasing and exceeds
10 at the endpoint. This contradicts $h_0\equiv1\bmod4$ by
the first test. For $1<N<\sqrt{10}$ divide by $N^2$.
The resulting lower bound is decreasing and exceeds one at
$\sqrt{10}$. This gives $a_*>2x=w$, contradicting the second
test. Thus $\ell=2$ is impossible.

The uniform margins in (1) follow by taking convergent
subsequences of all length ratios if either margin failed.
These ratios are bounded by the [pure-prefix bounds](a1-balanced-windows.md#pure),
and $`\log_{10}((1+10^{e+1})/j)=2e-L+O(1)`$.

<a id="second"></a>

## 4. The scale of the displacements

There is a further restriction under (V). In Section 2 scale
$s$ by a power of 10 to make $0\le a<d$. Along the sequence
of polynomial identities,
$$
 \boxed{\max(|b|,|c|,|h|)\ll1+\operatorname{ht}(j_0),} \tag{9}
$$
where $\operatorname{ht}$ is logarithmic rational height.
The bound here is along the chosen sequence, with the fixed
degrees of Section 2, and can be taken on a set in the
ultrafilter. In particular if either $j$ or $(10E+1)/j$
is bounded, the displacements of $g,k,L$ from
$\gamma(e+1),\kappa(e+1),\ell(e+1)$ respectively are bounded
there. For the first case $j=j_0$ is constant. For the second
case $j_0$ is the reciprocal of the constant cofactor.

To prove (9), suppose we have instead rational coefficient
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
the choice of $v$. This proves (9).

### Fixed divisors or cofactors

For any fixed bound on $\min(j,(10E+1)/j)$, under (V)
**finitely many arithmetic rays cover all but finitely many
length tuples** $(e,g,k,\delta,L)$ of lifts. Here a ray
means a tuple of integral affine functions of a common
nonnegative integer with $e$ increasing. Indeed every
unbounded sequence with $e$ tending to infinity has an
infinite subsequence on a single ray by the rational slopes,
(9) and the three formulas for $\delta$. Rational slopes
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
