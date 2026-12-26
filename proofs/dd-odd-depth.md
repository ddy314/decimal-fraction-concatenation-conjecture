# DD. Two complementary divisibilities for odd one-digit tails

Use the [odd-tail notation](dd-odd-windows.md). Thus $B=b_1$,
$b=b_2$, $c=b_3$ are odd, $c\le9$, $t=m_2\ge2$, $\ell=n_2$,
$n=n_3\ge2$. Put

$$
 Q=10^t B+b,\quad \beta=10Q+c,\quad w=v_2(5Q+c),\quad
 k=\ell+n-t-1\ge1,\quad Z=10^n,\quad L=10^k.
$$

Here **high** means $w=2n-2$ or $w\ge2n$.
All arguments below hold without an upper cutoff on $t$.
Using the same two divisibilities, the [dyadic slope bound](dd-odd-slope.md#statement)
treats arbitrary prefix ratios when the common divisor has
subexponential size.

<a id="two"></a>

## 1. Simultaneous size restrictions

Write $D=(B,b)$, $B=DX$, $b=DY$. The following numbers are odd
positive integers,

$$
 R=\frac{\beta}{XY},\qquad U=\frac{10b+c}{X},\qquad
 RY=10^{t+1}D+U. \tag{1}
$$

Indeed a prime power in $X$ or $Y$ comes from unequal prefix
depths at that prime. If the largest depth among all three
denominators is unique, it is supplied by $\beta$ by
[C04](common.md#c04). Otherwise the tie includes $c$.
Its depth is again supplied by $\beta$ since $c\mid10Q$
by [C08](common.md#c08). Thus $XY\mid\beta$, and subtracting
$10^{t+1}B$ proves the second divisibility.

We have $R<111D^2$ and $U<11D b/B$. Put $m=\min(w,t)$.
Then

$$
 \boxed{2^m\mid RX-5D,\qquad 2^m\mid 5DU+cR.} \tag{2}
$$

The first follows from
$Y(RX-5D)=5Q+c+5\cdot10^t B$ and $Y$ odd. The second follows by
multiplying $5Q+c$ by $R$ and using (1). Both right sides are
positive. In particular

$$
 2^{\min(w,t)}<55D^2 b/B+111cD^2 .
$$

If $D$ and $b/B$ are bounded, the high range has bounded $n$.
Indeed either $2^{2n-2}$ is bounded or $t$ is bounded. In the
latter case [C04](common.md#c04) bounds $B$ and
[C11](common.md#c11) bounds $n$.

<a id="five"></a>

## 2. The tail 5

Let $c=5$. First suppose $5\nmid Bb$. By
[the tail-5 argument](dd-odd-windows.md#five), $b\equiv-1\bmod25$.
Write $U=5u$, $R=5r$. In (1) we have

$$
 uX=2b+1,\quad rY=2\cdot10^t D+u,\quad rXY=2Q+1.
$$

Reducing modulo 25 and using (2) gives

$$
 \boxed{25\cdot2^{\min(w,t)}\mid Du+r,\qquad
        25\cdot2^{\min(w,t)}\mid rX-D.} \tag{3}
$$

Both right sides are positive. When $D=1$ and $B\ge5$,
$r<20+3/B$ gives $r\le19$ since $r$ is odd. Consequently

$$
 31B\le2b+1,\qquad
 w\ge2\quad\Longrightarrow\quad81B\le2b+1 .
$$

In particular at $D=1$, $B\ge b$ is impossible at **every** $w$.

### The other pattern with coprime prefix denominators

Suppose now $D=1$ and $5\mid Bb$. By
[the three patterns](dd-odd-windows.md#five),
$5\nmid b$ and $i=v_5(B)=1+v_5(2Q+1)\ge2$.
Here $v_5(2b+1)=i-1$ since $v_5(2Q-2b)=t+i$.
Both $U,R$ are 5-units, and
$5^{\min(i-1,t+1)}\mid R+2U$ by $R(2b+1)=2\cdot10^{t+1}+2U+R$.

Assume $B\ge b$, $t\ge4$ and the high range. We prove that
**only the following family can remain**,

$$
 \boxed{\begin{gathered}
 U=3,\quad R=49,\quad b=(10^{t+1}+3)/49,\quad B=(10b+5)/3,\\
 t\equiv33\bmod42,\qquad n=2,\quad w=2 .
 \end{gathered}} \tag{4}
$$

Indeed $U<11$ and $10<R=(10^{t+1}+U)/b<101$, so
$U\in\lbrace 1,3,7,9\rbrace$. We have

$$
 R+2U\equiv0\bmod5,\quad R+U\equiv0\bmod4,\quad
 R\mid10^{t+1}+U,\quad U\mid10^{t+2}+5R .
$$

The last follows by multiplying $UB=10b+5$ by $R$.

* If $U=1$, then $R=23,43,63,83$. The value 63 fails modulo 3.
  For $p=43,83$, $10$ is a quadratic residue modulo $p$ but $-1$
  is not, since $p\equiv3\bmod8$ and $p\equiv3\bmod5$.
  For $R=23$, $R(Q+1)=(RB+10)10^t+R+U$ gives $w=3$,
  outside the high range.
* If $U=3$, then $R=29,49,69,89$. The last divisibility requires
  $R\equiv1\bmod3$, leaving 49.
* If $U=7$, then $R=21,41,61,81$. Multiples of 3 are impossible
  since $10^{t+1}+7\equiv2\bmod3$. The powers of 10 modulo 41
  cycle through $1,10,18,16,37$, missing $-7$.
  At $R=61$, $10^{t+2}\equiv-5R\equiv3\bmod7$ requires
  $6\mid t+1$. But $10^{t+1}\equiv-7\bmod61$ would then
  represent the nonsquare $-7$ by a square, since
  $(-7/61)=(61/7)=-1$.
* If $U=9$, the last divisibility requires $R\equiv7\bmod9$,
  which none of $27,47,67,87$ satisfies.

For the remaining pair $10^{t+1}\equiv-3\bmod49$.
The order is 42, as the powers at $6,14,21$ are $8,30,-1$,
and $10^{34}\equiv-3\bmod49$. Also $v_2(R+U)=2<t$, giving
$w=2$ and hence $n=2$. This proves (4).

<a id="signs"></a>

## 3. First estimates for the two prefix factors

In the high range, let $P_1,P_2$ be the largest prime powers
dividing $X,Y$ respectively, with value 1 for the integer 1.
Then, for $i=1,2$,

$$
 \boxed{t\ll 1+k+\log_{10}(DU)+
      \log_{10}\!\left(\frac{X_i}{P_i}\right),\quad
      (X_1,X_2)=(X,Y).} \tag{5}
$$

All implied constants in this section are absolute and effective.
For example, at bounded $D$, bounded $b/B$ and bounded $k$,
neither $X$ nor $Y$ can be a prime power along an unbounded
sequence. Section 4 removes the $k$ term for $Y$. The
[first-factor argument](dd-first-factor.md#result) removes
it for $X$ as well.

Write $x=a_1$, $y=a_2$ and
$\alpha=10^{t+1}Lx+Zy+a_3$. Define

$$
 W_{1,\pm}=D\alpha\pm RYx,\qquad
 W_{2,\pm}=D\alpha\pm RXy .
$$

All are positive since $\mathcal R>r_i$. The sphere yields

$$
 \begin{aligned}
 W_{1,+}W_{1,-}&=R^2 X^2\big(y^2+(DY a_3/c)^2\big),\\
 W_{2,+}W_{2,-}&=R^2 Y^2\big(x^2+(DX a_3/c)^2\big).
 \end{aligned} \tag{6}
$$

For each $p^a\parallel X_i$, assign it to the sign with larger
$p$-adic valuation, breaking ties arbitrarily. Let $`d_{i,\sigma}`$
be the product of the prime powers assigned to the **opposite** sign.
Then

$$
 p_{i,\sigma}=W_{i,\sigma}/X_i^2
 \quad\text{has denominator dividing}\quad c^2 R d_{i,\sigma}^2.
 \tag{7}
$$

In fact the smaller valuation is at most $v_p(R)$ by the difference
of the two terms, since $p$ is odd, $(X,Y)=1$ and the corresponding
fraction is reduced. Apply (6) after clearing $c^2$.

### A height bound for either sign

For either $i$ and $\sigma=\pm1$ we claim even without the high
assumption that

$$
 10^t\ll (2DU Z L d_{i,\sigma})^{O(1)}. \tag{8}
$$

In the proof call a rational number small if its numerator in
absolute value and its positive denominator are bounded by an
absolute power of the base on the right, times an absolute constant.
A fixed number of rational operations preserves this property.
In particular $R$ is small. We have $X/Y=(10D+c/Y)/U$ and
$10^{t+1}/Y<R/D$. The digit bound gives $y<10^{t+1}L/Z$. Also

$$
 \frac{r_1}{\mathcal R}<\frac{\beta}{B10^{t+1}L}
 <2/L\le1/5,\qquad
 \mathcal R<\tfrac54(r_2+r_3)<\tfrac54(100L/Z+Z).
$$

Thus $x/X,y/Y$ and both ratios $X/Y,Y/X$ are bounded
in size by powers of that base. This and (7) make
$`p=p_{i,\sigma}`$ small.

For $i=2$ use $D10^{t+1}=RY-U$ and $UX=10DY+c$ in
$`U W_{2,\sigma}=UpY^2`$. The quantity

$$
 l=\frac{-LU^2x+(DUZ+\sigma Rc)y+DUa_3}{Y}
   =UpY-LURx-\sigma10RDy
$$

is small. Its first expression bounds the size and the second
bounds the denominator. Thus $x,y$ are affine functions of $Y$
with small rational coefficients, since the determinant of the
two linear equations is, up to sign,

$$
 LUR\big(DU(Z+\sigma10)+\sigma Rc\big)\ne0 .
$$

Indeed the parenthesis is odd.

For $i=1$ express $10DY=UX-c$ instead. From
$`10D W_{1,\sigma}=10DpX^2`$ obtain

$$
 l=\frac{-\big(L(Rc+10DU)+\sigma Rc\big)x+10D^2Zy+10D^2a_3}{X}
    =10DpX-(L+\sigma)RUx .
$$

This is small for the same reasons. Since $L+\sigma\ne0$,
the second expression gives $x$ affine in $X$, and the first
then gives $y$ affine in $X$, again with small coefficients.

In both cases $X,Y,x,y$ are affine functions of $X_i$ with
small coefficients. Both $X$ and $Y$ have nonzero slopes.
Substitute into the word and sphere, using (1) to replace
$10^{t+1}$. After clearing denominators this gives a polynomial
of degree at most four in $X_i$ with small integer coefficients.
It cannot be identically zero. Otherwise, taking the leading
ratios as $X_i\to\infty$ would give rational numbers
$\lambda=\lim x/(DX)$ and $\mu=\lim y/(DY)$ satisfying

$$
 (L^2-1)\lambda^2=\mu^2+(a_3/c)^2 .
$$

Here $\lim\alpha/\beta=L\lambda$ by the leading terms.
The right side is positive. But $L^2-1\equiv3\bmod4$ is not a
sum of two rational squares. After clearing denominators, an
even denominator would force both numerators even, and an odd
one is impossible modulo 4. This contradiction proves the claim.
The integer-root bound now makes $X_i$ small, hence also $Y$
and $10^t$ by (1). This proves (8).

### Consequences at high depth

If $w\ge t$, then (2) directly bounds $10^t<(5DU+cR)^4$.
Otherwise $2^{2n-2}\le5DU+cR$, so $Z$ is bounded by a power of
$2DU$. Taking the sign assigned the largest prime power in (8)
proves (5).

For the second denominator and the **minus sign**, the bound
is independent of $k$,

$$
 t\ll 1+\log_{10}\big(DU d_{2,-}\big). \tag{9}
$$

Indeed $r_1\ll Z$ by the carrier estimate above, and
$r_2>L/Z$. Thus

$$
 0<p_{2,-}=\frac{DRX}{Y}\frac{r_1^2+r_3^2}{\mathcal R+r_2}
       \ll \frac{DRX}{Y}\frac{Z^3}{L}.
$$

By (7) its lower bound is $`1/(c^2 R d_{2,-}^2)`$. For $w<t$ this
bounds $L$ by a power of $`2DU d_{2,-}`$ and (8) gives (9).
The case $w\ge t$ was already settled by (2).

<a id="second"></a>

## 4. Removing the surplus from the second denominator

We prove the counterpart of (9) for the plus sign. In particular
the following strengthened version of (5) holds at **all** $k$ in
the high range,

$$
 \boxed{t\ll 1+\log_{10}(DU)+\log_{10}(Y/P_2).} \tag{10}
$$

In fact for either assignment in (6), we prove

$$
 Y\ll (2DU Z d_{2,+})^{O(1)} . \tag{11}
$$

Together with (9), (1) and the depth restriction (2), this gives
(10) by taking the sign assigned the largest prime power of $Y$.
Thus, for instance, if $D$ and $b/B$ stay bounded, both parts of
the second denominator assigned opposite signs must grow at least
as fixed positive powers of $b$. The proof of (11) is independent
of the high-depth restriction.

### A quadratic identity with two integer constraints

In this section put $`K=2DU Z d_{2,+}`$. Call a rational number
small when its absolute numerator and positive denominator are
$\ll K^{O(1)}$. Write $a\asymp_K b$ for positive quantities whose
ratio in each direction is $\ll K^{O(1)}$.
The exponents implicit here and below are absolute and effective.
We can finish at any point where $Y$ is small, or where $L$ is
small by (8). In particular a nonzero polynomial of bounded degree
with small rational coefficients cannot vanish at $Y$ unless we
are done, by clearing denominators and using the root bound.

Use $`p=p_{2,+}`$ and $l$ from Section 3 with the plus sign, and put
$`W=W_{2,-}`$. The denominators of $p,l$ are small by (7) and the
second expression for $l$. We have

$$
 p\asymp_K L,\qquad W\asymp_K Y^2/L .
$$

Indeed $L/Z<r_2<100L/Z$, $\mathcal R\ll LZ$, and
$(\mathcal R-r_2)(\mathcal R+r_2)=r_1^2+r_3^2$ with
$r_1\ll Z$ and $1/c\le r_3<Z$. Then use
$p=DRX(\mathcal R+r_2)/Y$ and (6). Since $W$ is a positive
integer, $L\ll K^{O(1)}Y^2$.

Define the following small constants,

$$
 \begin{gathered}
 C=10D/U,\quad f=c/(10D),\quad u=U/R,\\
 H=DU(Z+10)+Rc,\qquad \kappa=H/(2RC),\quad
 \gamma=\kappa-U^2/R,\qquad C_0=DUa_3,\\
 A=\gamma u-\kappa f,\qquad B_0=\gamma f u .
 \end{gathered}
$$

Then $X=C(Y+f)$ is the variable first factor, and
$Y-u=D10^{t+1}/R$. In particular $\kappa,\gamma$ have dyadic
valuation $-2$, $f$ has valuation $-1$ and $u$ is odd at 2.
Thus $v_2(A)=-3$, $v_2(B_0)=-3$.

Set $m=l-\gamma p$. Solving the two linear equations in Section 3
gives the exact formulas

$$
 y=\frac{U^2pY+(RY-U)l-RC_0}{RH},\qquad
 Lx=pY/R-Cy-l/(RU). \tag{12}
$$

Since $W=pY^2-2RXy$, substitution and (6) yield

$$
 \begin{aligned}
 \kappa W&=-(Y+f)(Y-u)m+(AY+B_0)p+C_0(Y+f),\\
 pW&=R^2\big(x^2+(D a_3 X/c)^2\big).
 \end{aligned} \tag{13}
$$

There is a useful second form of the first line. Put

$$
 h_0=B_0/A,\quad h_1=f-u-h_0,\quad E_0=-(u+h_0)(f-h_0),
 \qquad d=Ap-(Y+h_1)m+C_0.
$$

Then $E_0\ne0$. Indeed $f-h_0\ne0$ by the valuations above, and
$A(u+h_0)=u(\gamma u-(\kappa-\gamma)f)\ne0$ since the two
terms in parentheses have depths $-2,-1$. Polynomial division gives

$$
 \kappa W=(Y+h_0)d-E_0m+C_0(f-h_0). \tag{14}
$$

Both $m,d$ have small denominators even if large in absolute value.

### Four possible growth rates

Equations (13) and (14) give successively

$$
 |m|\ll K^{O(1)}(L/Y+1/L),\qquad
 |d|\ll K^{O(1)}(Y/L+L/Y^2+1/Y). \tag{15}
$$

In taking these bounds, fixed small translates of $Y$ are
comparable to $Y$ once $Y$ exceeds twice their absolute values.
We claim that, unless (11) already follows,

$$
 L^2\asymp_K Y^s,\qquad s\in\lbrace 1,2,3,4\rbrace. \tag{16}
$$

* If $L\asymp_K Y$, take $s=2$. Then $m$ is small.
  If $L\asymp_K Y^2$, take $s=4$. Then $d,W$ are small.
* For $L<Y$, nonzero $m$ in (15) forces either small $L$ or
  $Y/L\ll K^{O(1)}$. Otherwise $m=0$. By $A\ne0$ and (13),
  $W\asymp_K YL$ once $L,Y$ exceed fixed powers of $K$.
  Hence $s=1$.
* For $L>Y$, nonzero $d$ in (15) forces one of the two comparisons
  in the first item. Otherwise $d=0$. Then
  $|m|\asymp_K L/Y$ by $Ap=(Y+h_1)m-C_0$. Unless $L/Y$
  is already bounded by a power of $K$, (14) gives
  $W\asymp_K |m|$ since $E_0\ne0$. Hence $s=3$.

The comparison in (16) is especially useful for decimal powers.
$L^2/(Y-u)^s$ is a small rational, since it equals
$(R/D)^s10^{2k-s(t+1)}$. In particular, putting
$M=10^{\lfloor(t+1)/2\rfloor}$,

$$
 Y=u+\eta M^2,\qquad L=\lambda M^s
$$

for positive small rationals $\eta,\lambda$. If $s$ is even we
can instead write $L=\lambda'(Y-u)^{s/2}$ for a small $\lambda'>0$.

### The odd rates

If $s=1$ take $\xi=p$, $m=0$. If $s=3$ take $\xi=m$, $d=0$,
so $p=((Y+h_1)m-C_0)/A$. Either way $\xi$ has small denominator
and $|\xi|\asymp_K Y^{1/2}$.
Using (12), multiply the second line of (13) by $L^2$ to obtain

$$
 F(Y,\xi)=F_2(Y)\xi^2+F_1(Y)\xi+F_0(Y)=0 .
$$

Here $F_i$ are polynomials with small coefficients and, with $a=s+1$,

$$
 \deg F_2,\deg F_1\le a,\qquad \deg F_0=a+1 .
$$

For $s=1$, $W$ and $Lx$ are affine in $\xi$ with coefficients
of degree at most one in $Y$. For $s=3$, $W$ is affine in $\xi$
independently of $Y$ by (14), while the coefficient of $\xi$ in
$Lx$ has degree at most two and its constant part at most one.
In each case the unique top term of $F_0$ comes from
$-R^2 L^2(D a_3 X/c)^2$.

It follows that $\deg F_2=a$, since otherwise the leading term
of $F_0$ dominates for $Y$ larger than a power of $K$.
Divide $F_1,F_0$ by $F_2$ over the rationals and call the
remainders $P_1,P_0$. All coefficients remain small. Then

$$
 \frac{P_1(Y)\xi+P_0(Y)}{F_2(Y)}
$$

has small denominator by the equation and the two quotients.
Its absolute value is $\ll K^{O(1)}Y^{-1/2}$. Therefore it
vanishes unless (11) already holds. In fact both remainders
must be zero polynomials. The nonzero leading terms would have
different orders $Y^{\deg P_1+1/2}$ and $Y^{\deg P_0}$, so the
larger dominates beyond a power of $K$.

The resulting monic quadratic in $\xi$ has constant linear
coefficient and a nonconstant affine constant term. At $Y=u$
it has a double root. To check this, the original polynomial
specializes there to $-R^2(Lx)^2$ with $Lx$ evaluated by (12).
This square is not identically zero. At $\xi=0$ its inner
expression $Lx$ is $CC_0/H$ for $s=1$, and
$C_0u(Z/10-2)/(2RA)$ for $s=3$, by (12). Thus $F_2(u)\ne0$
and the double-root claim follows.

Completing the square now gives $\xi=\alpha_0+\alpha_1 M$ with
small rational coefficients and $\alpha_1\ne0$. Indeed the square
is a nonzero small multiple of $M^2$, so its rational square root
divided by $M$ has small height. Consequently $p$ is an odd-degree
polynomial in $M$ and $W$ is polynomial in $M$. Also $x$ is
polynomial in $M$ unless we are done. Divide the expression
for $Lx$ by $\lambda M^s$. The fractional remainder has small
denominator by integrality of $x$ and size $\ll K^{O(1)}/M$,
so the remainder polynomial vanishes by the root bound.
Thus (13) must hold identically in $M$. This is impossible
at a real zero of $p$, since $X=C(u+\eta M^2+f)$ is positive
on the whole real line.

### The rate $s=2$

Since $m$ is small, the first line of (13) and
$W\asymp_K Y$ give $p=(m/A)Y+p_0$ with $p_0$ small.
Indeed the error has small denominator and is bounded by a
power of $K$. Now $p$ is linear in $Y$ with nonzero slope and
(12) makes $Lx$ a polynomial of degree at most two.
Dividing by $L=\lambda'(Y-u)$ as above gives $x$ affine
in $Y$. Again (13) is a polynomial identity. At the real zero
of $p$, both $x$ and $X$ vanish. Thus $x$ is a small rational
multiple of $X$, impossible for large $X$ since $(x,DX)=1$.

### The rate $s=4$

Here $W$ and $d$ are small, so (14) makes $m$ affine in $Y$.
Thus $p$ has degree two, $y$ has degree at most three and
$Lx$ has degree at most three by (12). Division by
$L=\lambda'(Y-u)^2$ gives $x$ affine. All coefficients are small.
Both the word and sphere must hold identically in $Y$, in the form

$$
 \begin{aligned}
 W&=R\lambda'(Y-u)^3 x+(DZ-RX)y+D a_3,\\
 W&=pY^2-2RXy,\qquad
 pW=R^2\big(x^2+(D a_3 X/c)^2\big).
 \end{aligned} \tag{17}
$$

Here $W$ is a positive constant. We show that (17) admits no such
polynomials, by a single reduction modulo 3.

Set $z=1+Y/f$, $q=u/f$, $z_0=1+q$, $a=Z/10=10^{n-1}$ and
$T=aq$. Thus $X=Cfz$ and $DZ/(RCf)=T$. At $z=0$ the second
line of (17) gives $x=\pm W/(Rf)$. Consequently we can write

$$
 x=\frac{\sigma W}{Rf}(1+b_0z),\qquad
 p=\frac{W}{f^2}(1+2b_0z+Bz^2),
 \qquad \sigma=\pm1,\quad B>0 .
$$

Here $B$ is a local coefficient. The expression for $p$ follows
from the last identity in (17). Recover $y=WF(z)/(2RCf)$ where

$$
 F(z)=Bz^3+(2b_0-2B)z^2+(1-4b_0+B)z+2b_0-2 .
$$

The first line of (17) now forces $b_0\ne0$ by its term of degree
four. Comparing leading coefficients, it reads

$$
 (z-T)F(z)+2(1-Da_3/W)=B(z-z_0)^3(z+1/b_0).
$$

For clarity put

$$
 \begin{aligned}
 U_0&=2+T-3z_0,\\
 V_0&=(2+T)U_0-1-2T+3z_0^2,\\
 W_0&=(1+2T)U_0-(2+T)V_0-T+z_0^3 .
 \end{aligned}
$$

The coefficients of degrees three, two and one successively give

$$
 2b_0/B=1/b_0+U_0,\qquad 1/B=U_0/b_0+V_0,\qquad V_0/b_0=W_0 .
$$

Eliminating $b_0$ yields
$W_0^2-U_0V_0W_0-2V_0^3=0$. But

$$
 U_0=(a-3)q-1,\quad
 V_0=q\big((a^2-3a+3)q-a\big),\quad
 W_0=-q^2\big((a-1)^3q+3-a^2\big).
$$

After division by $q^3\ne0$ the left side is a cubic with integer
coefficients reducing to $q^3-q^2+1$ modulo 3 since $a\equiv1$.
Its leading coefficient is a 3-unit, so every rational root
has denominator prime to 3. There is no root modulo 3.

This rules out the last rate, proving (11) and (10). The
restriction still permits $Y$ to have two large coprime factors
or the quantities $D$ and $b/B$ to grow. See the
[corresponding result for $X$](dd-first-factor.md#result).
