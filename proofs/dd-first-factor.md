# DD. Removing the surplus from the first prefix factor

<a id="result"></a>

## 1. Bounds on both signs

Use [the two factorizations (6)](dd-odd-depth.md#signs). With
$\sigma\in\lbrace 1,-1\rbrace$ and $`d_{1,\sigma}`$ the part of $X$
assigned to the opposite sign, we prove

$$
 \boxed{t\ll1+\log_{10}(DU Z d_{1,\sigma}) .} \tag{1}
$$

This holds for all odd one-digit tails of DD with $t=m_2\ge2$
and $n=n_3\ge2$. In the high ranges $w=2n-2$ or $w\ge2n$,
[the two divisibilities](dd-odd-depth.md#two) either bound
$10^t$ by a power of $2DU$ or bound $Z=10^n$ by such a power.
Taking the sign assigned the largest prime power $P_1$ of $X$
therefore gives

$$
 \boxed{t\ll1+\log_{10}(DU X/P_1).} \tag{2}
$$

Together with [the second factor bound](dd-odd-depth.md#second),
this requires both $X$ and $Y$ to split into two substantial
coprime factors along any sequence with $\log(DU)=o(t)$ in
the high ranges. There is no restriction on $k$. We do not
extract numerical constants from the following sequence proof.

### Sequences and coefficients

Suppose (1) fails. Fix the sign and take a sequence with
$t\to\infty$ and $`\log(DU Z d_{1,\sigma})=o(t)`$.
Use the field $F$ of rational sequences with logarithmic height
$o(t)$ modulo a nonprincipal ultrafilter, as in
[the slope argument](dd-odd-slope.md#statement). We use only
elementary height facts here. In particular any positive
power of 10 with exponent comparable to $t$ is transcendental
over $F$. Call an element of $F$ small, and say a rational
sequence has small denominator if that denominator is $10^{o(t)}$.
A size bound $10^{o(t)}$ alone will always be stated explicitly.

Let $T=10^{t+1}$, $L=10^k$, $x=a_1$, $y=a_2$. Recall

$$
 \begin{gathered}
 B=DX,\quad b=DY,\quad c=b_3,\quad
 RY=DT+U,\quad UX=10DY+c,\\
 \alpha=T Lx+Zy+a_3,\quad
 W=D\alpha-RXy,\quad p=(D\alpha+\sigma RYx)/X^2 .
 \end{gathered}
$$

Thus $W$ is a positive integer, $p$ has small denominator by
[(7)](dd-odd-depth.md#signs), and $R<111D^2$ is small.
The estimate [(8)](dd-odd-depth.md#signs) bounds $k/t$ away
from zero. Define the small constants

$$
 \begin{gathered}
 \gamma=U/(10D),\quad d=c/(10D),\quad u=U/R,\quad
 \eta=(u+d)/\gamma,\quad h=DZ/R,\quad a=h-\eta,\\
 b_0=\gamma h-u,\quad e=2\eta-h,\quad C=D a_3,\quad C_1=C/c .
 \end{gathered}
$$

In particular

$$
 K=X-\eta=DT/(R\gamma),\qquad Y=\gamma X-d .
$$

Since $D,U,R,c$ are odd and $n\ge2$, the following valuations
will be useful,

$$
 v_2(\gamma)=v_2(d)=-1,\quad
 v_2(\eta)=v_2(a)=v_2(b_0)=0,\quad v_2(e)=1 . \tag{3}
$$

Indeed $\eta=c/U+10D/R$ and $b_0=u(Z/10-1)$.

### Two linear identities

The sphere and the word give

$$
 \begin{aligned}
 W(2RXy+W)&=R^2Y^2(x^2+C_1^2X^2),\\
 p(D\alpha-\sigma RYx)&=R^2(y^2+C_1^2Y^2),\\
 R(X-h)y&=R\gamma K Lx+C-W .
 \end{aligned} \tag{4}
$$

Put $l=p X-Ry-\sigma R\gamma x$ and
$s=p(X-a)-R\gamma(L+\sigma)x$. Both have small denominators.
Then

$$
 \boxed{\begin{aligned}
 lX&=W-\sigma R d x,\\
 K s&=a\eta p-\sigma R b_0 x+C-hl .
 \end{aligned}} \tag{5}
$$

For the second identity substitute $Ry=pX-\sigma R\gamma x-l$
in the third line of (4) and eliminate $W$ by the first line
of (5). This gives
$(X-h)(pX-\sigma R\gamma x)=R\gamma K L x-\sigma R d x+C-hl$
and hence (5).

Writing $A\asymp_0 B$ for positive quantities with ratio
$10^{o(t)}$, we have

$$
 X\asymp_0 Y\asymp_0 T,\quad x\asymp_0 T,\quad
 y\asymp_0 TL,\quad p\asymp_0 L,\quad W\asymp_0 T^2/L .
$$

Indeed the digit bound gives $L/Z<r_2<100 L/Z$.
The [carrier estimate](dd-odd-depth.md#signs) gives
$\mathcal R\asymp_0 L$, $r_1\ll Z$, and
$\mathcal R<L(x+1)/(DX)$ gives the lower bound on $x$.
Use the first line of (4) for $W$, or divide by
$\mathcal R+r_2$. In particular $k\le2t+o(t)$ since $W\ge1$.
By (5),

$$
 |l|\le10^{o(t)}(1+T/L),\qquad
 |s|\le10^{o(t)}(1+L/T). \tag{6}
$$

After taking a subsequence we can assume $k/(t+1)\to q$ with
$0<q\le2$. The case $q=2$ is already impossible. Indeed $W$
would be small, so by the first line of (4)
$(D\alpha+RXy)/Y^2$ has small denominator. More explicitly,
for each prime power assigned to $W$ in the second factorization
of (6) in the linked proof, its exponent in $Y$ is at most
its exponent in $cW$. Hence $`d_{2,+}\mid cW`$ and
[the plus-sign bound (11)](dd-odd-depth.md#second) is a contradiction.

<a id="expansions"></a>

## 2. Expansions with small remainders

When $q\ne1$ one of $s,l$ is small by (6). We show that
$p,x,y$ are rational functions of $T,L$ over $F$.

### The case $0<q<1$

Here $s$ is small and nonzero since $-\sigma R b_0 x$ dominates
in (5). Using $R\gamma(L+\sigma)x=p(K+e)-s$ gives

$$
 s=a\eta\,p/K-\sigma b_0 p/(\gamma L)+O(10^{o(t)}/L).
$$

In fact $p\asymp_0 L$, $l/K=O(10^{o(t)}/L)$ and $L<T$.
Set

$$
 A_0=-\sigma s\gamma/b_0,\qquad E_0=\sigma a\eta\gamma/b_0.
$$

Expanding the resulting geometric expression gives

$$
 p=p_0+A_0 L\sum_{i\ge0,\ (i+1)q-i>0}(E_0 L/K)^i,\qquad p_0\in F .
 \tag{7}
$$

Indeed the sum is finite for this fixed limit $q$. The first
omitted term and the entire remaining error are $O(10^{o(t)})$.
Each retained $L^{i+1}/K^i$ is a small multiple of an integer
power of 10, because $K/T\in F$ and $(i+1)k-i(t+1)>0$
eventually. Thus the remainder also has small denominator.
Now the definition of $s$ recovers $x$, (5) recovers $l$, and
the definition of $l$ gives $y$.

### The case $1<q<2$

Here $l$ is small and nonzero since $W/X$ tends to zero
exponentially and $x/X=10^{o(t)}$. Write $z=W/X$ and put

$$
 f(z)=\frac{\sigma\gamma}{2d}
 \left(z-l+\frac{(R d C_1)^2}{z-l}\right).
$$

Equations (4) and (5) imply

$$
 z=\frac K L f(z)+O(10^{o(t)}/L). \tag{8}
$$

Indeed $x/X=(z-l)/(\sigma R d)$,
$y/(XL)=\gamma x/X+O(10^{o(t)}/X)$ by the word, and
$Y/X=\gamma-d/X$. Divide the first line of (4) by $X^3 L$,
then use $X-K=\eta$ and $z=O(10^{o(t)}X/L)$.

Define $c_i\in F$ recursively by the formal identity
$C(z')=z'f(C(z'))$, $`C(z')=\sum_{i\ge1}c_i(z')^i`$.
In particular

$$
 c_1=f(0)\ne0,\qquad
 \frac{c_2}{c_1}=f'(0)=
 \frac{\sigma\gamma}{2d}\left(1-\frac{(R d C_1)^2}{l^2}\right).
 \tag{9}
$$

Then

$$
 W=W_0+\sum_{i\ge1,\ 1-i(q-1)>0}c_i K^{i+1}/L^i,
 \qquad W_0\in F . \tag{10}
$$

To check the error, truncate the series at the last indicated
index $m$ and substitute $z'=K/L$. Its residual in (8) is
$O(10^{o(t)}((K/L)^{m+1}+1/L))$. The difference quotient of
$f$ between $z$ and this truncation is bounded by $10^{o(t)}$
since both arguments are exponentially smaller than $|l|$.
Multiplication by $K/L$ makes this bound less than $1/2$.
Thus the error in $z$ obeys the same estimate. Multiplication
by $X$ and replacement of that outside factor by $K$ cost a
total error $O(10^{o(t)})$ in (10). Again every retained
term has small denominator by its exponent, proving the claim.
Now (5) gives $x$, the last line of (4) gives $y$ and the
definition of $l$ gives $p$.

### The case $q=1$

Here $l,s,\lambda=L/K$ are all small. Eliminate $x$ from
(5) and the definition of $s$ to obtain

$$
 [K+e-\sigma\gamma a\eta(L+\sigma)/b_0]p
   =s+\sigma\gamma(L+\sigma)(C-hl-Ks)/b_0 .
$$

The bracket is a nonzero polynomial in $K$ over $F$ since
its constant term $e-\gamma a\eta/b_0$ is nonzero by (3).
We again recover $p,x,y$ as rational functions.

<a id="powers"></a>

## 3. Reduction to a pair of coprime exponents

If $q$ is irrational, $T,L$ are algebraically independent
over $F$. The monomials have distinct real growth exponents.
Thus our rational functions would satisfy (4) identically.
Specialize $L$ to a fixed positive power of 10 avoiding any
poles that would be identically present as functions of $T$.
There are at most finitely many excluded choices.

At infinity in $T$ let $j$ be the maximum of 1 and the orders
of growth of $x,y$. Write $\lambda,\mu$ for the leading
coefficients of $x/(DX),y/(DY)$ at order $T^{j-1}$, using
zero for a missing term. The leading coefficient of
$\mathcal R=\alpha/(RXY)$ is $L\lambda$ there. The sphere gives

$$
 (L^2-1)\lambda^2=\mu^2+[j=1](a_3/c)^2 .
$$

The right side must be positive. If $j>1$ at least one leading
coefficient is nonzero. This is impossible over $F$, because
$L^2-1\equiv3\bmod4$ cannot be a sum of two rational squares
at any index.

Hence $q=P/Q$ for coprime positive integers $P,Q$. Put
$\tau=10^{\lfloor(t+1)/Q\rfloor}$. We can write

$$
 K=\kappa\tau^Q,\qquad L=\lambda\tau^P,\qquad
 \kappa,\lambda\in F^\times .
$$

All the rational functions $x,y,p$ are now **polynomials** in
$\tau$ over $F$. Indeed the remainder after polynomial division
has exponentially small size and small denominator, since the
original values have small denominators and $\tau$ is integral.
It must vanish, and $\tau$ is transcendental over $F$.
The degrees of $x,y,p,W$ are respectively $Q,P+Q,P,2Q-P$.

Moreover $y,Y$ are coprime as polynomials. A common factor of
positive degree, after clearing the finitely many small
denominators in the factorizations, would give an exponentially
large integer dividing small integer multiples of both $y,Y$.
But $(y,DY)=1$. By the second identity of (4), $p$ has no
real zero. Indeed the polynomial Bézout identity for $y,Y$
and the sphere identity hold over the rationals on a common
set in the ultrafilter. At every such index a real zero would
annul both $y$ and $Y$. Thus **$P$ is even and $Q$ is odd**.
This already excludes $q=1$.

<a id="endpoints"></a>

## 4. The two polynomial remainders

### Below $q=1$

Work modulo $L+\sigma$ in $F[\tau]$. Here $K$ is invertible,
and $P$ consecutive powers of $K$ form a basis since
$(P,Q)=1$ and $\tau^P=-\sigma/\lambda$. We have

$$
 (K+e)p=s,\qquad
 p=p_0-\sigma A_0\sum_{i=0}^m(-\sigma E_0/K)^i,\qquad
 m=\left\lfloor\frac{P-1}{Q-P}\right\rfloor
$$

in this quotient, by (7). If $m=0$, the residue of $p$ is a
constant, so $P\ge2$ forces it to vanish and $s=0$, impossible.
If $1\le m<P-1$, the coefficient of $K^{-m}$ in $(K+e)p$
is nonzero, since the powers from $-m$ through 1 are distinct
in the basis. Thus $m=P-1$, $Q=P+1$. For $P\ge3$ the
coefficient of $K^{-1}$ is now nonzero, being a nonzero
multiple of $e-\sigma E_0$. The two terms have distinct
valuations by (3).

Only $P=2,Q=3$ remains. Write $p=p_2\tau^2+p_1\tau+p_0$.
Then $p_2=A_0\lambda$ and $p_1=p_2 E_0\lambda/\kappa$.
Reducing $(K+e)p=s$ via $\tau^2=-\sigma/\lambda$ gives

$$
 p_0=\sigma p_2/\lambda+\sigma e p_1\lambda/\kappa,\qquad
 s=e p_0-\sigma e p_2/\lambda+p_1\kappa/\lambda^2 .
$$

Substitute $s=-\sigma b_0 p_2/(\gamma\lambda)$ and the value
of $p_1$. The result is

$$
 e^2\lambda^3/\kappa^2
   =-\sigma\left(1+\frac{b_0^2}{\gamma^2 a\eta}\right).
$$

The right side is $3$ or $5$ modulo 8 by (3), since the
fraction is 4 times a dyadic unit. But

$$
 e^2\lambda^3/\kappa^2
   =(eR\gamma/D)^2\,10^{3k-2(t+1)}.
$$

The squared factor is a dyadic unit, so the exponent of 10
must be zero. This leaves an odd rational square, a contradiction.

### Above $q=1$

Work modulo $K-a=X-h$. Here $Q$ consecutive powers of $L$
form a basis. Substituting $x=(W-lX)/(\sigma R d)$ in the last
line of (4) gives in this quotient

$$
 \left(\frac{\sigma\gamma a}{d}L-1\right)W
 =\frac{\sigma\gamma a}{d}L l h-C,\qquad
 W=W_0+\sum_{i=1}^m c_i a^{i+1} L^{-i},\quad
 m=\left\lfloor\frac{Q-1}{P-Q}\right\rfloor .
$$

Here $1<P/Q<2$ and $Q$ is odd, so $Q\ge3$ and $m\ge1$.
If $m<Q-1$, compare the most negative power with nonzero
coefficient in $W$. Such a power exists since $c_1\ne0$.
Its coefficient on the left cannot cancel or occur on the right.
Hence $P=Q+1$. Comparing the coefficient of $L^{-1}$ gives

$$
 \frac{c_2}{c_1}=\frac{\sigma d}{\gamma a^2}.
$$

Together with (9) this yields

$$
 (R d C_1/l)^2=1-2(d/(\gamma a))^2 .
$$

The right side is $7$ modulo 8 by (3), again impossible.
This finishes (1) and (2).
