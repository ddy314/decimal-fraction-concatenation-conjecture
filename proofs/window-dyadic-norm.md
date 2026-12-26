# A dyadic trace test for rational function norms

<a id="trace"></a>

## 1. Reduction one unit above a square

Give $s$ weight $a/d$ in lowest terms, $d>0$, and use the
Gauss valuation $v$ extending $v_2$ on $\mathbb Q_2(s)$.
Write $t$ for the reduction of $2^{-a}s^d$. The residue field
is $\mathbb F_2(t)$. This follows by dividing numerator and
denominator by one leading monomial of the denominator.
Use the same weight over $\mathbb Q_2(\mathrm i)$ with
$\mathrm i^2=-1$ and write $N$ for conjugate product.

Suppose $v(R)\ge0$ and
$$
                 1+2R=N(F),\qquad F\in\mathbb Q_2(\mathrm i)(s).
$$
Then for some $u,v_0\in\mathbb F_2(t)$,
$$
 \boxed{\ \bar R=u^2+u+t v_0^2,\qquad
                 d\ \text{odd}\ \Longrightarrow\ v_0=0.\ } \tag{1}
$$
In particular the constant coefficient of the Laurent expansion
at $t=0$ of $\bar R$ is zero. When $d$ is odd, a single nonzero
monomial is impossible, including a constant. For nonzero
exponent this follows from the even pole orders of $u^2+u$
and repeated subtraction of $t^{2j}+t^j$.

To prove (1), conjugation preserves the valuation and
$$
               v(\operatorname{Tr}z)\ge v(z)+1/2 . \tag{2}
$$
Indeed for a Gaussian rational coefficient $x+\mathrm i y$
over $\mathbb Q_2$ the valuation is $\min(v_2(x),v_2(y))$
with an extra $1/2$ in case of equality for nonzero $x,y$.
This proves (2) coefficientwise for polynomials. For a rational
function first multiply through by the norm of its denominator.

Put $z=F-1$. Then $2R=\operatorname{Tr}z+N(z)$ forces
$v(z)\ge1/2$ by (2). Write $z=x+\mathrm i y$ over $\mathbb Q_2(s)$.
Both $x$ and $y$ have nonnegative valuation by (2) applied to
$z$ and $\mathrm i z$. Also $w=x-y$ has valuation at least
$1/2$ by $z=w+(1+\mathrm i)y$. Consequently
$$
        R=x+y^2+yw+w^2/2,\qquad
        \bar R=\bar y+\bar y^2+\overline{w^2/2}.
$$
The last term vanishes unless $v(w)=1/2$, which requires
even $d$ and odd $a$. In that case
$w=2^{(1-a)/2}s^{d/2}w_0$ with $v(w_0)=0$, giving (1).

The extra summand is necessary for even $d$. For example,
at weight $1/2$, $1+s^2=N(1+\mathrm i s)$ gives $\bar R=t$.

<a id="conic"></a>

## 2. Application to four terms

If $\Delta=A^2+B^2-P^2-2PV$ is a norm and $H=A+B+P\ne0$,
then
$$
             \Delta/H^2=1-2(P^2+PV+AB+AP+BP)/H^2 .
$$
When $v(H)=\min(v(A),v(B),v(P))$ and $v(PV)\ge2v(H)$,
the quotient following the factor $-2$ satisfies (1) on
reduction. In particular, if $P$ alone has least weight and
$v(V)>v(P)$, its reduction would be 1, an impossibility.
The same calculation works with Laurent polynomials throughout.

<a id="gap"></a>

## 3. Leading coefficients at irrational weights

For a nonzero Laurent polynomial $P\in\mathbb Q_2[s,s^{-1}]$
give $s$ an irrational weight $w$, with coefficient valuation
$v_2$. Denote the exponent of the unique term of least weight
by $j$. Write $g_-,g_+$ for the gaps to the least weights
strictly to the left and strictly to the right of $j$, taking
an empty side to have infinite gap.

