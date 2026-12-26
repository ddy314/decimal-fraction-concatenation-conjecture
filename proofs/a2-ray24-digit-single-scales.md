# A common change of coordinates across the scales

Use the [single-solution frame](a2-ray24-digit-single.md) $A,B$ at
$z=10^E$ and constants $a=2639/4$, $b=3720$, $c=744/5$. In particular
$$
    |B|^2+31|A|^2=z^2(a|A|^2+b z),\qquad \det(A,B)=c z^2 .
$$
There is a stronger obstruction when the changes at the auxiliary
scales use a common pair of directions. It applies in particular to
the explicit rational construction in that note. A separate estimate
on **any two integer directions** uses the original trace equation
and one algebraic power at the unit place above 5.

## The error at three auxiliary scales

Let $P$ be any rational projection of rank one, $P^2=P$. It can
be oblique. Take $K\ge1$ integral with $KP$ integral and write
$$
   L_t=I+(t-1)P,\qquad
   A_t=\sqrt t\,L_tA,\qquad B_t=\sqrt t\,L_tB .
$$
One may rotate or reflect both columns together at each scale.
Choose real numbers $10\le t_2$, $10t_2\le t_3$, $10t_3\le t_4$.
There are no box assumptions on the auxiliary frames. Set
$$
 \delta_t=\frac{|B_t|^2+31|A_t|^2}{(tz)^2}-a|A_t|^2-btz,
 \qquad V=\max(1,|\delta_{t_2}|,|\delta_{t_3}|,|\delta_{t_4}|).
$$
Then
$$
                       \boxed{\quad K V\ge\sqrt z.\quad}          \tag{1}
$$
There is also the effective bound, for $E\ge5$,
$$
 \boxed{\quad
 rE<154000\cdot4^4(1+\log 4)^2
      \left(4+\log\left(10^{68}K^{12}
          \max(1,V/\sqrt z)^8\right)\right).
       \quad}                                                   \tag{2}
$$
Here $r$ is either 1 or 3 as in the
[rotation at 5](a2-ray24-gram-congruences.md).
Thus at fixed $K$ the exponent $1/2$ in (1) can be increased by
a small positive constant for sufficiently large $E$. The elementary
bound (1) is stronger up to very large exponents.

Put
$$
 x=A/\sqrt z,\qquad y=B/z^{3/2},\qquad
 e=P x,\qquad f=(I-P)y,\qquad R=V/z.
$$
Then $|x|<2.4$, $|y|<87$, $|x\cdot y|>129$. The normalized columns
at $tz$ are $x+(t-1)e$, $y+(1/t-1)f$. The central trace is exact.
Consequently $D(t)=t\delta_t/(z(t-1))$ extends to the cubic
$$
 \begin{aligned}
 D(t)={}&-a |e|^2 t^3+a(|e|^2-2x\cdot e)t^2\\
   &+\left(-2y\cdot f+|f|^2+31(|e|^2-|x|^2)/z^2\right)t
          -|f|^2-31|x-e|^2/z^2 .
 \end{aligned}                                                  \tag{3}
$$
At the three auxiliary arguments $|D(t_i)|\le10 R/9$. Write
$D(t)=-a|e|^2\prod_{i=2}^4(t-t_i)+Q(t)$. The quadratic interpolant
$Q$ has coefficient sum at most $5R$, since each Lagrange polynomial
has coefficient sum at most $(11/9)^2$. Comparing constant terms gives
$$
    a |e|^2 t_2t_3t_4 + |f|^2+31|x-e|^2/z^2=-Q(0)\le5R.          \tag{4}
$$
All three terms have the same sign. Every coefficient of $D$ is
therefore at most $5R(1+1.1^3)<12R$ in absolute value.

Suppose $R<1/30$. Then $|e|<.001$, $|f|<.41$ by (4).
The vectors $e,y-f$ are in the image line of $P$ and $f,x-e$
are in its kernel line. Thus
$$
  |x\cdot e|\ge\frac{129-2.4\cdot.41}{87+.41}|e|>1.4|e|,
  \qquad
  |y\cdot f|\ge\frac{129-87\cdot.001}{2.4+.001}|f|>50|f|
$$
with the strict inequalities for nonzero vectors. By the quadratic and
linear coefficients of (3),
$$
  2a|x\cdot e|\le17R,\qquad
  2|y\cdot f|\le17R+180/z^2 .
$$
In particular $|e|,|f|\le R$ since $R\ge1/z$. Both $P$ and $I-P$
have operator norm below two. Indeed
$P=[e\ \ y-f][x\ \ y]^{-1}$ and $\det(x,y)=c$, giving the bound
$(.001\cdot87+(87+.41)\cdot2.4)/c$, and the complementary
projection has the same norm by the rank-one formula or by singular
values.

If $e\ne0$, integrality gives $1\le |KPA|\le K V/\sqrt z$.
If $e=0$, a nonzero row of $KP$ kills the primitive pair $A$
and so has length at least $|A|>2\sqrt z$. Thus $K>\sqrt z$ in
this case. For $R\ge1/30$, (1) follows directly since $\sqrt z>30$.

## Two independent directions at one solution

Take arbitrary independent integral row vectors $p,q$. Write
$$
 H=\max(|p|,|q|),\qquad
 M=\max(H,|q A|,|p B|/z).
$$
There is a uniform restriction on making the two projections small,
$$
   \boxed{\qquad
 rE<154000\cdot4^4(1+\log4)^2
       \big(4+\log(10^{64} H^4 M^8)\big),\qquad E\ge5 .
         \qquad}                                                 \tag{5}
$$
This statement is independent of auxiliary scales or projections.

