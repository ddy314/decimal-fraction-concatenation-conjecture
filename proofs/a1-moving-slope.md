# A1. The strict half-slope with moving depth

<a id="result"></a>

## 1. A bound for every depth below $\delta$

In the [pure balanced family](a1-balanced-windows.md#pure) let
$e\ge1$, $\delta>g\ge0$ and $D=\gcd(j,H-a_3)$. There are absolute
constants $\epsilon>0$ and $`C_\ast`$ such that
$$
 \boxed{k\le(1/2-\epsilon)\delta+
 C_\ast\big(1+g+e+1-\delta+\log_{10}D\big).} \tag{1}
$$
In particular the strict upper slope holds for every fixed
$g$, and even for $g=o(\delta)$ provided
$e+1-\delta+\log D=o(\delta)$. This is unconditional. It extends
[the zero-depth argument](a1-pure-slope.md#result) by a change
of the two coefficients extracted from the sphere. The new
endpoint test uses a polynomial in $G$ and $h/N^2$.

Suppose (1) fails and use $\epsilon=1/i$, $`C_\ast=i`$ along
a sequence of positive integers $i\to\infty$. The
[bound for balanced denominators](a1-balanced-windows.md#balanced)
gives $k=O(e+1)$, so $\delta\to\infty$,
$g+e+1-\delta+\log D=o(\delta)$. By
[the first estimate for moving exponents](a1-pure-depth.md#result)
we may pass to a subsequence with
$$
 k/\delta\to\theta,\qquad 1/2\le\theta<2 .
$$
Use the notation
$$
 \begin{gathered}
 E=10^e,\quad M=10^\delta,\quad N=10E/M,\quad
 G=10^g,\quad Z=10^k,\quad m=NM=10E,\quad
 jh=m+1,\quad t=h/N^2 ,\\
 x=a_1,\quad y=a_2,\quad H=EMj\mathcal R,\quad
 U=(H-a_3)/M^2,\quad V_0=(H+a_3)/j^2 .
 \end{gathered}
$$
Here $m$ denotes the power $10E$. We have $N\ge1$,
$1/10<t<2$, $(h,10)=1$. Since $(j,10)=1$,
$D=\gcd(j,U)$. Call a rational number small if its absolute
numerator and positive denominator in lowest terms are both
$m^{o(1)}$. Write $`O_\ast(B)`$ for a real size bound
$m^{o(1)}B$ and $`\asymp_\ast`$ for comparability up to factors
$m^{o(1)}$. Thus $G,N,h,D$ are small. All congruences below
allow clearing small denominators. A nonzero rational of
small denominator has size at least $m^{-o(1)}$.

<a id="coordinates"></a>

## 2. Three linear coordinates for the conic

Use $L=-\lambda,\mu$ in
[the complementary factor calculation (17)](a1-pure-depth.md#small-k).
The two numbers have small denominators independently of $Z$,
by $D^2 V_0\in\mathbb Z$ and
$$
 a=2Zx/N-hU/N^2,\qquad b=2y/(NG),\qquad
 \mu=V_0-ha,\qquad L=b-2a-j\mu .
$$
Also $`L=(b+2U-a)/(hj)=O_\ast(Z)`$ since
$H\ll EMjGZ$, $`U=O_\ast(mZ)`$, $x\ll EG$ and $y\ll EGZ$.
Similarly $`\mu=(b-2a-L)/j=O_\ast(Z)`$.

Define $u,v,p$ by
$$
 \begin{aligned}
 hL&=(2-t+2t/G)u-2t(1-1/G)v,\\
 \mu&=-2t(1-1/G)u-2t(2-1/G)v,\\
 X&=Nx,\qquad Y=Ny,\qquad p=ZX-m(u+v).
 \end{aligned} \tag{2}
$$
The determinant of the first two lines is $-2t(4G+t-2)/G$.
In particular $`u,v=O_\ast(Z)`$ and $u,v,p$ have small
denominators. For the rest of this note put
$$
 \begin{aligned}
 T&=\frac{2t p+\mu}{t-2},\\
 W&=\frac{-4Gp+(-4G+8Gt+Gt^2-8t)u/(2t)+(6G+Gt-4)v}{t-2},\\
 \mathcal D&=W^2+2T^2/t,\\
 \mathcal B&=2(u+v)W+\big((2-t)u/t-2v\big)T .
 \end{aligned} \tag{3}
$$
Thus $T,W$ are linear forms in $u,v,p$. The identities are
$$
 \begin{aligned}
 hU&=m u+T,\qquad Y=m(u+v)+W,\\
 2a_3/j^2&=2t m v-(2+t)T+
            \frac{t(2m+1)}{(m+1)^2}(m u+T),\\
 0&=X^2+\mathcal D+m\mathcal B+m^2v^2 .
 \end{aligned} \tag{4}
$$
Indeed $a=j(hL-\mu)-L-2U$, $b=2a+j\mu+L$ and
$hL-\mu=(2+t)u+2t v$. Substituting these in $ZX$ and
$Y$ gives the first line. Next
$V_0=-2hU+m(hL-\mu)$ and $M^2U/j^2=t m^2(hU)/(m+1)^2$
give the second. The last is $N^2(x^2+y^2-UV_0)=0$ after
collecting powers of $m$.

Subscripts on a linear form denote its coefficients. The
determinant of the $u,v$ columns of $W,T$ in that order is
$-(4G+t-2)/(t-2)$. In particular
$$
 p=0,\quad v\ne0\quad\Longrightarrow\quad
 \mathcal D(u,v,p)>0\quad\text{for every real }u . \tag{5}
$$

### The first coefficient is nonzero

Define
$$
 \begin{gathered}
 c=1-1/G,\qquad K=1-W_p=(4G+t-2)/(t-2),\\
 A=(W_u+c)/K,\qquad B=(W_v+c)/K,\qquad
 \Gamma=\mathcal B(1,0,0)=2KA .
 \end{gathered}
$$
In particular $K$ and $A$ are separate from the word integer
in [the large-surplus calculation](a1-pure-depth.md#result).
We need
$$
 A\ne0,\qquad 1+\Gamma R\ne0
 \quad\text{for every rational power }R=10^a,\ a\in\mathbb Z .
 \tag{6}
$$
Indeed
$$
 \Gamma=\frac{G^2(t^2+8t-4)+G(2t^2-12t)+4t-2t^2}{Gt(t-2)} .
$$
When $G=1$, $\Gamma=(t+2)/t>0$. Otherwise multiply numerator
and denominator by $N^4$. If $N>1$ the numerator has 5-adic
depth zero and dyadic depth one from $-2h^2$. The denominator
$Gh(h-2N^2)$ has equal depths. For $N=1$ we have $h=1$ and
the numerator $5G^2-10G+2$ has the same two depths as before.
This proves (6).

<a id="gap"></a>

## 3. The separate sizes of the three coordinates

Let $V=H-Mj y$, $F=1+hM^2=1+t m^2$. The word gives
$$
 \begin{aligned}
 J&=ZX-Y=p-W,\\
 I&=p-Au-Bv,\\
 J&=cY/m+(m+1)Y/(t m^3)+\frac{N(FV-a_3)}{M^3m},\\
 K I&=J-c(u+v)
   =cW/m+(m+1)Y/(t m^3)+\frac{N(FV-a_3)}{M^3m}.
 \end{aligned} \tag{7}
$$
For example, subtract $F Mj y$ from
$F H=(M^3/G)(G mZx+y)+a_3$, use $hj=m+1$ and multiply
by $N/(M^3m)$. On the sphere
$$
 V= EMj\,\frac{r_1^2+r_3^2}{\mathcal R+r_2}
       \asymp_\ast m^3/Z .
$$
Since $a_3<M^3/G$ and $Z=m^{\theta+o(1)}$ with $\theta<2$,
the last term of (7) is positive and comparable to $m/Z$
up to small factors. We obtain
$$
 \begin{gathered}
 J,\ p,\ T,\ W=O_\ast(Z+m/Z),\\
 v=O_\ast(1+Z/m),\qquad I=O_\ast(Z/m+m/Z).
 \end{gathered} \tag{8}
$$
Indeed $`Y=O_\ast(mZ)`$ first bounds $J$. Then
$J=Kp-W_u u-W_v v$ bounds $p$. Use (3) and the second
line of (4) for the bound on $v$, and return to (7).
If $Z$ grows as a positive power of $m$, then
$`u\asymp_\ast Z`$ from $ZX=m(u+v)+p$ and $`X\asymp_\ast m`$.
In particular $u$ is eventually positive. The bounds so far
also apply to $0<\theta<1/2$.

### Slopes at or above one

Suppose $1\le\theta<2$. Define
$$
 C_1=\frac{c(W_p A+W_u)+1/t}{K},\qquad
 D_1=\frac{(2+t)(T_p A+T_u)-2t}{2t}.
$$
Then
$$
 \begin{aligned}
 p&=A u+Bv+C_1 u/m+O_\ast(Z/m^2+m/Z+1/m),\\
 v&=D_1 u/m+O_\ast(1).
 \end{aligned} \tag{9}
$$
In fact (8) gives $`p=A u+O_\ast(1+Z/m+m/Z)`$.
Use this in $W,T$ in (7) and the second line of (4).
The terms $cW/m$ and $(m+1)Y/(t m^3)$ in (7) together
contribute $K C_1 u/m$ up to the indicated error, and
$Z/m^2$ tends to zero.

If $\theta=1$, then $v,I$ and $Z/m$ are small.
So is $P=p/Z=X-(m/Z)(u+v)$, by the latter expression
for the denominator and (8) for the size. Then $u$ is
affine in $m$ with small coefficients by $Au=PZ-Bv-I$.
Hence $X,Y,hU$ are polynomials in $m$ with small coefficients.
The polynomial identity in (4) must hold identically since
$m$ is too large to be a root of a nonzero polynomial of
bounded degree with small coefficients. At zero this gives
$X(0)^2+\mathcal D(u(0),v,0)=0$, so $X(0)=0$. This is
impossible since $v_2(X)=v_2(N)=o(\delta)$.

Suppose $1<\theta<2$. Both $R=Z/m$ and $m/R$ are integral
powers of 10 growing at least as fixed positive powers of
$m$. Put
$$
 w=p/m=R X-u-v,\qquad
 v_0=v-D_1 w/A,\qquad u_0=u-m w/A.
$$
They all have small denominators. By (8) and (9),
$`w=A u/m+O_\ast(Z/m^2+1/m)`$ and $v_0$ is small. Moreover
$$
 u_0=-(B v+C_1 w/A)/A . \tag{10}
$$
Indeed (9) gives this up to an error
$`O_\ast(R/m+1/R)`$ which must vanish by the denominators.
In particular $`u_0=O_\ast(R)`$ and
$$
 X_0=X-(m/R)w/A=(u_0+v+w)/R
$$
is small. It is nonzero by the dyadic valuation of $X$.
By (10), $R X_0$ is linear in $w,v_0$ with small coefficients.
The coefficient of $w$ cannot vanish since $R$ is large.
Thus $w,u_0,v$ are all affine in $R$ with small coefficients.

Reduce $X,Y,hU$ modulo $\min(R,m/R)$, clearing small
denominators. Their representatives are small by (4),
$p=m w$, $u=m w/A+u_0$ and $X\equiv X_0$. But the last
line of (4) gives
$$
 X^2+Y^2+2(hU)^2/t\equiv0\pmod m .
$$
A positive sum of small rational squares with the positive
weight $2/t$ and a nonzero first term cannot be a multiple
of that growing modulus after clearing small denominators.
This excludes $\theta>1$.

<a id="below"></a>

## 4. Between one half and one

Let $1/2\le\theta<1$. Set
$$
 S=m/Z,\qquad R=Z/S,\qquad P=p/Z=X-S(u+v).
$$
Here $S$ is integral, $P,v$ are small by (8), and $P\ne0$
by the dyadic valuation of $X$. Also $v\ne0$ by the second
line of (4), since $`a_3\asymp_\ast m^3`$ and $`T=O_\ast(Z+m/Z)`$.
The positive last term in (7) gives $`|I|\asymp_\ast S`$.
In this section suppose $\theta>1/2$, so $R$ grows at
least as a fixed positive power of $m$.

With small constants
$$
 a=\frac{10P}{NA},\quad b=-\frac{10}{NA},\quad d=\frac{10v}{N}
$$
we have
$$
 r_1=a+b I/Z+O_\ast(1/Z),\qquad r_3=d+O_\ast(1/S).
$$
Use $Au=PZ-I-Bv$, the expression for $X$, and the second
line of (4). In particular $a$ is bounded away from zero
since $r_1\ge1$. By (7),
$`r_2/Z=r_1+O_\ast(1/m+1/Z^2)`$, and the same estimate holds
for $\mathcal R/Z$ by the sphere. The coefficient of
$(r_1^2+r_3^2)/(\mathcal R+r_2)$ in the last term of (7)
is $`N F j/(10 M^2)=N m/10+O_\ast(1)`$. Thus for $Y_0=I/S$,
$$
 Y_0=f(a+bY_0/R)+O_\ast(1/S),\qquad
 f(T_0)=\frac{N}{20K}\big(T_0+d^2/T_0\big).
$$
This is the [same implicit expansion](a1-pure-slope.md#below)
with possibly different signs of the coefficients. For clarity,
take the bounded integer $i$ with $R^i\le S<R^{i+1}$.
Match coefficients to degree $i$ in
$F_0(z)=f(a+bzF_0(z))$. The recursion is triangular with
small coefficients since $a\ne0$. The resulting approximation
at $z=1/R$ has residual $`O_\ast(R^{-i-1})`$. The difference
of the two right sides is $`O_\ast(1/R)`$ times the difference
of the arguments $Y_0,F_0(1/R)$, by subtraction of reciprocals.
Consequently
$$
 I=\sum_{j'=0}^i c_{j'} S/R^{j'}+I_0
$$
with small $`c_{j'}`$ and $I_0$. The denominator of $I_0$ is
small since all displayed powers are integers.

Modulo $S/R^i$, the representative $I_0$ is small, and so
are the representatives of $u=(PZ-I-Bv)/A$, $X,Y,hU$,
since $S\mid Z$. The first coordinate $X\equiv P$ is
nonzero in this representation. The positive sum used after
(10) forces $S/R^i$ small. This already rules out $i=0$.
Otherwise reduce modulo $R\mid S$. Now $I$ is represented
by $I_0+c_i S/R^i$, again small. The same sum forces $R$
small, a contradiction.

<a id="endpoint"></a>

## 5. The endpoint

Let $\theta=1/2$ so $R=Z/S$ is a small power of 10, possibly
below one. Keep $P,v\ne0$ and use $Z=RS$, $m=RS^2$.
The last line of (4) becomes
$$
 \begin{aligned}
 \mathcal F(S,u)
 &=\big(S(u+v)+P\big)^2+\mathcal D(u,v,RS P)\\
 &\quad +RS^2\mathcal B(u,v,RS P)+R^2 S^4v^2\\
 &=A_2(S)u^2+A_1(S)u+A_0(S)=0 .
 \end{aligned} \tag{11}
$$
The coefficients are small. Set $D_0=\mathcal D(1,0,0)>0$
by the determinant after (4). Then
$$
 A_2(S)=D_0+(1+\Gamma R)S^2
$$
has degree two by (6), and $\mathcal F(0,u)\ge P^2>0$
for every real $u$.

We claim $A_2\nmid A_1$. For a quadratic form $\mathcal Q$
in the order $u,v,p$ let $Q_1,Q_2$ denote half of its
$uv,up$ coefficients. Use $D_i,B_i$ for the forms
$\mathcal D,\mathcal B$ respectively **in this section**.
Put $d=D_1-D_0$, $b=B_1-\Gamma$. The even and odd parts
of $A_1/2$ are
$$
 v(D_1+(1+R B_1)S^2),\qquad
 P S(1+R D_2+R^2 S^2 B_2).
$$
If $A_2\mid A_1$, both expressions vanish at a root of $A_2$.
Set $m_0=RS^2$ at this root. As $vP\ne0$ and $S\ne0$ there,
we obtain
$$
 d+m_0 b=0,\qquad
 D_0+m_0(\Gamma-D_2)-m_0^2 B_2=0.
$$
Thus
$$
 \mathcal H(G,t)=
 \frac{4G^4t^3(t-2)^5}{4G+t-2}
   \big(D_0 b^2-d b(\Gamma-D_2)-d^2 B_2\big)=0 . \tag{12}
$$

The expression $\mathcal H$ is a polynomial in $\mathbb Z[G,t]$.
The only evaluations needed are
$$
 \begin{aligned}
 \mathcal H(G,0)&=128G^6,\qquad \mathcal H(0,1)=288,\\
 \mathcal H(1,t)&=(t-2)^3(t+2)(t^3-6t^2-4t-8).
 \end{aligned} \tag{13}
$$
Here is a short way to verify the polynomial calculation from
(3). Use the following entries before taking the numerator
in (12),
$$
 \begin{aligned}
 D_0&=W_u^2+2T_u^2/t,\\
 D_1&=W_u W_v+2T_u T_v/t,\qquad
 D_2=W_u W_p+2T_u T_p/t,\\
 B_1&=W_u+W_v+(2-t)T_v/(2t)-T_u,\\
 B_2&=W_p+(2-t)T_p/(2t)=-K .
 \end{aligned}
$$
For reproducibility the following operations in the rational
function field suffice, with `cancel` reducing by the polynomial
gcd and normalizing the denominator to positive leading
coefficient in $t$.
```text
d = D1 - D0
b = B1 - Gamma
C = cancel(4*G^4*t^3*(t-2)^5*(D0*b^2 - d*b*(Gamma-D2) - d^2*B2))
denominator(C) = 1
C(G,2-4*G) = 0
C(G,0) = 256*G^6*(2*G-1)
C(0,1) = -288
C(1,t) = (t-2)^3*(t+2)^2*(t^3-6*t^2-4*t-8)
```
The numerator of $C$ has integer coefficients by clearing
the displayed denominators. Division by the monic polynomial
$t+4G-2$ gives (13).

If (12) held then the rational root theorem at $t=h/N^2$
would give $h\mid128G^6$ since $(h,N)=1$. Hence $h=1$.
As $1/10<t<2$, this forces $N=1$ and $t=1$.
For $G>1$ we have $\mathcal H(G,1)\equiv288\bmod5$,
and for $G=1$ the last formula in (13) is nonzero at $t=1$.
This proves $A_2\nmid A_1$.

### Recovering the variable

Divide $A_1,A_0$ by $A_2$ with remainders $B'_1,B'_0$ of
degree at most one. The number
$$
 q=\frac{B'_1(S)u+B'_0(S)}{A_2(S)}
$$
has small denominator by (11) and polynomial division.
Its size is $`O_\ast(1)`$ since $`u=O_\ast(S)`$ and
$`|A_2(S)|\asymp_\ast S^2`$. Thus $q$ is small. The nonzero
polynomial $B'_1$ cannot vanish at $S$. Substituting
$$
 u=\frac{q A_2(S)-B'_0(S)}{B'_1(S)}
$$
into (11) and clearing the denominator gives a polynomial in
$S$ of bounded degree with small coefficients. It must vanish
identically. The rational root so produced has no pole at zero
since $A_2(0)=D_0>0$. Evaluation at zero now contradicts
$\mathcal F(0,u)>0$. This excludes the endpoint and proves (1).