If $P$ is a sum of two squares in $\mathbb Q_2(s)$, then $j$
is even. Moreover,
$$
 \boxed{g_-+g_+>1\ \Longrightarrow\
    \text{the odd part of }[s^j]P\text{ is }1\bmod4.} \tag{3}
$$
Here the odd part of $c$ is $2^{-v_2(c)}c$.
Both sides matter. For $0<w<1/2$,
$$
           P=N(1+s+(1+\mathrm i)/s)
             =3+2s+2/s+s^2+2/s^2
$$
has leading coefficient 3, and the gaps sum to 1.

To prove (3), write $P=N(F)$ with $F$ a Gaussian Laurent
polynomial. Indeed the orders at zero and infinity of a
rational function norm are even. Each self-conjugate monic
irreducible factor has even order, and conjugate pairs have
equal orders. Assign half of each even order and one side of
each pair to $F$. The top coefficient is a norm by the same
property of the rational representation at infinity.

The exponent $j$ is twice the exponent of the lowest term of
$F$ by multiplicativity of Gauss valuations. Divide $F$ by
that monomial, including its coefficient, and $P$ by the
corresponding norm. This preserves the gaps and the odd part
modulo 4 since a nonzero norm in $\mathbb Q_2$ has odd part
$1\bmod4$. Indeed divide its Gaussian argument by a power of
$1+\mathrm i$ and use that a unit has one even and one odd
coordinate.

Now $`F=1+\sum_{i\ne0}a_i s^i`$ with all displayed terms of
positive weight. The constant coefficient of the norm is
$$
           1+\sum_{i>0}\operatorname{Tr}(a_i\overline{a_{-i}}).
$$
If it differs from 1 modulo 4, some pair of opposite terms
has weights summing to at most $1/2$ by (2). Thus the minimum
weights $m_-,m_+$ of the terms of $F$ on the two sides are
both strictly below $1/2$ and their sum is at most $1/2$.
On each side the corresponding minimum term contributes to
$P$ a diagonal term of weight $`2m_\pm`$. Every mixed term on
that side uses at least one factor on that side and gains
$1/2$ in the trace. Its weight is at least $`m_\pm+1/2>2m_\pm`$.
Consequently $`g_\pm=2m_\pm`$, contrary to the hypothesis of (3).

<a id="split"></a>

## 4. Separating the positive and negative powers

Here is a version suitable for products of several polynomials.
Keep the irrational weight and write $v$ for the Gauss valuation.
For a rational function $P$ suppose
$$
 \frac{P}{c s^j}=(1+U_-)(1+U_+)+E,\qquad
 v(U_\pm)>0,\quad v(E)>1, \tag{4}
$$
where $c\in\mathbb Q_2^\times$, the terms of $U_-$ have strictly
negative exponents and those of $U_+$ strictly positive exponents.
Convergent Laurent expansions with respect to the weight are
allowed. If $P$ is a Gaussian norm, $j$ is even and the odd
part of $c$ is $1\bmod4$.

Indeed, work in the completion of the Gaussian Laurent ring
for this weight. A series has only finitely many terms below
any given weight bound. The three projections to negative,
constant and positive powers cannot lower valuation.
Every nonzero rational function has a Laurent expansion there
by extracting the lowest monomial of the denominator and using
a geometric series. Every series $1+U$ with $v(U)>0$ factors
uniquely into a constant, a series with only negative powers
besides its constant 1, and a series with only positive powers
besides its constant 1, each factor differing from 1 by terms
of positive weight.

For existence, multiply the three factors given by adding 1
to the projections of $U$. After division by this product the
remaining error has valuation at least $2v(U)$. Iterate and
take the convergent products. For uniqueness, divide two
factorizations. Inverses preserve the respective one-sided
conditions. If the resulting three deviations from 1 are not
all zero, their least weight survives in the product by disjoint
support. In particular the constant factor is multiplicative.
It differs from 1 by weight at least $v(U)$.

Apply the factorization to a Gaussian argument of $P$ after
removing its lowest monomial. Conjugation preserves the
projections, so the constant factor of $P/s^j$ including its
lowest coefficient is a Gaussian norm. On the other hand
(4) gives this factor as $c$ times a unit differing from 1
by weight greater than 1, by dividing first by the displayed
one-sided factors. The ratio is rational over $\mathbb Q_2$
and thus $1\bmod4$. This proves the assertion.