Put $P_1=|p|^2$, $Q_1=|q|^2$, $J=p\cdot q$, $d=\det[p;q]$,
$C=cd$, $u=pA$, $m=qA$, $w=pB$ and $l=qB$.
Then $ul-mw=Cz^2$ and
$d^2|A|^2=Q_1u^2-2Jum+P_1m^2$. Set $F=(w^2+31u^2)/z^2$.
Multiplying the original trace equation by $d^2u^2$ gives
$$
 \begin{aligned}
 0={}&(F-a u^2)(Q_1u^2-2Jum+P_1m^2)
     +2Cw(P_1m-Ju)+P_1 C^2z^2-bd^2zu^2.                     \tag{6}
 \end{aligned}
$$
The substitution $ul=Cz^2+mw$ does not require $u\ne0$.

Use the [integral rotation](a2-ray24-rotated-gram.md) with
$s^2=-31$, $n=\lfloor E/3\rfloor$, $q_0=10^{E-3n}$,
$\pi=(1\pm s)(1\pm 2s)/2$, $\alpha=\pi^{2n}$, with signs
chosen by the original solution. Then
$$
 \beta=80(w+s u)/\alpha\in\mathbb Z[s],\qquad
 B_0=6400 q_0^2,\qquad F=\beta\bar\beta/B_0 .
$$
The nonzero vector $p$ cannot kill both columns, hence $\beta\ne0$.
At the place over 5 where $\pi$ is a unit,
$v_5(\bar\alpha)=6n$. Since $6n-1\ge E$,
$$
         w\equiv s u,\qquad
         u\equiv\alpha\beta/(160s)\pmod{5^E} .
$$
Take $D_0=160s$, $Y=\beta X/D_0$ and form
$$
 \mathcal P(X)=20 B_0 D_0^4
 \left((F-aY^2)(Q_1Y^2-2JYm+P_1m^2)+2CsY(P_1m-JY)\right).
$$
It lies in $\mathbb Z[s][X]$, and its degree is four by
$-a Q_1\ne0$ and $\beta\ne0$. Equation (6) gives
$v_5(\mathcal P(\alpha))\ge E$. To justify substitution even
when $5\mid D_0$, first distribute the prefactor. The polynomial
in $u,w$ after multiplication by $20 B_0 D_0^4$ is integral at
5, including the last two terms of (6) with their factors of $z$.
The displayed approximations for $u,w$ are integral at this place.

The complex bounds $|F|\le 2M^2$, $|\beta|\le56000 M$ follow
from $|u|\le2.4H\sqrt z$ and $|w|\le M z$. With $|D_0|<900$,
$|C|<150H^2$ they give $\|\mathcal P\|_1<10^{32} H^2 M^4$.
For example after removing $20B_0 H^2 M^4$ the bound is
$$
 (2\cdot900^2+660\cdot56000^2)(56000+900)^2
    +1800\cdot56000\cdot900^2(56000+900).
$$
Define $\mathcal Q(X^2)=\mathcal P(X)\mathcal P(-X)$.
This is a nonzero polynomial of degree four in $X^2$, with
coefficient sum below $10^{64}H^4 M^8$, and
$v_5(\mathcal Q(\pi^{4n}))\ge E$. The
[polynomial estimate at the unit place](a2-ray24-gram-elimination.md#a-polynomial-at-a-power)
applied with degree four and $j=0$ proves (5).

To deduce (2) when $R<1/30$, take a nonzero row $p$ of $K(I-P)$
and a nonzero row $q$ of $KP$. They are independent since right
multiplication by $P$ kills the first and fixes the second.
Then $H\le2K$, $M\le2K\max(1,V/\sqrt z)$ by the estimates on
$e,f$. For $R\ge1/30$, $V/\sqrt z\ge z^{1/2}/30$, so (2)
already follows from $r\le3$.

## Recognizing the scales from their metrics

It suffices that the normalized metrics $M_i^t M_i/t_i$ of the
[single-solution test](a2-ray24-digit-single.md) agree with a
rational symmetric matrix polynomial $G(t)$ of degree at most two
such that $G(1)=I$, $\det G(t)=t^2$ identically. For example the
determinant identity is automatic from agreement at five distinct
scales, including $1$, when $\det M_i=t_i^2$. Under the real box
in that test there is then a rational projection $P$ as above with
$G(t)=L_t^t L_t$.

Indeed, write $G(t)=G_0+tG_1+t^2G_2$. At every positive argument
it is positive definite by continuity from $1$. Thus $G_0,G_2$
are positive semidefinite and singular. If either vanishes, the
identity $G(1)=I$ gives $G(t)=tI$ by diagonalizing the remaining
coefficient and using the determinant. This would give
$|M_2 A|^2/(t_2 z)=t_2 |A|^2/z$ outside the box. If both have
rank one they have distinct kernels, since on a common null
direction the linear coefficient equals one in a unit basis and
the coefficient of $t$ in the determinant would be positive.
Choose a rational basis in $\ker G_2,\ker G_0$ in this order.
In these coordinates the coefficients of $t$ and $t^3$ in the
determinant show both diagonal entries of $G_1$ vanish. Thus the
quadratic matrix in this basis is its value at $1$ conjugated by
$\operatorname{diag}(1,t)$ under congruence. This is precisely
$L_t^t L_t$ in the original basis with $P$ the projection onto
$\ker G_0$ along $\ker G_2$.

The [checker](../checks/ray24/digit_agent_single_scales.py) verifies
the cubic, the interpolation bounds, (6), the unit-place polynomial
and its height, and the metric criterion. These bounds obstruct a
construction of sufficiently accurate neighbouring frames in a common
basis. A first solution need not admit such accurate frames.
