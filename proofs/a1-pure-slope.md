# A1. A strict half-slope bound for pure equal prefixes

<a id="result"></a>

## 1. Statement

Take the [pure balanced case](a1-balanced-windows.md#pure) with
$g=0$, $b_1=b_2=10^e$, $e\ge6$, $b_3=10^{e+\delta}j$ and
$(j,10)=1$. Let $H=b_3\mathcal R$ and $D=\gcd(j,H-a_3)$.
There are absolute constants $\epsilon>0$ and $C_0$ such that

$$
 \boxed{k\le (1/2-\epsilon)\delta+
     C_0(1+e-\delta+\log_{10}D).} \tag{1}
$$

In particular the limiting upper slope is **strictly below**
$1/2$ when $e-\delta+\log D=o(\delta)$. The argument is elementary.
It uses no finite enumeration and we do not compute the constants.
There is also a [moving-depth version](a1-moving-slope.md#result)
and an [argument below the half-slope](a1-slope-directions.md#statement).
Only the part of $j$ assigned to $H-a_3$ enters the error term.
Indeed [the complementary sign](a1-pure-depth.md#small-k)
assigns the whole of every prime power of $j$ to one of
$H-a_3,H+a_3$.

We use the following consequence of
[the two bounds at zero depth](a1-balanced-windows.md#moving-band),

$$
 k\le e+\delta+1,\qquad 12k+13\delta<36e+50 .
$$

If (1) failed, take $\epsilon=1/i$ and $C_0=i$ for successively
larger positive integers $i$. The first bound forces
$\delta\to\infty$ and $e-\delta+\log D=o(\delta)$.
By the second, passing to a subsequence gives

$$
 k/\delta\longrightarrow \theta,\qquad
 \tfrac12\le\theta\le23/12 .
$$

We rule out this entire compact interval. Sections 3 and 4
exclude $\theta>1/2$. Section 5 treats the endpoint.

### Size conventions

Write

$$
 M=10^\delta,\quad E=10^e,\quad N=10E/M,\quad Z=10^k,\quad
 h=(10E+1)/j,\quad x=a_1,\quad y=a_2 .
$$

Thus $hj=NM+1$, $N\ge10$, $N^2/10<h<2N^2$ and
$m_3=n_3=3\delta$ by [the pure prefix restrictions](a1-pure-depth.md#result).
In particular $M$ is the scale of both $E$ and $j$ up to
factors $M^{o(1)}$. Call a rational quantity small if both
its absolute numerator and positive denominator in lowest terms
are at most $M^{o(1)}$. A fixed number of rational operations
preserves smallness. Use $O_*(A)$ for a real size bound
$M^{o(1)} A$, without any assertion on denominators. Write
$X\asymp_*Y$ for positive quantities bounded by each other
in this sense.

Both $N$ and $D$ are small. A rational with small denominator
and size at most $M^{-c}$ for fixed $c>0$ must vanish eventually.
In particular a polynomial of bounded degree and small rational
coefficients that vanishes at an argument of size $\ge M^c$
must be identically zero, by the root bound. Congruences of
rationals below are taken after clearing small denominators.

<a id="identities"></a>

## 2. Two coefficients with denominators independent of $Z$

Let $U=(H-a_3)/M^2$, $V_0=(H+a_3)/j^2$, and use
$L=-\lambda$, $\mu$ from [(17)](a1-pure-depth.md#small-k).
In particular $U$ is integral, $D^2 V_0$ is integral and

$$
 x^2+y^2=UV_0,\qquad V_0=-2hU+NM(hL-\mu).
 \tag{2}
$$

The denominators of $L,\mu$ are small even when $Z$ is large.
Indeed with $a=2Zx/N-hU/N^2$ and $b=2y/N$ use
$\mu=V_0-ha$ and $L=b-2a-j\mu$. Also $L=O_*(Z)$ since
$L=(b+2U-a)/(hj)$, $x\asymp_*M$, $y\asymp_*MZ$ and
$U\le H/M^2=O_*(MZ)$.

Put

$$
 J=Zx-y,\qquad C=2N^2+h,\quad B=h-2N^2,\quad \gamma=B/C<0 .
$$

Eliminating $a,b$ in (17) gives

$$
 \begin{aligned}
 U&=\frac{N^2(NM+1)L+2NJ}{C},\\
 Zx&=\frac{hN^2 M}{C}L-\frac{Nj}2\mu+
                     \gamma(J+NL/2).
 \end{aligned} \tag{3}
$$

For instance $J=N(a-b)/2+hU/(2N)$ and
$a-b=2U-hjL$. Substituting the first line into
$2a_3/j^2=V_0-M^2U/j^2$ gives

$$
 \frac{2a_3}{j^2}=-NM\mu+
 \left(h\gamma-\frac{h}{Cj}\right)L-
 \left(2h+\frac{M^2}{j^2}\right)\frac{2N}{C}J . \tag{4}
$$

We will also use the [second gap identity](a1.md#a1-k09)

$$
 \begin{aligned}
 V&=H-Mjy=EMj\,\frac{r_1^2+r_3^2}{\mathcal R+r_2},\\
 K&=(NM^3+j)J-jZx,\qquad MK=(1+hM^2)V-a_3 .
 \end{aligned} \tag{5}
$$

The bounds $1\le r_1<11$, $Z\le r_2<10Z$, $1/10<r_3<10$
give $V\asymp_*M^3/Z$. Since $Z\le M^{23/12+o(1)}$,
the positive term on the right of (5) dominates $a_3<M^3$.
Thus

$$
 K\asymp_* M^4/Z,\qquad
 J\asymp_* M/Z+Z/M,\qquad
 \mu=O_*(1+Z/M).
 \tag{6}
$$

Here the second estimate uses $J=(K+jZx)/(NM^3+j)$,
and the last follows from (4).

<a id="above"></a>

## 3. From slope one upwards

### $\theta=1$

Now $J,\mu$ and $Z/M$ are small. The last assertion uses the
fact that $Z/M$ is a power of 10. Define

$$
 P=\frac{\gamma(J+NL/2)-N\mu/(2h)}{Z}
  =x-\frac MZ\left(\frac{hN^2}C L-\frac{N^2}{2h}\mu\right).
 \tag{7}
$$

The first expression bounds the size and the second bounds the
denominator, so $P$ is small. The first expression gives $L$
affine in $M$ with small coefficients. Thus $U,x,y$ are
polynomials in $M$ with small coefficients by (3), (7) and
$y=Zx-J$. Equation (2) must hold identically. At $M=0$ it gives
$x(0)^2+y(0)^2+2hU(0)^2=0$. Thus $x(0)=0$, impossible since
$x$ is prime to 10 and the polynomial has small denominator.

### $1<\theta\le23/12$

Put $R=Z/M$. Both $R$ and $M/R$ grow at least as fixed
positive powers of $M$. We have $J\asymp_*R$ and $\mu=O_*(R)$.
By (5),

$$
 Zx=hM^2 J+O_*(MR+M^2/R).
$$

Indeed $NM^3/j=hM^2-M^2/j$. Comparing with (3) gives

$$
 L=(C/N^2)MJ+l,\qquad l=O_*(R+M/R).
$$

By (4) it follows that

$$
 \mu=(hB/N^3)J+s,\qquad s=O_*(1).
$$

The key is that $Zx$ is a multiple of $M$. The second line
of (3), after removing multiples of $M$, shows that

$$
 \gamma(J+Nl/2)-N\mu/(2h)
$$

is a multiple of $M$ after clearing small denominators.
Its size is $O_*(R+M/R)$, so it vanishes. Consequently

$$
 \begin{aligned}
 l&=\frac{hJ}{N^3}+\frac{Cs}{hB},\\
 Zx&=hM^2J+\frac{h^2 MJ}{NC}+\frac{N^2 C M s}{2hB}.
 \end{aligned}
$$

Substituting in (5) gives

$$
 \frac{K}{M^2J}=-1-\frac hC+o(1)<0 .
$$

This contradicts (6).

<a id="below"></a>

## 4. Slopes strictly between one half and one

Suppose $1/2<\theta<1$. Write $S=M/Z$ and $R=Z/S$.
Both are integral powers of 10 growing at least as fixed
positive powers of $M$. Here $J\asymp_*S$, $\mu$ is small,
and $P$ in (7) is small, using $S\mid M$ and $J=O_*(Z)$.
In particular

$$
 L=\frac{2P Z}{\gamma N}-\frac{2J}N+\frac{\mu}{h\gamma}.
 \tag{8}
$$

We first approximate $J$ to bounded error with a short sum of
decimal powers. Substituting (8) into (7) and using (4) yields

$$
 \begin{aligned}
 r_1&=a+b J/Z+O_*(1/Z),\qquad
       a=20hP/B,\quad b=-20h/C,\\
 r_3&=c+O_*(1/S),\qquad c=-5N\mu/h .
 \end{aligned} \tag{9}
$$

In the second line use $r_3=a_3/(EMj)$ and $j=(NM+1)/h$.
In particular $a$ stays bounded away from zero, since
$J/Z=O_*(1/R)$ and $r_1\ge1$. Hence $P\ne0$.

Put $u=EMj/M^3$ and $\eta=a_3/M^3$.
The word gives the exact identity

$$
 E(\mathcal R-r_2)
 =J-\frac{E(J-\eta)+u Zx}{10E^2+E+u}.
$$

The fraction is $O_*(1)$ and
$(\mathcal R+r_2)/Z=2r_1+O_*(1/Z^2)$ by the sphere and
$r_2=Zr_1-J/E$. Thus $Y=J/S$, $t=1/R$ satisfy

$$
 Y=f(a+btY)+O_*(1/S),\qquad
 f(X)=\frac N{20}\left(X+\frac{c^2}{X}\right).
 \tag{10}
$$

Choose $i_0$ with $R^{i_0}\le S<R^{i_0+1}$. It is bounded
since $\theta>1/2$ is fixed. Form
$`F(t)=\sum_{i=0}^{i_0}c_i t^i`$ by matching coefficients
through order $i_0$ in $F(t)=f(a+btF(t))$. Each coefficient is
small, since $a\ne0$ and the factor $t$ on the right makes the
recursion triangular. The residual at $t=1/R$ is
$O_*(R^{-i_0-1})$ by clearing the nonzero denominator.
Subtract (10). The two values of $f$ differ by
$O_*(1/R)|Y-F(t)|$ by the difference of reciprocals. Hence

$$
 J=\sum_{i=0}^{i_0} c_i S/R^i+J_0,\qquad J_0=O_*(1).
 \tag{11}
$$

All displayed powers $S/R^i$ are integers, so $J_0$ has
small denominator as well.

### Two reductions of the positive form

By (2), (3), (7) and (8), modulo $S$ we have

$$
 x\equiv P,\quad y\equiv-J,\quad
 U\equiv N^2\mu/(hB),\qquad x^2+y^2+2hU^2\equiv0.
 \tag{12}
$$

For the third congruence use $S\mid Z$.
Put $q_0=S/R^{i_0}$. Modulo $q_0$, (11) represents $J$ by
the small rational $J_0$. After clearing small denominators,
$q_0$ divides a positive integer of size $M^{o(1)}$ by (12)
and $P\ne0$. Hence $q_0$ is small. This already contradicts
$i_0=0$. Otherwise $R\mid S$, and modulo $R$ we can now
represent $J$ by the small rational $`J_0+c_{i_0}q_0`$.
The same positive sum forces $R$ small, a contradiction.

<a id="endpoint"></a>

## 5. The half-slope endpoint

Finally suppose $k=\delta/2+o(\delta)$. Now $S=M/Z$ is an
integer of size $M^{1/2+o(1)}$, and $R=Z/S$ is a **small
rational power of 10**, possibly below one. We still have
$J\asymp_*S$, and $\mu,P$ are small by (6) and (7).
The second estimate of (9) still holds by (4), so $\mu\ne0$.

Treat $R,P,\mu,N,h$ as fixed small coefficients. Set
$Z=RS$, $M=RS^2$ in (2), (3), (7) and (8). For clarity the
resulting polynomials in $S,J$ are

$$
 \begin{aligned}
 L&=\frac{2PRS}{\gamma N}-\frac{2J}N+\frac{\mu}{h\gamma},\\
 x&=P+S\left(\frac{hN^2}C L-\frac{N^2}{2h}\mu\right),
       \qquad y=RSx-J,\\
 U&=\frac{N^2(NRS^2+1)L+2NJ}{C},\\
 \mathcal F(S,J)&=x^2+y^2+2hU^2-NRS^2(hL-\mu)U .
 \end{aligned}
$$

Write $\mathcal F=A_2(S)J^2+A_1(S)J+A_0(S)$. We need only
the following coefficients, obtained by collecting the $J^2$
terms and the terms linear in $J$ of even $S$-degree,

$$
 \begin{aligned}
 A_2(S)&=1+\left(\frac{4NhR}{C}+\frac{4N^2h^2}{C^2}\right)S^2,\\
 \frac{A_1(S)+A_1(-S)}2
   &=\frac{N^2\mu}{hBC}
      \left((h^2-8N^2h-4N^4)R-2NhC\right)S^2 .
 \end{aligned} \tag{13}
$$

In particular $A_2$ cannot divide $A_1$. Indeed $A_2$ is even
of degree two with constant 1, whereas the even part of $A_1$
is a nonzero multiple of $S^2$, since $0<h<2N^2$, $R>0$ and
$\mu\ne0$. At $S=0$ we have

$$
 \mathcal F(0,J)=P^2+J^2+2h\left(\frac{N^2\mu}{hB}\right)^2>0
 \quad\text{for every real }J. \tag{14}
$$

Divide $A_1,A_0$ by $A_2$, writing $B_1,B_0$ for the remainders
of degree at most one. Their coefficients and those of the
quotients are small. At the lift the rational number

$$
 v=\frac{B_1(S)J+B_0(S)}{A_2(S)}
$$

is small. Its denominator is small by $\mathcal F(S,J)=0$ and
integrality of $S,J$. Its absolute value is $O_*(1)$ since
$J\asymp_*S$ and $A_2(S)\asymp_*S^2$.
By (13), $B_1$ is a nonzero polynomial and $B_1(S)\ne0$ at
the large argument. Consequently

$$
 B_1(T)^2\mathcal F\left(T,
     \frac{v A_2(T)-B_0(T)}{B_1(T)}\right)
$$

is a polynomial with small coefficients vanishing at $T=S$.
It must vanish identically. The rational root in the displayed
expression cannot have a pole at $T=0$, since $A_2(0)=1$
would give the quadratic term a strictly larger pole than all
others. Evaluating at zero contradicts (14). This eliminates
the final possible slope and proves (1).
