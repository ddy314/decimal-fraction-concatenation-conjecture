# A1. Reflection and odd exponents on pure rays

<a id="result"></a>

## 1. A restriction on all three slopes

Take the [pure equal prefixes](a1-pure-torus.md#statement) with
$b_1=b_2=10^e$, $b_3=10^{e+\delta}j$, $(j,10)=1$ and
$L=e+\mathrm{digits}(j)$. Let $e\to\infty$ through **even**
integers and write
$$
 \ell=\lim L/e,\qquad \gamma=\lim g/e,\qquad
 \kappa=\lim k/e .
$$
Under [the height inequality (V)](window-torus.md#scope), we have
$$
 \boxed{\gamma\ge1\quad\Longrightarrow\quad
  \ell,\gamma,\kappa\ \text{all have odd reduced denominators}.} \tag{1}
$$
In particular on **fixed arithmetic rays with a prescribed divisor
polynomial**, $\gamma\ge1$ and an even reduced denominator for
either $\gamma$ or $\kappa$ give finiteness for even $e$
**unconditionally**.
Indeed the strict inequality in the [ray theorem](a1-pure-rays.md#result)
is automatic here. The constants are ineffective.

The [previous local tests](a1-pure-inert.md#result) give the odd
denominator of $\ell$ from the divisor alone. We obtain (1) by
using all three numerators, including when their common factor grows.
The [odd-coefficient test](#odd) also gives
$$
 \boxed{1\le\gamma\le1+1/\kappa
       \quad\Longrightarrow\quad
       \ell\ \text{has even reduced numerator}.} \tag{1a}
$$
For example this excludes $g/e\to1$ with $\log j=o(e)$,
since then $\ell=1$. As in (1), the assertion for general
limits uses (V), and that on the prescribed arithmetic rays
is unconditional. Both tests work more generally if $q$ in
Section 2 is odd.

<a id="primitive"></a>

## 2. Primitive polynomial representatives

Use the [one-variable reduction](a1-pure-torus.md#rank) and the
[binomial factorization](a1-pure-inert.md#factor). The same data are
available from [the homogeneous argument](a1-pure-rays.md#conclusion)
in its unconditional range. In the notation here
$$
 \begin{gathered}
 M=10^{e+1},\quad G=10^g,\quad Z=10^k,\quad
 W=10^L,\quad m=10^\delta,\quad Q=1+M,\quad B=MGZ .
 \end{gathered}
$$
These powers are monomials in $s$ of degrees $d,f,p,l,u$,
respectively for $M,G,Z,W,m$, with $s$ evaluated at $10^b$.
Thus $M=10^a s^d$ with $a=e+1-bd$ and similarly for the others.
The degrees are fixed and $d,f,p>0$. We have
$$
 l/d=\ell<2,\qquad f/d=\gamma,\qquad p/d=\kappa,\qquad
 q=\gcd(a,d)\ \text{odd},\qquad D=d/q.
$$
The condition on $q$ holds since $q\mid e+1$ for even $e$.
On writing $T=10^{a/q}s^D$ we have
$Q=1+T^q$, $j=j_0 J_*(T)$, $J_*\mid 1+T^q$, $\deg_s j=l-d$.
Every rational factor of $Q$ is a polynomial in $T$ by the
same unramified factorization, up to a scalar. In particular
$D\mid l$.

Clear the projective point to relatively prime polynomials
$x,y,z$ representing $a_1,a_2,a_3$ in that order. The
[word and sphere](a1-pure-torus.md#statement) give
$$
 \begin{gathered}
 H^2=m^2 j^2(x^2+y^2)+z^2,\qquad
 \rho=H/(mj),\qquad t=z/(mj),\\
 \rho^2=x^2+y^2+t^2,\qquad
 G(Q+j/W)\rho=Bx+y+(Gj/W)t . \tag{2}
 \end{gathered}
$$
Here $H$ is rational by the word and polynomial by the first
identity. It represents the integer norm with the same multiplier
as the other three polynomials.

We spell out how the original size and coprimality conditions
pass to this representative. All coefficients have logarithmic
height $o(e)$, including those in a Bézout identity for $x,y,z$.
We may work at individual rational specializations of the
coefficients on the chosen subsequence or on a set in the
ultrafilter. All fixed identities, degrees and nonvanishings used
below persist there.

* Write $c$ for the multiplier taking the evaluations to the
  actual integers. Its denominator has logarithm $o(e)$ by the
  Bézout identity and integrality of the argument. At least one
  of $x,y,z$ is nonzero at zero. Thus $v_2(c)=o(e)$, since all
  three actual numerators are odd and a nonzero constant term
  dominates at 2. In particular **all three constant terms are
  nonzero and have the same dyadic valuation**.
* We have $(j,z)=1$ as polynomials. A common factor of positive
  degree would have an evaluation with numerator of logarithmic
  size $\gg e$. Clearing the denominators of the two cofactors
  and of $c$ costs only $o(e)$ in the logarithm. This contradicts
  $\gcd(j,a_3)=1$ at evaluation.
* Comparing leading degrees with the [digit sizes](a1-pure-rays.md#equation)
  gives, for an integer $h\ge0$,
  $$
  \begin{aligned}
   \deg x&=d+f-h,&\qquad \deg y&=d+f+p-h,\\
   \deg z&=l+u-f-h,& \deg H&=l+u+f+p-h .
  \end{aligned} \tag{3}
  $$
  Indeed $`\log_{10}|c|=bh+o(e)`$ from the first coordinate,
  $b\asymp e$ and $|c|\ge10^{-o(e)}$. The last degree follows
  from the sphere, with $\rho/y\to1$ at infinity by the word.
* The polynomial $H$ has **no real zero**. At a zero of $mj$ use
  the assertions for $z$ above. Elsewhere a real zero would give a
  common zero of $x,y,z$. In particular $\deg H$ is even.
  When $u>0$, $H(0)=z(0)$. The two signs at zero are distinguished
  by the evaluated congruence $H\equiv z\bmod 4$ for the actual
  odd integers, since $10^{2\delta}$ divides their difference.
  In this case $\rho-t=O(s^u)$ at zero by (2).

<a id="reflection"></a>

## 3. Reflection at zero and infinity

Assume $f\ge d$. Then $\delta>g$ is impossible since it would
give $2f=l<2d$ by the [limiting conditions](a1-pure-torus.md#statement).
Hence $u=f$ or $u=l-f$ by [the three regimes](a1.md#a1-k06).

Suppose $d$ is even. Then $D,l$ are even, $u\equiv f\bmod2$
and by (3)
$$
                        p\equiv h\bmod2 . \tag{4}
$$
In particular $M,W,j$ are even polynomials. Write
$\mathbf v=(\rho,x,y,t)$ and
$\mathbf v'=(\rho(-s),(-1)^p x(-s),y(-s),t(-s))$.
Use the form with diagonal $(1,-1,-1,-1)$ and put
$I=\langle\mathbf v,\mathbf v'\rangle$.

We claim that $I$ is polynomial. At a root of $j$, one of
$H-z,H+z$ vanishes to at least twice the multiplicity in $j$
by (2), since $z$ is a unit there. The sign is the same at
the opposite root. Indeed the two roots belong to the same
rational irreducible factor, since every such factor is even.
Thus the two cross products in
$$
 2(\rho\rho'-tt')=(\rho-t)(\rho'+t')+(\rho+t)(\rho'-t')
$$
are regular there. At zero use the last assertion of Section 2.
In fact, writing $x_0=x(0),y_0=y(0)$, we have
$$
 I(0)=\big((-1)^u-(-1)^p\big)x_0^2+
                   \big((-1)^u-1\big)y_0^2 . \tag{5}
$$
For $u>0$ this follows from $(\rho-t)(\rho+t)=x^2+y^2$
and the ratio of the leading terms of $\rho'+t'$ and $\rho+t$.
For $u=0$ it follows directly from (2).

At infinity normalize the vectors by $y,y'$ and write
$P=\rho/y$, $X=x/y$, $V=t/y$ and $P',X',V'$ for the corresponding
primed ratios, including the sign on $X'$. Then $P,P'\to1$,
$X,X'=O(s^{-p})$, $V,V'=O(s^{-2f-p})$. Subtraction in (2) gives
$$
 \begin{aligned}
 X-X'&=\frac{Q+j/W}{MZ}(P-P')
       -\frac{1-(-1)^f}{B}-\frac{j}{MWZ}(V-V'),\\
 (P+P')(P-P')&=(X+X')(X-X')+(V+V')(V-V').
 \end{aligned} \tag{6}
$$
The coefficient of $X-X'$ after substitution on the right of
the first line is $O(s^{-2p})$. Hence for even $f$ the first
two differences are $O(s^{-2f-p})$. Since both vectors are null,
$$
 2I=yy'\big((X-X')^2+(V-V')^2-(P-P')^2\big). \tag{7}
$$
For even $f$ this gives $\deg I\le2(d-f-h)$ if $I\ne0$.
The only possibility is a constant when $d=f$ and $h=0$.
Then $p$ is even by (4), so (5) gives zero as well.

For odd $f$ we have $f>d$. Now $V-V'=o(1/B)$, so (6) gives
$X-X'\sim-2/B$ and $P-P'=o(1/B)$. Hence
$$
                   I\sim 2yy'/B^2 .
$$
A nonzero polynomial cannot decay, so $h=0$ and $I$ is constant.
Then $p$ is even by (4) and $\deg y$ is odd. Comparing (5) and
(7) gives
$$
              x_0^2+y_0^2=(\mathrm{lc}(y)/\mathrm{lc}(B))^2 .
$$
This is impossible since $x_0,y_0$ have equal dyadic valuation
and the left side has odd valuation.

We are left with $f$ even and $I=0$. Formula (5) forces $p$
even. At ordinary real arguments orthogonal null vectors are
proportional, so the two triples of polynomials are proportional
over $\mathbb Q(s)$. Here $m$ is even as well. Primitivity
makes the multiplier constant and evaluation at zero makes it
one. Thus $x,y,z$ and all the monomials descend to $s^2$.
Repeat with $s^2$ evaluated at $10^{2b}$ until the degree of
$M$ is odd. This proves (1).

<a id="odd"></a>

## 4. Testing the first odd coefficient

Assume $d$ odd, including after the descent in Section 3.
Write
$$
  Y=g-\gamma(e+1),\qquad Z_0=k-\kappa(e+1),\qquad
  R=L-\ell(e+1) .
$$
Put $H_*=(1+T^q)/J_*$ and let $r$ be the smallest odd index
with odd coefficient in $H_*$. This exists since $H_*$ is
nonconstant and squarefree modulo 2. Thus $r\le(2-\ell)q\le q$.
The first odd index of $QJ_*=J_*^2 H_*$ with odd coefficient
is also $r$ in the variable $T$. The same holds reading
backwards since these factors are reciprocal. Indeed the
roots have absolute value one, the coefficients are real
and both endpoint coefficients are one.

We prove that if $\gamma\ge1$ and $l$ is odd then
$$
 \boxed{R\ge3,\quad
        2Y\ge R-1+\gamma q/r,\quad
        2Z_0\le\min(\kappa R,\kappa(R-1)+1),\quad
        \gamma>1+1/\kappa .} \tag{8}
$$
This proves (1a), since $d$ is odd.

### A coefficient bound

For a polynomial $F$ over $\mathbb Q$ that is a sum of two
squares in $\mathbb Q(s)$, give $s$ any real weight $w$ and
use coefficient valuation $v_2$. Write $v_w$ for the minimum
of the term weights. Then for **every odd** $i$,
$$
                 v_2([s^i]F)+iw\ge v_w(F)+1/2 . \tag{9}
$$
Indeed write $F=A\bar A$ for a polynomial over $\mathbb Q(\mathrm i)$.
One may clear the rational function poles in a norm representation
by assigning each pair of conjugate irreducible factors to the
two sides with nonnegative multiplicities summing to the required
order, and halving the orders at self-conjugate monic factors.
The leading coefficient is already a norm. Conjugation preserves
the dyadic valuation, hence $v_w(F)=2v_w(A)$. An odd coefficient
is a sum of traces of products of two coefficients, one conjugated.
By the [trace bound](window-dyadic-norm.md#trace) the trace
gains at least $1/2$, proving (9).

### The balanced weight

Suppose $\gamma\ge1$ and $l$ is odd. Apply (9) to
$$
  \Delta=1+B^2-P^2-2G^2Qj/W,\qquad P=GQ .
$$
For weight $\lambda$ on $M$ let $v$ be the Gauss valuation.
The four weights are $0,B_*,A_*,C_*$ as in the
[local calculation](a1-pure-inert.md#signs). Write
$$
 w_\lambda=R+\ell\lambda+(2-\ell)\min(0,\lambda),\qquad
 C_*=A_*+1-w_\lambda .
$$
At $\lambda_b=-(Y+Z_0)/(1+\gamma+\kappa)$ we have $B_*=0$.
At this weight put $\beta=-A_*$ and $`w=w_{\lambda_b}`$.
The [two balanced inequalities](a1-pure-norm.md#comparison) give
$$
 w>0,\qquad
 \beta>2\log_{10}(1+10^{|\lambda_b|})-\log_{10}2
            \ge\log_{10}2+|\lambda_b| . \tag{10}
$$
It is useful to normalize the norm as follows, where all
valuations in the formula are at the balanced weight:
$$
 \begin{aligned}
 U&=(1+B)/P,\qquad c=2j/(WQ),\\
 F&=\frac{\Delta}{P^2(1+U^2)}
    =-1-c+\frac{cU^2}{1+U^2}
       +\frac{2(1+B+B^2)}{P^2(1+U^2)},\\
 v(U^2)&=\beta,\qquad v(c)=1-w .
 \end{aligned} \tag{11}
$$
Here $F$ is a norm. Strict valuation comparisons for these
rational functions persist at nearby irrational weights.

If $\lambda_b\ge0$, the index $2f-l$ is positive and odd.
Its coefficient from the last term of $\Delta$ is unmatched
and has weight $A_*+1-w$. Since $A_*<0$ and $B_*=0$,
(9) implies $w\le1/2$. Thus $\lambda_b>0$ by integrality
of $R$, and $R\le0$. In particular $w\le2\lambda_b$ and
(10) gives $\beta>w$. At a sufficiently close irrational
weight the leading term of $F-1$ in (11) therefore has
weight strictly between 0 and 1 and exponent $-l$.

This is impossible. Write $F=N(A)$ over the Gaussian field.
We have $v(A)=0$ and $v(A-1)>0$, since an irrational weight
has residue field $\mathbb F_2$ even over $\mathbb Q_2(\mathrm i)$.
By the [trace bound](window-dyadic-norm.md#trace),
$F-1=N(A-1)+\operatorname{Tr}(A-1)$ can have weight below
one only if $v(A-1)<1/2$. Then the norm term leads alone
and its exponent is even.

### The first two integral displacements

Consequently $x=-\lambda_b>0$, $w=R-2x>0$ and
$$
          \beta=2((1+\gamma)x-Y)=2(Z_0-\kappa x).
$$
In particular $R\ge1$ and $Z_0>0$. At any $\lambda=-t$
with $t>0$ the exponent $2f-rD$ of the last term of
$\Delta$ is odd and has weight $C_*+rt/q$, by reading
$QJ_*$ backwards. The only odd term of $-P^2$ has weight
$A_*+1+t$. Thus whenever $A_*\le\min(0,B_*)$ and
$`w_\lambda\le1`$, (9) gives
$$
                    1-w_\lambda+rt/q\ge1/2 . \tag{12}
$$
Indeed if this failed, the indicated coefficient would survive
and $v(\Delta)\ge A_*$.

Suppose $w<1$. The [second sign test](a1-pure-norm.md#sign)
gives $\beta\le w$, since $\lambda_b<0$. By (10) and
$x>(R-1)/2$ we get $R\le2$.

* For $R=2$ we have $1/2<x<0.55$ by (10) and $\beta<1$.
  At $\lambda=-1/2$ we have $B_*>0$, $`w_\lambda=1`$ and
  $A_*=-\beta+2(1+\gamma)(x-1/2)<0$ since $\beta>0.80$
  and $\gamma\le4$. The latter follows from
  [the upper bound (9a)](a1-balanced-windows.md#equal-strip)
  when $\delta=g$, and from $g<L$ otherwise. Thus (12)
  forces $r=q$, whence $\ell=1$ and $J_*=1$.
  At the real point $M=10^{-x}$, $B=1$,
  $G^2M^2=10^{-\beta}$ and $W=10^R M$.
  Now $`\tau=j_0\,10^{-R}\ge1`$ by the original digits.
  The inequality $\Delta\ge0$ gives
  $$
    10^\beta\ge
    \big((1+10^x)^2+2\tau(1+10^x)10^{2x}\big)/2>10,
  $$
  a contradiction.
* For $R=1$, put $\alpha=1-w=2x$. By (12) we have
  $x\ge1/6$. Hence $2\alpha+\beta>1$ and $\alpha+2\beta>1$
  by (10). Up to weight strictly greater than one, (11) gives
  $$
                  F=-1-c+c/P^2+cB^2/P^2 .
  $$
  In the expansion at infinity the terms of $-c+c/P^2$
  have strictly negative exponents and weight at least $\alpha$.
  The last summand has weight $\alpha+\beta$. Its **constant**
  coefficient has weight greater than one if present. Indeed
  $$
       cB^2/P^2=(2j_0/10^R)\,Z^2 M^{2-\ell} J_*(T)/Q^3 .
  $$
  Expand in $T^{-1}$, interpreting $M^{2-\ell}=T^{(2-\ell)q}$.
  A constant coefficient has valuation $2Z_0+n$ with a
  nonnegative integer $n$, by integrality of the expansion
  and $R=1$. This is a positive integer and cannot equal one
  since $Z_0>0$ has odd denominator.
  These strict estimates persist at a nearby irrational weight.
  The product of the positive and negative parts of $F+1$
  has weight above one by $2\alpha+\beta>1$. Thus the
  [one-sided factorization](window-dyadic-norm.md#split)
  applied with constant $-1$ contradicts the norm property.

### Two more crossings

We have $w\ge1$. Put
$$
             x_c=\max(0,(1+2Y-R)/(2\gamma)) .
$$
Then $x_c<x$, since at the balanced weight
$C_*=1+2Y-R-2\gamma x\le A_*<0$. At $\lambda=-x_c$
we have $C_*\le0\le B_*$ and $A_*-C_*=R-1-2x_c>0$.
The same odd coefficient $2f-rD$ now gives $rx_c/q\ge1/2$
by (9), including if $x_c=0$. Hence
$$
       2Y\ge R-1+\gamma q/r,\qquad
       R\ge1+2x>1+q/r\ge2 .
$$

On $x<t<Z_0/\kappa$ at $\lambda=-t$ we still have
$A_*<\min(0,B_*)$. The [sphere inequality](a1-pure-norm.md#comparison)
gives $R-2t>0$, and taking a limit gives $2Z_0\le\kappa R$.
For the other bound let $t_0=(R-1)/2\ge x$. If
$2Z_0-2\kappa t_0>1$, take $t$ slightly larger than $t_0$
and irrational. Then $`0<w_\lambda<1`$, $A_*<0$ and
$B_*-A_*>1$. In
$$
           \Delta/P^2=-1-c+1/P^2+B^2/P^2
$$
the middle two terms have positive weights and strictly
negative powers, and the last term has weight above one.
The same factorization again gives a contradiction.

Finally the [real bound (5)](a1-pure-norm.md#comparison)
gives $`Y-\gamma x<\log_{10}\sqrt2`$, whence
$$
 R-1+\gamma\le 2Y<
  \frac{2\gamma Z_0}{1+\kappa}
         +0.302\left(1+\frac{\gamma}{1+\kappa}\right).
$$
Suppose $D'=1+\kappa-\gamma\kappa\ge0$. For $\kappa\ge1$
use $2Z_0\le\kappa(R-1)+1$ to get
$$
          (R-1)D'+\gamma\kappa<0.302(1+\gamma+\kappa),
$$
impossible since both $\gamma,\kappa$ are at least one.
For $\kappa<1$ use $2Z_0\le\kappa R$ and $R\ge2$ to get
$$
         1+\kappa+\gamma(1-\kappa)<0.302(1+\gamma+\kappa).
$$
The difference of the two sides is decreasing in $\kappa$
for $\gamma\ge1$, and is positive even at $\kappa=1$
since $\gamma\le4$. This proves (8).
