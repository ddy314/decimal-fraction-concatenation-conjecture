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
