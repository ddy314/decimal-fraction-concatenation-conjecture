# Opposite squares in the full angular ball

Assume a legal point with $E\ge2418706$. Use the
[forms on the fourth lattice](a2-ray24-angle-basis.md) and count
primitive directions up to sign, with $T=\sqrt P$. In the equations
$$
 n^2=(3264P-625\mu^2)(z/2)^2-31P,\qquad
 (3b)^2=m^2P+2m u n+d u^2 ,
$$
using the other first root requires
$F=(3b)^2-4m u n$ to be a square.

**Theorem.** In the entire ball $T\le5^E/20$, at most **one**
direction has $F$ square. In the smaller ball $T\le z^{0.5005}$
each of the two lists of values $P$ and $F$ has at most **one
unordered pair** of distinct directions with the same rational
square class. More precisely, in such a pair
$$
 \begin{array}{c|c}
  \text{form}&\text{necessary exceptional direction in the pair}\\ \hline
  P &5^{v_5(\gcd(p,q_0))}>z^{0.396}\\
  F &5^{v_5(u)}>z^{0.493}
 \end{array}                                                     \tag{1}
$$
where $\zeta=p+i q_0$ is the [Gaussian image](a2-ray24-fourth-root.md#gaussian-image).
For each row in (1) at most one direction in the ball meets its
inequality. The two exceptional directions, if present, are distinct.

## One signed lift at 5

Write $g_0^2=U+iW_0$ for the Gaussian square with norm $k^2$.
One has $6h u=W_0p+Uq_0$ and $18b=\operatorname{Re}(\zeta g_0^2)+k\mu$
by the [angular formulas](a2-ray24-angle-directions.md#the-two-exceptional-strips).
Since $k<5.49z$, $|\mu|\le\sqrt S\,T/h<2.3T$ and $|n|\le\sqrt S\,T$,
$$
           |u|<0.074T,\quad |3b|<3.1zT,\quad 0<F<28z^2 T^2 .
$$
For the strict positivity use (6) of the basis calculation.
The case $u=0$ requires $T\ge k$ by $(U,W_0)=1$.

Suppose $W^2=F$ in the larger ball. The integers
$A=(3b-W)/2$, $B=(3b+W)/2$ satisfy
$$
 A+B=3b,\quad AB=m u n,\qquad
 (A-Ru)(B-Ru)=u\big(-3(r+Rb)+(R^2-d)u\big).                 \tag{2}
$$
In particular the last product is divisible by $Hu$.
Put $j=v_5(u)$. We have $5^j\le|u|<5^{E-3}$.
Since $3b\equiv Ru\bmod m$, the sum of the last two factors
has order $j$ at 5. Their product has order at least $4E-2+j$.
After choosing the sign of $W$ we therefore have
$$
                  A\equiv Ru\pmod{5^{4E-2}}.                  \tag{3}
$$
There is no loss of $j$ digits in this congruence.

For two such directions the integer $A_1u_2-A_2u_1$ is divisible
by $5^{4E-2}$, whereas its absolute value is below
$zT_1T_2\le z5^{2E}/400<5^{4E-2}$ by $|A|<5zT$.
Thus $A_i=\alpha u_i$ with the same rational $\alpha$.
By (2) the linear forms
$\alpha(3b-\alpha u)$ and $mn$ agree at both directions.
If they are distinct the equality holds on the plane.
It forces $F=(3b-2\alpha u)^2$ identically, contradicting
positive definiteness. This proves the first assertion.

The mixed signs on a single exceptional direction are prescribed
as well. At 2 one factor on the left of (2) is divisible by
$2^{2E+3}$. It cannot be $A-Ru$, since then the nonzero integer
$A^2-du^2$ would be divisible by $2^{2E+3}5^{4E-2}$ but have
absolute value below $30 z^2 T^2$.
Consequently
$$
 2^{E+3}\mid A,\qquad 5^{E-3}\mid B,\qquad
 5^{4E-2+j}\mid A^2-du^2 .                                    \tag{4}
$$
The first two follow by the sum in (2) and the last by (3) and
$5^j\mid A,u$. In the smaller ball this last condition implies
$5^j<z^{0.206}$. In particular an opposite square cannot be
the exceptional $F$ direction in (1).

## Repetitions without assuming a square

For primitive $v,w$ put $\delta=|[v,w]|$ in root coordinates.
In the smaller ball
$$
                1\le\delta\le T_v T_w/(225z)<z^{0.001}.
$$
For an integral quadratic form $L$ here let $L(v,w)$ denote
the symmetric bilinear value and $D_L$ the determinant of its
matrix in lattice coordinates. If $L(v)L(w)=a^2$ with $a>0$,
$$
       (a-L(v,w))(a+L(v,w))=D_L\delta^2.                     \tag{5}
$$
We use this only for $L=P,F$. Both have integral bilinear values,
by their definitions, and both factors are positive and at most $2a$.
Their smaller 5-adic order is at most $v_5(a)$.

For $P$ put $j(v)=v_5(\gcd(p,q_0))$. Then
$5^{j(v)}\le T_v<5^{E-3}$. After division by $5^{j(v)}$ the
Gaussian vector is on the line spanned by $(U,-W_0)$ modulo 5,
by the congruence for $u$. Its norm is a unit there since $5\nmid k$.
Hence $v_5(P(v))=2j(v)$. Also $5^{j(v)}\mid n(v)$ by the Gaussian
formula $h\mu+i n=\sigma\bar\zeta$.

For $F$ instead put $j(v)=v_5(u(v))$. Then $j(v)<E-3$.
We have $3kb-2Xu\equiv-kR u\bmod 5^{E-3}$ since
$X\equiv Rk\bmod G$. Thus $v_5(F(v))=2j(v)$ by (6) of the basis
calculation. The determinant of the linear forms $u,n$ is a unit
at 5. Indeed in an oriented basis
$$
                   \det(u,n)=3X
$$
by $mn=-3r-du$ and $\det(r,u)=mX$. This both distinguishes the two
exceptions in (1) and gives
$\min(j(v),j(w))\le v_5(\delta)$ for each choice of $j$.

Now $D_P=(225z)^2$ and $D_F=108 G m^2J$ by (6) and
$\det(u,b)=mk$. In particular $v_5(D_F)=5E-5$.
For each choice of form, (5) yields
$$
 5^{\max(j(v),j(w))}\ \ge\
 \frac{5^{v_5(D_L)+2v_5(\delta)-\min(j(v),j(w))}}{2a}
 \ \ge\ \frac{5^{v_5(D_L)}}{2a}.
$$
For $P$ the denominator is at most $2z^{1.001}$ and for $F$
at most $56z^{3.001}$. Since $5^{10000}>10^{6989}$ these prove
(1). Two exceptions for the same form would contradict
$\min(j(v),j(w))\le v_5(\delta)$. If one direction belonged to
two pairs of equal classes, the other two would also be a pair,
impossible by the same exception bound. This proves the theorem.

The criterion concerns the other first root at the original
decimal exponent. The given root and its integral second square
remain possible on every direction.

## Denominators throughout the same ball

For the change $\mu\mapsto-\mu$ use the denominator $D$ of the
[basis calculation](a2-ray24-angle-basis.md#the-denominator-and-its-common-prime-factors).
In the ball $T\le z^{0.5005}$ there are at most three directions
with $D\le6z^{0.4995}$, including the possible tangent $\mu=0$.
There are at most 64 directions with $D\le z^{0.936}$.
These statements apply to **all** primitive directions in the ball,
without enlarging it to include a second minimum.

Take orthonormal coordinates $(x,y)$ with $x$ along $\sigma$.
For $\rho=\sqrt d/h>2$ we have
$$
 \mu=\sqrt{1+\rho^2}\,x,\qquad 36q=y^2-\rho^2 x^2 .
$$
The distance to the nearer of the two lines $y=\pm\rho x$ equals
$$
            \frac{36|q|}{\sqrt{1+\rho^2}(|y|+\rho |x|)}.
$$
For $\mu\ne0$ this is below $18D$ since $|q|\le D|\mu|$.
Two such directions with $D\le6z^{0.4995}$ near the same line
would have absolute determinant below $216z$, contradicting the
covolume $225z$. The tangent contributes at most one more.

For the second bound the case of fewer than two directions is
immediate. Otherwise every length is at least $225z^{0.4995}$
by the same covolume. Thus any direction with $|q|\le z^{0.999}$
has distance below $z^{0.4995}$ from one of the two lines.
There are at most two of these. Every remaining direction with
$D\le z^{0.936}$ has $c=\gcd(q,\mu)>z^{0.063}$.
For 63 such directions the product bound (4) of the basis
calculation would give
$$
            z^{3.969}<\prod c\le 9S (z^{0.001})^{1953}
                    <7344 z^{3.953},
$$
an impossibility. This proves the second count.