<a id="residue"></a>

## 5. All terms through a gap of one

As in Section 1 let $v(s)=a/d$ in lowest terms and put
$T=2^{-a}s^d$, with reduction $t$. Suppose $P\in\mathbb Q_2(T)$
has valuation zero and $F$ is a Gaussian norm in $\mathbb Q_2(s)$
with
$$
                    v(F-P)\ge1 .
$$
Then in $\mathbb F_2(t)$ we have
$$
       \boxed{\bar P \in
       \mathbb F_2(t)^2 \ \cup\ t\,\mathbb F_2(t)^2 .} \tag{5}
$$
In particular **every nonzero finite root or pole has even
order**. For odd $d$ only the square alternative occurs.
The hypothesis controls the full interval of weights below
one, including fractional weights. Ordinary reduction in the
residue field alone would lose this information for even $d$.

For odd $d$ one can use the leading parts of the two conjugate
factors. Indeed a Gaussian rational function of valuation zero
has reduction in $\mathbb F_2(t)$, unchanged under conjugation.
In a numerator or denominator any two lowest terms have
indices differing by a multiple of $d$, since coefficient
valuations belong to $\frac12\mathbb Z$ and $d$ is odd.
The same holds for the shift when dividing the two lowest
parts. Thus the norm reduces to a square.

Suppose $d=2m$. Choose integers $u,v_0$ with $au+dv_0=1$,
and let $\pi=2^{v_0}s^u$. Then $\pi^d=2T^u$. Over
$\mathbb Q_2(T)$ the powers $1,\pi,\ldots,\pi^{d-1}$ form
a basis, with pairwise distinct valuations modulo one. Indeed
the extension has degree at most $d$ and these powers are
independent. The integral elements therefore have integral
coefficients in that basis. Modulo the ideal of elements of
valuation at least one their ring becomes
$$
           k[\pi]/(\pi^{2m}),\qquad k=\mathbb F_2(t).
$$

Write $F=x^2+y^2$. By (2) the valuations of $x,y$ are at
least $-1/2$ and $x+y$ is integral, since $x+\mathrm i y$
is a unit. In the displayed ring let $X,Y$ denote the
images of $x+y,\ \pi^m y/T^u$. Put $C=t^u$. Then
$$
          \bar P=X^2+C Y^2+\pi^m XY . \tag{6}
$$
In fact the identity follows by expanding
$(x+y)^2-2(x+y)y+2y^2$ before reduction.
Write $X_0,Y_0$ for the constant terms in $\pi$. If either
vanishes then (5) follows, since $u$ is odd.

Otherwise put $`z=Y/X=\sum_{j<2m} z_j\pi^j`$, and let
$h=1+Cz_0^2$. The derivation $\partial=(dC/dt)^{-1}d/dt$
of $k$ extends by fixing $\pi$. We have
$\bar P=X_0^2 h$. Applying $\partial$ to (6) and using
$\partial\bar P/\bar P=z_0^2/h$ gives
$$
         z^2+z_0^2=\pi^m\big(z_0^2 z+h\,\partial z\big).
         \tag{7}
$$
There is a nonzero finite point over the algebraic closure
where $z_0$ is regular and nonzero and $h$ vanishes.
Indeed write $t^{(u-1)/2}z_0=A/B$ in lowest terms.
The polynomial $B^2+t A^2$ has at least two monomials of
opposite parities and hence a nonzero root. Neither $A$
nor $B$ vanishes there by coprimality. Also $dC/dt$ is a
unit there.

Start with $j=0$. Whenever $j<m$ and $z_j$ is regular
and nonzero at this point, the coefficient at $\pi^{m+j}$
on the right of (7) is regular and nonzero. Hence $m+j$
is even and $`z_{(m+j)/2}`$ has the same property. This
gives a strictly increasing sequence of integers below $m$,
impossible. This proves (5).
