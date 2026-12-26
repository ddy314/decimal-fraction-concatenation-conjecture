# A1. Tests for the polynomial families on the JS boundaries

<a id="result"></a>

## 1. The first wall and the shallow curvature shell

Take the [fixed polynomial families](a1-js-rays.md#result) on the
first wall with $n_3\le2g$ or on the first curvature shell with
$b_2=10^\nu$ and $v_2(b_1),v_5(b_1)<\nu$. Keep the monomials
of [the one-variable description](a1-js-rays.md#setup) and put
$$
 \begin{gathered}
 p=[G],\quad k'=[Z],\quad r'=[10^r],\quad h'=2k'+r',
 \quad e=[E],\quad n'=[T],\quad s'=[10^s]=e+p-k',\\
 i'=\operatorname{ord}_0 b,\quad M=h'-i',\qquad m=n'-e.
 \end{gathered}
$$
Here $`[\,\cdot\,]`$ denotes the exponent in the growing variable
$S=10^q$, and $b=b_1$. In both ranges,
$$
 \boxed{M<2m,\qquad \deg \gcd(b,TV)\ge M-m.} \tag{1}
$$
On the **first wall**, [Section 9](#square) forces
$s'=2k'$ and [Section 11](#equal) excludes this equality.
Thus **there are no such polynomial families on the first
wall with $n_3\le2g$**. In particular the lifts in this
range form a finite set under [(V)](window-torus.md#scope)
by the fixed-family theorem. The cutoff is ineffective.

On the **curvature shell** [Section 7](#twosides) gives
$k\le(13/16-\epsilon_2)g$ outside a finite set under the
same hypothesis, for an absolute $\epsilon_2>0$.

The tests of polynomial identities are unconditional.
For the wall we first show
$$
                   s'<2k'\ \Longrightarrow\ n'<2p. \tag{2}
$$
This strict degree inequality will be used to exclude its
premise in Section 9.

<a id="reciprocal"></a>

## 2. The reciprocal variable

Use $t=1/S$ and write
$$
 A=b/H=1-U,\qquad V=t^e J,\qquad E=E_0t^{-e},\quad u=EV=E_0J.
$$
The polynomial $J$ in this note is in $t$, so it is a scalar
multiple of the reversal of $TV$ in $S$. We have
$$
 \deg A=M,\quad \deg J=m,\quad
 \operatorname{ord}_0 U\ge2k'>e,\qquad
     0<m\le e .
$$
Indeed $n'\le2p\le2e$, the strict gap $2k'>e$ is in
[the plane reduction](a1-js-polynomial.md#fibre), and a constant $J$ would give $M\le e$ by (3) below.
Both $A,J$ are nonnegative on the positive axis, $J(0)>0$,
and $U$ starts positively. By the [two complementary
divisibilities](a1-js-polynomial.md#fibre), with $H=H_0t^{-h'}$,
$$
           A\mid J(1+t^eJ),\qquad
           J\mid A(10H_0 A+t^{h'}). \tag{3}
$$
These follow first away from zero and then as polynomials since
$A(0)=1$ and $J(0)\ne0$. They imply that neither $A$ nor $J$
has a positive root. In particular the leading coefficients of
$A$ and $J$ are positive.

Consider the polynomial
$$
       C=\frac{J^2+J U/t^e}{A}
        = t^{-e}\left(\frac{J(1+t^eJ)}A-J\right).
$$
The right side has no pole at zero and the constant term is
$J(0)^2$. Consequently $0\le\deg C\le\max(2m-M,m-e)$.
If $M>2m$ then $C$ must be constant, $m=e$ and the leading
coefficient of $U$ makes this constant negative. This is
impossible.

### A constant quotient is impossible

Suppose $C=J(0)^2$. Rescale $t$ by the positive factor
$J(0)^{-1/e}$ and divide $J$ by its old constant so that
$t^eJ$ is preserved under substitution and $C=J(0)=1$ in
the new notation. The identity becomes
$$
          (J+t^e)U=t^e(1-J^2).
$$
Thus $Q=J+t^e$ divides $1-t^{2e}$. It has degree $e$, constant
term 1 and positive leading coefficient. As its roots have
modulus one, this leading coefficient is 1. Hence $m<e$.
Complex conjugation preserves the roots, which gives
$t^e Q(1/t)=Q(t)$. The first nonconstant coefficient of
$J$ is negative since $U$ starts positively. By reciprocity
this is also the leading coefficient of $J$, a contradiction.
This proves $M<2m$.

Now $\deg C=2m-M$ because $M<2m\le m+e$.
Write $D=\gcd(A,J)$ normalized by $D(0)=1$. Since
$J\mid AC$, we have $J/D\mid C$, giving
$\deg D\ge M-m$. Reversal preserves this common degree
since $TV$ is a unit at $S=0$, proving (1).

In fact $D$ is a Gaussian norm. At each of its roots in the
punctured line the [word and sphere](a1-js-rays.md#unique)
give poles of equal order in $X_1,X_3$ with regular $\rho,X_2$.
The square of the value of $X_1/X_3$ there is $-1$.
Hence each irreducible factor over $\mathbb Q$ splits into
two conjugate factors over $\mathbb Q(\mathrm i)$, which can
be normalized at zero. In particular $\deg D$ is even.

<a id="outer"></a>

## 3. An integral leading coefficient

The following observation uses both directions in (3).
At any prime $\ell\ne2,5$ such that $J(0)$ is an $\ell$-adic
unit, **all coefficients of $A$ and $J$ are integral at
$\ell$**.

Suppose some coefficient is nonintegral. Take
$$
 w=\max_{F=A,J}\ \max_{i>0,\ F_i\ne0}
                   -v_\ell(F_i)/i>0,\qquad F_i=[t^i]F .
$$
Substitute $t=\sigma z$ with $`v_\ell(\sigma)=w`$ and reduce.
The polynomials have unit constants and at least one has a
nonconstant reduction. Both divisibilities in (3) reduce
because the divisors have Gauss valuation zero and the
dividends are integral. We get
$$
             \bar A\mid\bar J,\qquad \bar J\mid\bar A^2 .
$$
But a nonconstant $\bar A$ has degree at least $2k'>m$,
whereas $\deg\bar J\le m$. Both reductions must therefore be
constant, a contradiction.

On the wall with $s'<2k'$ we have $u(0)=1$ by the
[contact estimate](a1-contact-windows.md#shells) as
$2k-s\to\infty$. Thus $J(0)=1/E_0$ is a unit away from 2 and
5. Suppose $n'=2p$. Then $(G^2V)(S=0)$ is a positive rational
number integral away from 2 and 5, since it is the leading
coefficient of $J$ times a decimal power. At both remaining
primes this same number is integral by $`2g-a_\ell\ge0`$ and
dominance of the constant term at $S=10^q$ as $q\to\infty$.
Here $`a_\ell=-v_\ell(V)`$ at evaluation. Consequently
$(G^2V)(S=0)\ge1$. But [the real discriminant at zero](a1-js-rays.md#offsets)
gives
$$
             2(10b(0)+1)(G^2V)(S=0)\le1,\qquad b(0)\ge0 ,
$$
which is impossible. This proves (2).

<a id="wall"></a>

## 4. A strict wall inequality from the next coefficient

On the first wall write
$$
 a=p-k'=r',\quad \tau=e-p,\quad c=2p-n',\quad R=a-i'.
$$
We prove the stronger necessary condition
$$
                         \boxed{c<R.} \tag{4}
$$
In particular on the stated wall under (V), for some absolute
$\epsilon_0>0$ outside a finite set, both $j=2,5$ satisfy
$$
                     2g-n_3+v_j(b)\le r-\epsilon_0 g .
$$
Indeed the leading exponent of $v_j(b)$ as a function of $q$
is $i'$ at both primes. We can use one positive margin because
the list of families is finite. The proof of (4) works also
when $s'=2k'$.

### Variables for the expansion

In this section $X$ and $Y$ denote the two normalized **numerators**
and $A$ still denotes the normalized first denominator. Use
$$
 \begin{gathered}
 \varepsilon=Z^{-2},\quad
 \theta=10^{-r-1}=Z/(10G),\quad \chi=\theta/G,\quad
 \lambda=G/E,\qquad \beta=\varepsilon/\chi,\\
 d=\beta/\lambda=10^{s-2k},\qquad W=Z^2 U,\qquad
 C_*=(1-u)/d,\\
 X=x/(10GH)=A+\varepsilon f,\qquad
 Y=y/(10EGZ)=1-\varepsilon q_*.
 \end{gathered} \tag{5}
$$
We expand at $t=0$. The orders of $\theta,\chi,\varepsilon,\lambda,\beta,d$ are respectively $a,p+a,2p-2a,\tau,p-3a,p-3a-\tau$,
all nonnegative since $s'\le2k'$. In particular $a>0$,
$p\ge3a+\tau$. By the [contact estimate](a1-contact-windows.md#shells),
$C_*$ is a polynomial with positive constant term and degree
$m-\deg d=3a-c$. The polynomial $W$ has degree $R>0$ and
negative leading coefficient since $A=1-\varepsilon W$ is
positive and $U$ starts positively.

By [the affine relation](a1-js-rays.md#setup) one has
$$
    f+q_*=\tfrac12+\theta-\chi(1-\lambda).
$$
In particular $f$ and $q_*$ are polynomials of degrees at most
$p+a$ and $s'$ respectively, by (6) there. Set
$$
                \eta=z/T,\qquad \phi=\eta/u .
$$
Here $x,y,z$ are the three numerator blocks. For a series $B$,
use $B_0$ for its constant term. The size conditions at actual
evaluations, including [JS3](a1.md#a1-04), give
$$
 \begin{gathered}
 0\le W_0\le f_0\le1/2,\qquad 0<u_0\le1,\qquad 0<\eta_0\le1,\\
 0\le\beta_0,\lambda_0\le1/10,\qquad 0\le d_0\le1 .
 \end{gathered} \tag{6}
$$
For $\beta$ use $g\ge3r+2$, and for $\lambda$ use $\nu\ge g+1$.

<a id="expansion"></a>

### The word through two further orders

Set $I=\theta-W$, $l=1/2+I$ and
$$
 B=C_*-\tfrac18-\theta/2+\theta I,\qquad
 D_*=(l f-B)/\chi .
$$
We will see that $D_*$ is a polynomial of degree at most $a$.
The normalized radius $R_*=\rho/(10EG^2 Z)$ and normalized
last coordinate $\zeta=\varepsilon\chi\phi$ satisfy
$$
 (1+\varepsilon(I+\chi\lambda u)) R_*
    = X+\varepsilon(\chi Y+\chi\lambda u\,\zeta),\qquad
 R_*^2=Y^2+\varepsilon(X/A)^2+\zeta^2
$$
by [the word and sphere](a1-js-rays.md#setup).
Write $\Pi=(R_*-Y-\varepsilon/2)/\varepsilon^2$. The word gives
$$
 C_*=\Pi(1+\varepsilon(I+\chi\lambda u))
       +(1/2-q_*)(I+\chi\lambda u)+q_*\chi-\chi^2\lambda\eta .
 \tag{7}
$$

For clarity, the first three terms of the square-root calculation
are as follows. In this calculation write $F=f+q_*$.
Taking the sign $R_*(0)=1$ and expanding the sphere gives
$$
 \Pi= B_0'+\varepsilon B_1'+\varepsilon^2 B_2'
                    +\chi^2\phi^2/2
               \pmod {t^{2(p+a)+1}},
$$
where
$$
 \begin{aligned}
 B_0'&=f+q_*/2-1/8,\\
 B_1'&=F^2/2-F/2+1/16+q_*/8+fW,\\
 B_2'&=\big(q_*^3+2f q_*^2+(f^2+2fW)q_*+2f^2W+2fW^2\big)/2\\
     &\hspace{1em}-(6F^2+4fW)/8+(5q_*+6f)/16-5/128 .
 \end{aligned}
$$
Indeed these are obtained by expanding $Y\sqrt{1+(\varepsilon(X/A)^2+\zeta^2)/Y^2}$. Terms containing $\varepsilon^3$ or
$\varepsilon\chi^2$ in $\Pi$ have order greater than $2(p+a)$.

Substitute $q_*=1/2+\theta-\chi(1-\lambda)-f$ and
$\chi\lambda u=\chi\lambda-\varepsilon C_*$ into (7).
Collecting terms of order below $p+a$ gives $lf=B$ modulo
$t^{p+a}$. This proves the polynomial claim for $D_*$ since
$\deg(l f-B)\le p+2a$. Through the next order, division by
$\chi$ gives
$$
 \begin{aligned}
 D_*={}&(1-\lambda)(f-2\theta+W)-\lambda/2-\beta J_*\\
 &+\chi\big((1-\lambda)^2+\lambda\eta-\phi^2/2
                    -\beta J_{1,0}-\beta^2 J_{2,0}\big)
                \pmod {t^{p+a+1}}, \tag{8}\\
 J_*={}&(2\theta-W)(1/8+\theta/2)+\theta C_*
                  + f\big((\theta+W)/2-1/8-C_*\big).
 \end{aligned}
$$
Only the constant terms of the coefficients at
$\varepsilon\chi,\varepsilon^2$ in (7) are needed. Before
evaluating at zero the expressions for them with $\theta$
set equal to zero are
$$
 \begin{aligned}
 J_{1,0}&=\left[(1-\lambda)(W/2-C_*)+f\lambda/2+
                                  \lambda/4-1/8\right]_0,\\
 J_{2,0}&=\left[Wf/8-f C_*/2-f/16-C_*/8-1/128\right]_0 .
 \end{aligned}
$$
Here $[\ ]_0$ means evaluation at zero.

<a id="coefficient"></a>

### Removing the square of the contact error

The low-degree polynomial in Section 2 becomes
$$
       C^\circ=E_0^2 C=\frac{u^2+d\theta W u}{1-\varepsilon W},
       \qquad \deg C^\circ=2a-R-2c-2\tau .
$$
Here we used $d\theta=\varepsilon E$.
Since $u=1-d C_*$ and $\varepsilon/d=\chi\lambda$,
$B^\circ=(1-C^\circ)/d$ is a polynomial. The exact equality
$$
 \beta C_*^2
 =\lambda(2C_*-\theta W-B^\circ)+\beta\theta W C_*
      -\chi\lambda^2 W C^\circ \tag{9}
$$
follows by clearing the denominator.

Multiply (8) by $l$ and use $l f=B+\chi D_*$. In particular
$$
 \begin{aligned}
 lJ_* &=-C_*^2+(W+3\theta)C_*/2+P_0+\chi D_* J_f,\\
 J_f &=(\theta+W)/2-1/8-C_*,\\
 P_0 &=l(2\theta-W)(1/8+\theta/2)
        +(\theta I-1/8-\theta/2)((\theta+W)/2-1/8).
 \end{aligned}
$$
Here $P_0$ is a polynomial of degree at most $3a$.
Replace $\beta C_*^2$ by (9), and put
$$
       T_*=\beta\big((3\theta+W)/2-\theta W\big)C_* .
$$
The result is
$$
 \begin{aligned}
 T_*={}&P_{\rm low}+\chi\,B_{\rm top}\pmod{t^{p+a+1}},\\
 P_{\rm low}={}&(1-\lambda)(B-l(2\theta-W))-\lambda l/2
            +\lambda(2C_*-\theta W-B^\circ)-lD_*-\beta P_0,\\
 B_{\rm top}={}&(1-\lambda)D_*-\beta D_*J_f-\lambda^2W C^\circ\\
 &+l\big((1-\lambda)^2+\lambda\eta-\phi^2/2
                     -\beta J_{1,0}-\beta^2 J_{2,0}\big).
 \end{aligned} \tag{10}
$$
Every term of $`P_{\rm low}`$ has degree at most $p$.
Use $\deg B\le3a$, $\deg B^\circ\le2a$, $\deg D_*\le a$,
$\deg\lambda=\tau\le p-3a$ and $\deg\beta=p-3a$.

### The sign at degree $p+a$

We claim $`(B_{\rm top})_0>0`$. For the rest of this calculation
take constant terms throughout, dropping the subscripts except
on $`J_{1,0},J_{2,0}`$. In particular $l=1/2-W$ and
$$
 \begin{gathered}
 C_*=\tfrac18+lf,\quad u=1-dC_*\ge7/8-f/2,\qquad
 C^\circ=u^2,\\
 J_*=-l f(f+1/2)-W/8\le0,\qquad J_f=-l(f+1/2),\\
 D_*=(1-\lambda)(f+W)-\lambda/2-\beta J_*
                    \ge (1-\lambda)(f+W)-1/20 .
 \end{gathered}
$$
By (6), $-1/2\le J_f\le0$, $`J_{1,0}\le1/20`$ and
$`J_{2,0}\le0`$. For $`J_{1,0}`$ use $W/2-C_*\le1/8$,
and for $`J_{2,0}`$ use $Wf/8\le f/16$. Therefore the sum of
$-\beta D_* J_f$, $-\lambda^2 W C^\circ$ and
$`-l(\beta J_{1,0}+\beta^2 J_{2,0})`$ is at least $-1/100$.
Since $\phi\le1/u$, (10) gives
$$
 B_{\rm top}\ge
   \frac{81}{100}(f+1/2)-\frac{1}{20}-\frac1{100}
      -\frac{1}{4(7/8-f/2)^2}>0 .
$$
The last function is concave and positive at both endpoints
of $[0,1/2]$. This proves the claim.

Consequently $T_*$ has a positive coefficient at degree
$p+a$. Yet its degree is $p+a+R-c$ and its leading coefficient
is negative. Indeed $-\theta W$ leads in the middle factor of
$T_*$ with a positive coefficient, whereas $C_*=(1-u)/d$ has
negative leading coefficient since $u$ is nonconstant and
positive. This proves (4).

<a id="derivative"></a>

## 5. A slope bound on the whole shallow curvature shell

In either range of Section 1 use
$$
 a=p-k',\qquad \tau=e-p,\qquad c=2p-n',\qquad
 R=r'-i',\qquad \omega=\operatorname{ord}_0 W,\qquad W=Z^2 U .
$$
Then
$$
            \boxed{p+R+\tau+3c+2\omega+2\le6a.} \tag{11}
$$
In particular under (V) there is an absolute $\epsilon_1>0$
such that, outside a finite set on the stated curvature shell,
$$
                     k\le(5/6-\epsilon_1)g .
$$
Indeed $R>0$ for each family by the sign of the lowest
coefficient of $w$ in $S$ and its positivity at infinity.
Use the finite list once more. This estimate includes the side
$s<2k+1$ and $\mathcal K=2$.

Keep $\varepsilon=Z^{-2}$. In the notation of Section 2 put
$$
        C^\circ=E_0^2 C,\qquad Q=2u+\varepsilon E W .
$$
These are polynomials with nonzero constants, of degrees
$2a-R-2\tau-2c$ and $m=p-\tau-c$ respectively.
In fact the first degree is positive by (1). This also gives
$\deg(\varepsilon E W)=2k'-e+R<m$.
The identity defining $C$ gives
$$
             Q^2-4C^\circ=(\varepsilon E W)^2
                                      -4\varepsilon W C^\circ .
$$
The two terms on the right have orders
$2(2k'-e)+2\omega$ and $2k'+\omega$.
The first is strictly smaller since
$\omega<R<2a-2\tau-2c\le 2(e-k')$.
Thus the logarithmic derivative
$$
 t\frac{d}{dt}\log(Q^2/C^\circ)=
     \frac{2tQ'C^\circ-tQ(C^\circ)'}{Q C^\circ}
$$
has order exactly $2(2k'-e)+2\omega$ at zero.
There are two further zeros of the numerator on the positive
axis. Indeed $W$ starts positively and ends negatively. Up to
and including its first positive root $t_0$, both $Q$ and
$C^\circ=u(u+\varepsilon E W)/A$ are positive. On this
interval $Q^2/C^\circ-4$ is positive near zero by the two
orders above, negative just to the left of $t_0$ by the
factorization
$$
 Q^2-4C^\circ=\varepsilon W(\varepsilon E^2 W-4C^\circ),
$$
and zero at both ends. Its positive maximum and negative
minimum thus occur at distinct interior points. The numerator
has degree at most $m+\deg C^\circ$, giving (11).

<a id="radius"></a>

## 6. A local bound at the first root of the denominator

For any rational prime $\ell$ give $t$ the rational weight
$$
         w_\ell=\max_{j>0,\ A_j\ne0} -v_\ell(A_j)/j,
                     \qquad A_j=[t^j]A ,
$$
and use the corresponding Gauss valuation $v$. Thus $v(A)=0$
and the reduction is nonconstant. Equivalently, substitute
$t=\sigma z$ with $`v_\ell(\sigma)=w_\ell`$ in a finite extension
of $`\mathbb Q_\ell`$ before taking the usual coefficient
valuation. Write $`A^\bullet=t\,dA/dt`$.
We claim that
$$
 \boxed{\quad 0\le-v(V)\le v(A^\bullet)
          \le\max_{A_j\ne0,\ v_\ell(A_j)+j w_\ell=0,\ j>0}v_\ell(j).\quad}
 \tag{12}
$$
At $\ell=2$ one has in fact
$$
                   v(A^\bullet)\ge -v(V)+1/2. \tag{13}
$$
For example, if $v(V)<0$ then every positive index $j$
shown in (12) must be divisible by $\ell$. At the dyadic
place it must even be divisible by 4 in this case. If
$\ell=2$ and $v(V)=0$ then both $\bar A$ and $\bar V$
are squares.

### The two complementary factors

Use $D$ from Section 2 and write $A=D A_1$, $u=D B$.
Both $D,A_1$ have constant term 1 and Gauss valuation zero
by multiplicativity. The polynomial
$$
                Y=(u+\varepsilon E W)/A_1
$$
exists by $A C^\circ=u(u+\varepsilon EW)$ and
$\gcd(A_1,B)=1$. The degrees satisfy
$$
           \deg B=m-\deg D,\qquad
           \deg Y=m-\deg A_1 .
$$
If $v(V)>0$, then $A\mid J(1+V)$ in (3) gives
$\bar A\mid\overline{J_*}$ where $J_*$ is $J$ scaled to
Gauss valuation zero. The divisibility reduces as in Section 3,
since $1+V$ has reduction 1. This contradicts
$\deg\bar A\ge2k'>m$. The last inequality in (12) holds by
looking at the indicated terms of $A^\bullet$.

Suppose $\alpha=-v(V)>0$. Scale $u,B,Y$ by the same
constant to make $v(u)=0$ in this paragraph. Write $\xi$
for the corresponding multiple of $\varepsilon E W$.
Then
$$
         A_1Y=DB+\xi,\qquad v(\xi)=\alpha,\qquad v(B)=v(Y)=0 ,
$$
since $v(\varepsilon W)=v(1-A)=0$ and before scaling
$u=EV$. Define $L=D^\bullet B+A_1^\bullet Y$.
The product rule gives
$$
       A^\bullet Y=D L+D^\bullet\xi,\qquad
       A^\bullet B=A_1 L-A_1^\bullet\xi . \tag{14}
$$

We prove
$$
              v(A^\bullet)\ge
                   \alpha+\min(v(D^\bullet),v(A_1^\bullet)).
$$
If this fails then $v(L)=v(A^\bullet)$ and therefore, with
$A^\bullet_*$ scaled to valuation zero,
$$
  \bar D\mid\overline{A^\bullet_*}\,\bar Y,\qquad
  \bar A_1\mid\overline{A^\bullet_*}\,\bar B.
$$
Both divisors have nonzero constant term, so we can remove
$z^{2k'}$ from $\overline{A^\bullet_*}$. The remaining
degree is at most $R$. This requires
$$
 \begin{aligned}
  \deg\bar A
       &=\deg\bar D+\deg\bar A_1\\
       &\le 2R+\deg Y+\deg B
        =2R+2m-M=R+2m-2k'.
 \end{aligned}
$$
But $R\le r'\le2k'-p$ and $m\le p<2k'$, so the right
side is at most $p<2k'\le\deg\bar A$. This contradiction
proves (12).

### The dyadic gain

The strict inequality
$v(A^\bullet)>\min(v(D^\bullet),v(A_1^\bullet))$
forces equality of the two valuations in the minimum, by
$A^\bullet=D^\bullet A_1+D A_1^\bullet$.
At 2, write $D=F\overline F$ over $\mathbb Q(\mathrm i)$
by Section 2, using the bar here for complex conjugation.
Then $v(F)=0$ and
$D^\bullet=\operatorname{Tr}(F^\bullet\overline F)$
has valuation at least $1/2$ by
[the trace bound](window-dyadic-norm.md#trace).
This proves (13) when $v(V)<0$.

Return to reduction modulo the maximal ideal, now at 2.
As $\alpha>0$, (14) and the preceding calculation give
$\bar D=D_1^2$, $\bar A_1=A_2^2$ in the algebraic closure
of the residue field. In fact both derivatives vanish
on reduction. Also $\bar D\bar B=\bar A_1\bar Y$, so
$$
 \begin{aligned}
 4\deg\gcd(D_1,A_2)
     &\ge(\deg\bar A_1-\deg B)+(\deg\bar D-\deg Y)\\
     &\ge2k'-(2m-M)=2(2k'-m)+R>2R .
 \end{aligned}
$$
Here $2k'-m\ge R>0$ as above.

Now $D_1A_2$ has constant term 1 and is the square root
of $\bar A$. Its other terms have indices between $k'$
and $k'+R/2$. The derivative times $z$ is divisible by
$\gcd(D_1,A_2)$ and supported on the same interval.
Removing $z^{k'}$ leaves degree at most $R/2$, hence this
derivative vanishes as well. Therefore $\bar A$ is a fourth
power, proving the divisibility by 4.

### The case $v(V)=0$ at 2

Put $j_0=\min(1,v(D^\bullet))\ge1/2$. We claim that both
$v(A^\bullet)$ and $v(V^\bullet)$ are at least $j_0$.
Suppose first that $v(A^\bullet)<j_0$. Then the reduction
of $A^\bullet$ scaled to valuation zero is divisible by
$\bar D$, using $A=D A_1$. Its support starts strictly
above $2k'$ since the term at $2k'$ has valuation at
least 1. Removing the factor $z^{2k'+1}$ leaves a nonzero
polynomial of degree at most $R-1$, yet
$$
 \deg\bar D\ge2k'-\deg A_1\ge2k'-m\ge R .
$$
This contradiction proves the first bound, hence (13),
and also $v(A_1^\bullet)\ge j_0$ by the product rule.

For the second bound write $V=D B_*$, where
$B_*=E_0^{-1}t^e B$. By (3) one has $A_1\mid 1+V$.
The quotient has valuation zero, since $1+V$ has valuation
zero and $v(A_1)=0$. If $v(V^\bullet)<j_0$ then the
reduction of $V^\bullet$ scaled to valuation zero is
therefore divisible by $\bar A_1$. But $V^\bullet$ has
the same initial form as $D B_*^\bullet$, and
$\bar A_1$ is coprime to $z\bar D$ by
$\bar A_1\mid 1+\bar D\bar B_*$. After removing these
factors we find
$$
 \deg B\ge\deg\bar A_1\ge2k'-\deg D>m-\deg D=\deg B .
$$
This proves the claim. Both reductions $\bar A,\bar V$
have zero derivative in characteristic 2, so they are squares
over the algebraic closure of the residue field.

<a id="twosides"></a>

## 7. Using both ends of the derivative calculation

In both ranges of Section 1 the parameters of Section 5 satisfy
$$
 \boxed{\begin{aligned}
             3\tau+3c+\omega &<2a,\\
          3p+5\tau+9c+8\omega+4 &\le16a .
 \end{aligned}} \tag{15}
$$
The second inequality improves the slope bound in Section 5.
Under (V), for some absolute $\epsilon_2>0$ outside a finite set
on the stated curvature shell,
$$
                k\le(13/16-\epsilon_2)g .
$$
On its side $s=2k+1$ one can replace $13/16$ by $8/11$.
Indeed $s'\le2k'$ gives $p\ge3a+\tau$, with equality on
that side. There the first inequality yields $p<11a/3$.
Use the finite list of families as before.

Write $C^\circ,Q,W$ as in Section 5. Set
$$
 \begin{gathered}
 b_*=\deg C^\circ=2a-R-2\tau-2c,\qquad
 l_*=2k'-e\ge a,\qquad d_*=2(m-l_*-R)=2(2a-R-c)>0,\\
 L_*=2k'W+W^\bullet,\qquad
 S_*=\frac{2Q^\bullet C^\circ-Q(C^\circ)^\bullet}{t^{2l_*}} .
 \end{gathered}
$$
By Section 5 the polynomial $S_*$ has order $2\omega$.
Its degree is $m+b_*-2l_*$ since $2m-b_*=M>0$.
The order and degree of $L_*$ are $\omega,R$.

### A derivative ratio

Consider the rational functions
$$
 F=\frac{Q^2}{C^\circ},\qquad H_*=t^{2k'}W,\qquad
 J_*=\frac{(F^\bullet)^2 H_*}{F(H_*^\bullet)^2}.
$$
Thus $J_*$ is the square of the ratio of the derivatives
of $\sqrt F$ and $\sqrt{H_*}$ wherever both are defined.
Near zero on the positive real axis it is positive by Section 5.
At infinity the same identity for $Q^2$ gives, writing $Z=Z_0t^{-k'}$,
$$
 \begin{aligned}
 F&=-4Z_0^{-2}H_*\big(1+O(t^{-d_*})\big),\\
 J_*&=-4Z_0^{-2}+O(t^{-d_*}).
 \end{aligned} \tag{16}
$$
Indeed the relative order of the correction from
$(\varepsilon E W)^2$ is $d_*$, and $4C^\circ$ has
degree $b_*<2l_*+2R$. For the second line use
$F^\bullet/F=H_*^\bullet/H_*+O(t^{-d_*})$, where the
limiting logarithmic derivative is $M\ne0$. In particular
$J_*$ is nonconstant.

With $B_*=4l_*-2k'=2(p-3a-2\tau)$, direct substitution gives
$$
          J_*=\frac{t^{B_*}W S_*^2}{(C^\circ)^3 L_*^2}.
$$
The nonzero Laurent polynomial
$(J_*+4Z_0^{-2})(C^\circ)^3 L_*^2$ therefore has order
at least $2\omega+\min(0,B_*+3\omega)$ at zero. By (16)
its degree is at most $3b_*+2R-d_*$. Consequently
$$
   2\omega-2\tau\le2\omega+\min(0,B_*+3\omega)
          \le2a+R-6\tau-4c ,
$$
using $B_*\ge-2\tau$. Substitute $R<2a-2\tau-2c$ from (1)
to obtain the first inequality of (15).

### The remaining derivative

By the quotient rule
$$
 J_*^\bullet=\frac{t^{B_*}S_* K_*}{(C^\circ)^4 L_*^3},
$$
where
$$
 \begin{aligned}
 K_*={}&
 (B_* W S_*+W^\bullet S_*+2W S_*^\bullet) C^\circ L_*\\
 &- W S_*\big(3(C^\circ)^\bullet L_*+2C^\circ L_*^\bullet\big).
 \end{aligned}
$$
This is a nonzero polynomial of order at least $4\omega$.
Using (16) on $J_*^\bullet$ bounds its degree by
$$
 4b_*+3R-d_*-B_*-(m+b_*-2l_*)=2b_*+4R-m .
$$
Hence
$$
       p+3\tau+3c+4\omega\le4a+2R .
$$
Adding twice (11) gives the second inequality of (15).

<a id="compressed"></a>

## 8. The indices at the first root

Use Section 6, write $`w_\ell=s_0/d_0`$ in lowest terms with
$d_0>0$, and let $j$ run over the positive indices in (12).
Then
$$
 \begin{aligned}
 -v(V)>0 &\ \Longrightarrow\ \ell d_0\mid j,\\
 \ell=2,\quad -v(V)>1
   &\ \Longrightarrow\ d_0\text{ even},\quad
                              j\equiv2d_0\pmod{4d_0}.
 \end{aligned} \tag{17}
$$

Put $\alpha=-v(V)>0$. As in Section 6 scale $u$ and
$\varepsilon E W$ by the same constant to get polynomials
$U_*,\xi$ of valuations 0 and $\alpha$. Scale $C^\circ$
by the square of this constant to get $C_*$, so that
$$
                A C_*=U_*^2+\xi U_* .
$$
Thus $v(C_*)=0$. Reduce after the substitution $t=\sigma z$
from Section 6. By rationality of the original coefficients
the nonzero terms of $\bar U_*$ all have exponents in one
class $j_0\bmod d_0$. Similarly $\bar A$ has exponents
divisible by $d_0$. Therefore
$$
 \bar A=A_0(z^{d_0}),\quad
 \bar U_*=z^{j_0} U_0(z^{d_0}),\quad A_0\mid U_0^2 ,
 \qquad 0\le j_0<d_0 .
$$
For divisibility use $A_0(0)=1$ and polynomial division before
substituting $z^{d_0}$. If the derivative of $A_0$ were nonzero,
its product with the variable would be supported in degrees
at least $2k'/d_0$. Hence
$$
       \deg\gcd(A_0,A_0')\le\deg A_0-2k'/d_0 .
$$
This requires at least $2k'/d_0$ distinct roots of $A_0$,
yet $\deg U_0\le m/d_0<2k'/d_0$. Consequently $A_0'=0$,
proving the first line of (17).

### The terms of valuation one

Now take $\ell=2$ and $\alpha>1$. Over an algebraic closure
of the residue field write
$$
        \bar A=(1+H_1)^2,\qquad
        \bar U_*=(1+H_1)C_1,\qquad \bar C_*=C_1^2 .
$$
This is possible by the first line of (17) and
$\bar A\bar C_*=\bar U_*^2$. The exponents of $H_1$ lie in
$[k',k'+R/2]$ and $\deg C_1\le b_*/2$, using $b_*$
from Section 7. Thus $C_1$ is exactly the part of $\bar U_*$
below degree $k'$, and the nonzero product $H_1 C_1^2$
lies entirely in the interval
$$
                         b_*<j<2k' .
$$
Indeed $R+b_*\le2a\le k'$ and $R>0$.

The polynomial $A C_*$ has no terms in this interval even
before reduction, so each such coefficient of $U_*^2$
has valuation greater than 1 after substituting $t=\sigma z$.
In these degrees the cross terms of that square, divided by
2 and reduced, are exactly $H_1 C_1^2$. Products within
the lower or within the higher part of $\bar U_*$ cannot
contribute by their degrees. Accordingly, whenever
$`[z^j]\,(H_1 C_1^2)\ne0`$, the square term at degree $j$ must
have valuation exactly 1. In particular $j$ is even and
the coefficient of $z^{j/2}$ in $U_*(\sigma z)$ has
valuation $1/2$.

The latter valuation requires $d_0$ even and
$j/2\equiv j_0+d_0/2\bmod d_0$, by comparing to a coefficient
of valuation zero. Hence the exponents of $H_1 C_1^2$ lie in
the class $2j_0+d_0\bmod 2d_0$. Those of $C_1^2$ lie in
the class $2j_0\bmod 2d_0$, forcing all exponents of $H_1$
to be $d_0\bmod 2d_0$. Squaring proves (17).

<a id="square"></a>

## 9. Excluding the open slope range on the first wall

On the first wall in Section 1 we have
$$
                             \boxed{s'=2k'.} \tag{18}
$$
The proof compares the first root of $A$ with two weights
fixed by the length monomials. The two weights are the same
at 2 and 5. The first root of $A$ may depend on the prime.
At a possible coincidence at 5 a second use of the gap in
$A$ gives a degree contradiction in the residue field.

Assume $s'<2k'$ and use the notation of Section 4. Thus
$u(0)=1$, $H=GZ$, $h'=p+k'$. Write
$$
 \begin{gathered}
 \delta=\frac1{10H}=\varepsilon\theta,\qquad
 \Lambda=\delta/E,\qquad d=\varepsilon^2/\Lambda,\\
 N_X=h'+p,\qquad N_Y=h'+e=N_X+\tau<4k' .
 \end{gathered}
$$
Here $d$ is the monomial from (5), of strictly positive order
$4k'-N_Y=2k'-s'$. In particular
$$
            C_{*,0}=[t^0]C_*\in[1/8,3/8]\cap\mathbb Z[1/10]
$$
by Section 4 and the integrality in Section 3. We will also
use $\deg X\le N_X$ and $\deg Y=N_Y$, with $X,Y$ the normalized
numerators in (5). The leading term of $Y$ is $y(0)\Lambda$,
where $y(0)$ is taken in $S$. This coefficient $y(0)$ is
a unit at both 2 and 5 by coprimality with $b_2$ at evaluation.

### A square identity

Put $J_1=A+\delta$. The affine relation and the two equations
for $R_*$ in Section 4 give
$$
 \begin{aligned}
 X-Y&=J_1-1+\varepsilon/2-\delta/G+\Lambda,\\
 K&=(J_1+\delta V)\zeta-\delta V R_*,\\
 K^2&=(X+\delta Y/G)^2-
 J_1(J_1+2\delta V)\big(Y^2+\varepsilon(X/A)^2\big).
 \end{aligned} \tag{19}
$$
The last line follows by subtracting the squares of
$(J_1+\delta V)R_*-\delta V\zeta$ and $K$. In particular
$A^2 K^2$ is a polynomial of order at least $2N_X$, since
$\zeta$ has order $N_X$ and $\delta V$ has order $N_Y$.
For use in reductions put
$$
 U_1=\frac{X/Y+\delta/G}{J_1},\qquad
 W_1=\frac{X}{A Y Z},\qquad R_1=\frac{\delta V}{J_1}.
$$
Thus
$$
 \left(\frac K{J_1 Y}\right)^2
                  =U_1^2-(1+2R_1)(1+W_1^2). \tag{20}
$$

### Comparing the weights

Take $\ell=2$ or 5 and give $t$ weight $w$ as in Section 6.
Write $g_v,k_v,h_v,\nu_v$ for the values of $G,Z,H,E$.
They are affine functions of $w$ with slopes $-p,-k',-h',-e$,
independent of $\ell$ since all monomial coefficients are
decimal powers. Write $w_G,w_Z,w_H,w_T$ for the respective
zeros of $g_v,k_v,v(\delta),v(\Lambda)$, and $`w_A=w_\ell`$
from Section 6. Then $w_G<w_Z$ by taking $G=1$ in the
[real discriminant inequality](a1-js-rays.md#offsets),
which forces $Z>1$ there. In particular
$$
       w\ge w_H\quad\Longrightarrow\quad g_v<0,\quad g_v<k_v .
$$
Indeed $h_v=g_v+k_v\le-1$ there and $p>k'$.

For reductions at rational weights substitute $t=\sigma z_*$
with $\sigma=10^w$. We can work in a totally ramified
extension with residue field $`\mathbb F_\ell`$, adjoining
$10^{1/f}$ by Eisenstein for a common denominator $f$ of
the weights in use. In particular a decimal monomial of
value zero reduces to its pure power of $z_*$. Write a bar
for reduction, scaling to value zero when a leading part
is needed.

At $w\ge\max(w_A,w_H)$ both $A$ and $u$ have valuation zero.
Indeed $D$ divides $A$, and $B$ of Section 6 divides $A+\delta$
by (3). All these factors have constant term 1. For strict
inequality the reductions of $A,u$ are both 1. If $w_A>w_H$,
then at $w_A$ we have $\nu_v=-v(V)\ge0$ by (12), so
$\nu_v>0$ at $w_H$ and $w_T>w_H$.

<a id="order"></a>

### When can $w_A$ exceed both other weights?

Suppose $w_A>\max(w_H,w_T)$. There is a unique weight
$w_*$ with $v(\delta V/A)=0$. Indeed the slopes of
$v(V/A)$ are at least $e-\deg A_1\ge e-m\ge0$ from
$V/A=t^e B/(E_0 A_1)$. At $w_A$ the value of $\delta V/A$
is $v(\Lambda)>0$, so $w_*<w_A$. At $w_*$ we have
$v(V)<v(A)$ since at $w_A$, $v(V)\le0$ and in fact
$e-m=2\tau+c>0$ by (2). Thus $v(\delta)>0$ and $w_*>w_H$.

At $w_*$ put $a_0=-v(A)$ and $b_0=-v(\Lambda)=v(u)-v(A)$.
Since $v(A)\le-2k'(w_A-w_*)$ and
$0\ge v(u)\ge-m(w_A-w_*)$, we have
$$
       a_0\ge b_0>a_0/4>0,\qquad
       k_v=k_v(w_T)+(k'/N_Y)b_0 .
$$
Here $m/(2k')<3/4$ by $c>0$ and $2k'\ge4p/3$.
We claim the assumed ordering is impossible if either
$$
 v_\ell(C_{*,0})\le-2v_\ell(2)
 \qquad\text{or}\qquad
 \ell=5,\quad k_v(w_T)<0 . \tag{21}
$$

Indeed in the first case the first nonconstant coefficient
of $u=1-d C_*$ gives
$$
 -b_0=v(\Lambda),\qquad
 b_0-a_0=v(u)\le b_0-4k_v+v_\ell(C_{*,0}).
$$
So $`a_0\ge4k_v+2v_\ell(2)`$. In the second case
$2k_v<b_0\le a_0$ by $2k'<N_Y$. In either case
$b_0>\max(k_v,0)$ and $`a_0\ge2k_v+v_\ell(2)`$.
The leading term of $Y$ gives $v(Y)\le-b_0$.
Using (19) now gives
$$
       v\big(X/(A Y)\big)\ge
       \min\big(a_0,b_0,a_0+b_0-2k_v-v_\ell(2)\big)
                                      \ge b_0 .
$$
Thus $v(U_1),v(W_1)>0$ and $v(R_1)=0$.

For $\ell=2$, divide (20) by $(1+U_1+W_1)^2$.
The resulting square is 1 minus twice a function with
reduction $1+\bar R_1$, by expansion. As
$R_1$ has the same initial form as $\delta V/A$,
its reduction vanishes at $z_*=0$ by the positive
exponent of $t^{h'+e}B/A_1$ there, even after taking
leading parts. Hence $1+\bar R_1$ has constant term 1,
contrary to the [dyadic trace test](window-dyadic-norm.md#trace).

For $\ell=5$, (20) requires $1+2\bar R_1$ to be a square.
But $\bar R_1=z_*^j P_1/P_2$ with $P_1(0)P_2(0)\ne0$ and
$j>\deg P_1+\deg P_2$. In fact if $i_1,i_2$ are the least
indices in the initial polynomials of $B,A_1$ then
$j=h'+e+i_1-i_2$ and the degree sum is at most
$\deg B+\deg A_1-i_1-i_2$, with $h'+e>2m$.
A square root of $P_2(P_2+2z_*^j P_1)$ would be a polynomial
of degree less than $j$ agreeing with $P_2$ up to sign
modulo $z_*^j$, which is impossible. This proves the claim.

<a id="contact"></a>

### A bound for $Y$ at 5

At $\ell=5$ consider either of the following situations,
assuming in each $k_v<0$ and $\bar J_1\ne1$.
$$
 \begin{array}{ll}
 {\rm (i)}& w=w_H\ge\max(w_T,w_A),\\
 {\rm (ii)}& w=w_A=w_T>w_H .
 \end{array}
$$
Then
$$
                              v(Y)\ge0. \tag{22}
$$
Here $v(A)=v(u)=0$, and $v(\delta)$ equals
$\mu=\max(\nu_v,0)$ in both cases. By $\bar J_1\ne1$ and
$\varepsilon l=\varepsilon/2+J_1-1$ we have $v(l)=2k_v$.
Also
$$
 \begin{gathered}
 v(W),v(\theta)\ge2k_v,\qquad v(\chi)=2k_v+\mu-g_v,\\
 v(\beta)=-4k_v+g_v-\mu,\qquad v(\lambda)\ge g_v-\mu,\\
 v(C_*),v(B^\circ),v(B)\ge4k_v .
 \end{gathered}
$$
In this calculation $B$ is the polynomial of Section 4.
For the last line use $v(C^\circ)\ge\min(0,\nu_v)$ in
$C^\circ=u(u+E(1-A))/A$, together with
$v(d)=-4k_v+\nu_v-\mu$ and the [definitions in Section 4](#coefficient).

If $v(Y)<0$ then $v(q_*)<2k_v$, and
$v(f)=v(q_*)$ by the sum in Section 4, using also
$v(\chi\lambda)=2k_v+\mu-\nu_v$. Hence $lf=B+\chi D_*$
gives
$$
        v(lD_*)=2k_v+v(f)+g_v-\mu<4k_v+g_v-\mu .
$$
But in (10), $T_*$ and every other term of $`P_{\rm low}`$
have value at least $4k_v+g_v-\mu$, using $v(P_0)\ge6k_v$.
Since $lD_*$ has degree at most $2a<p+a$, this contradicts
(10) already modulo $t^{p+a}$. This proves (22).

### The two fixed weights are strictly ordered

Suppose $w_T\le w_H$. We saw that $w_A\le w_H$ at both
primes. At $w_H$ we have $-1/2<k_v$ since $g_v<k_v$ and
$g_v+k_v=-1$. Also $\nu_v\le0$. Thus
$$
 v_\ell(W(0))\ge2k_v>-1,\qquad
 v_\ell(C_{*,0})\ge4k_v-\nu_v>-2 .
$$
Use $v(A)=v(u)=0$ here and the coefficient of the first
nonconstant term of $u$. Both rational numbers are integral
outside 2 and 5 by Section 3. Their real bounds now imply
$$
                 W(0)=0,\qquad C_{*,0}\in\{1/5,3/10\}.
$$
By $`C_{*,0}=1/8+f_0/2`$, both $f_0$ and $[t^0]q_*$
belong to $\{3/20,7/20\}$.

At 5 we therefore have $k_v\le-1/4$ by the bound on
$`v_5(C_{*,0})`$, and $v(Y)\le-2k_v-1<0$.
By (22) we must have $\bar J_1=1$, so $\bar A$ is
nonconstant and $w_A=w_H$. Then $\nu_v=0$ by (12)
and hence $w_T=w_H$ as well. In (19) we have
$\overline{X/Y}=1$, since all terms of $X-Y$ have
nonnegative value. Reducing $K^2/Y^2$ gives
$-2z_*^{N_Y}\bar u$, which cannot be a square in
$\mathbb F_5(z_*)$ since $\bar u(0)=1$ and $-2$ is a
nonsquare. This proves $w_T>w_H$.

### Forcing a coincidence

At least one prime in $\{2,5\}$ satisfies both
$`v_\ell(C_{*,0})<0`$ and the first alternative of (21).
Indeed use 5 if its valuation is negative. Otherwise
$`C_{*,0}`$ is a positive dyadic rational less than $1/2$.
At this prime (21) gives $w_A\le w_T$. At $w_T$ we thus
have $v(u)=0$, which gives
$$
                    4k_v(w_T)\le v_\ell(C_{*,0})<0 .
$$
Since $k_v(w_T)$ is independent of $\ell$, the second
alternative of (21) now gives $w_A\le w_T$ at 5 as well.

We continue at 5. If $w_A<w_T$, take a rational weight
slightly below $w_T$ with $w>\max(w_A,w_H)$ and $k_v<0$.
Then $v(R_1)=v(\Lambda)<0$, while $v(Y)\le v(\Lambda)$.
By (19) this implies $v(X)\ge v(Y)$, so $v(U_1)\ge0$
and $v(W_1)>0$. The leading part of the square in (20)
comes from $-2R_1$ alone. After dividing by
$10^{v(\Lambda)}$ this reduces to $-2z_*^{N_Y}$ since
$\bar A=\bar u=1$. Adjoin a decimal power of half
this valuation as in the reduction convention above.
The residue field is still $\mathbb F_5$, so this is
impossible. We have proved $w_A=w_T>w_H$ at 5.

<a id="coincidence"></a>

### The coincidence at 5

Take $w=w_T$ at 5. Then $k_v<0$, $\nu_v=v(\delta)>0$,
and $\bar J_1=\bar A$ is nonconstant. By (22) and the
leading term of $Y$, $v(Y)=0$. In fact
$$
     \bar Y=1+Q_1-z_*^{N_Y},\qquad
     \operatorname{ord}_0 Q_1\ge2k',\qquad \deg Q_1\le N_X .
$$
For the degree bound use $Q_1=\bar X-\bar A$ from (19),
and for the order use $Y=1-\varepsilon q_*$.
Write $h_1=\bar A-1$ and $j=\operatorname{ord}_0 h_1\ge2k'$.
Since $v(E)>0$ and $v(u)=v(A)=0$, we have
$$
 \bar u^2=\bar A\,\overline{C^\circ},\qquad
           \deg\bar u\ge\tfrac12\deg\bar A\ge k'
                                >b_*\ge\deg\overline{C^\circ}
 \tag{23}
$$
with $b_*$ from Section 7.

Put $L_1=z_*^{N_Y}$. The last line of (19) reduces to
$$
 (\bar Y+h_1+L_1)^2-\bar A(\bar A+2L_1\bar u)\bar Y^2
                     \equiv0\pmod{z_*^{2N_X}} .
$$
Indeed $A^2 K^2$ has this order before reduction and
$\bar A(0)=1$. Write the first parenthesis as
$\bar A\bar Y+L_1-h_1(\bar Y-1)$. The square of the
correction vanishes modulo $z_*^{2N_X}$ since $4k'>N_Y$.
After cancelling $2\bar A\bar Y$ and using the formula
for $\bar Y$, we obtain
$$
 h_1 Q_1+L_1(\bar u-\bar A)+L_1\bar u Q_1
                     \equiv0\pmod{z_*^{2N_X}} .
$$
Consequently
$$
 F_1=\bar A-\bar u-h_1 Q_1/L_1
       \equiv\bar u Q_1\pmod{z_*^{N_X-\tau}}
$$
is a polynomial of degree at most $\deg\bar A$ and order
at least $2k'$, since $N_X-\tau>2k'$. Multiply this
congruence by $h_1$ and use (23) to get
$$
 h_1 F_1\equiv L_1\bar A(\bar u-\overline{C^\circ})
                   - L_1\bar u F_1\pmod{z_*^{N_X-\tau+j}} .
$$
Replacing $\bar A$ by 1 on the right and dropping the last
term costs only terms of order at least $N_Y+2k'$.
But both $N_X-\tau+j$ and $N_Y+2k'$ exceed
$\max(2h',N_Y+m)$, by $2k'>e$ and $k'>\tau$.
Thus we have the polynomial identity
$$
               h_1 F_1=L_1(\bar u-\overline{C^\circ}) .
$$
By (23) this forces
$$
           2\deg\bar A\ge N_Y+\deg\bar u
                         \ge N_Y+\tfrac12\deg\bar A ,
$$
which is impossible since $N_Y=h'+e>3h'/2$
and $\deg\bar A\le h'$. This proves (18).

<a id="numerator"></a>

## 10. The numerator of the limiting third denominator

In **both** ranges of Section 1, let $u_0=u(0)$ in the variable
$t$. Then
$$
               \boxed{\quad v_\ell(u_0)\le0\quad(\ell\ne2,5).\quad} \tag{24}
$$
This uses coprimality at the integer evaluations. It is
important here to include the small odd primes as well.

For suppose $`v_\ell(u_0)>0`$. At any nonnegative weight with
$v(A)=0$ we have $`v(u)=v_\ell(u_0)`$. Indeed $D$ and $B/u_0$
from Section 6 have constant term 1 and divide $A$ and
$A+1/(10H)$ respectively, both of Gauss valuation zero.
Thus $`w_\ell\ge0`$ would give $v(V)>0$ at $`w_\ell`$,
contrary to (12). Hence $`w_\ell<0`$ and at weight zero
$$
                    \bar A=1,\qquad \bar V=0 .
$$
Now $b_3=EGTV$ has positive valuation at every integer
evaluation in the family, so the Gauss valuation of $z$ is
at most zero. Consequently $X_3=z/(TV)$ has negative valuation.
The affine intercept $10^s(C-W)$ of
[the word identity](a1-js-rays.md#setup) has nonnegative
valuation since $A$ is integral at this weight and the length
monomials are units. Thus the
[homogeneous reduction of the sphere](a1-js-rays.md#square)
applies verbatim and would make
$$
 \Phi=(10H+1)^2+20HZ^2(1-G^{-1})+Z^2-Z^2/G^2
$$
a square over the algebraic closure of the residue field,
as a Laurent polynomial in $S$.

To see directly why this is impossible in every such
characteristic, the square root with leading sign $10H$
starts at infinity with
$$
                 10H+Z^2-Z^4/(20H).
$$
These three coefficients are nonzero since $\ell\ne2,5$.
At zero the expansion up to degree $2k'+a$ is, up to sign,
$$
       \sqrt{-1}\,\frac ZG
                    \left(\sqrt{1-G^2/Z^2}-G^2/2\right)
$$
as in the linked calculation. Formal square roots of series
with constant 1 require only division by 2. All terms below
degree $2k'+a$ have degrees odd multiples of $a$. Thus $2k'$
is an odd multiple of $a$ by the second term at infinity.
But $2k'-r'$ occurs as well, so $r'$ must be an even
multiple of $a$. This leaves the even multiple $2k'+a$
strictly between $2k'$ and $h'=2k'+r'$, where there are
no terms. Yet $-G^2/2$ gives a nonzero coefficient there.
This proves (24).

<a id="equal"></a>

## 11. The first wall has no polynomial family

Assume now that we have a family on the first wall in
Section 1. By (18), $s'=2k'$. We continue to use
(5) and (19) and write
$$
 \begin{gathered}
 L=2k',\qquad J=2k-s\ge0,\qquad d=10^{-J},\qquad
 \Lambda=10^J\varepsilon^2,\qquad J\ \text{constant},\\
 p=3a+\tau,\quad e=3a+2\tau,\quad
 L=4a+2\tau,\quad h'=L+a,\quad
 N_Y=2L,\quad N_X=2L-\tau .
 \end{gathered} \tag{25}
$$
In particular the order of $A^2K^2$ in (19) is at least
$2N_X=4L-2\tau$. From Section 4 we have
$$
      5/8\le u_0=1-d\big(1/8+(1/2-W_0)f_0\big)<1 .
$$
Its reduced numerator exceeds 1. Therefore (24) gives
a prime **2 or 5** with $`v_\ell(u_0)>0`$. We exclude both
possibilities.

### The weights

Use $w_A,w_H,w_Z,w_G$ from Section 9 at the chosen prime,
and put
$$
              w_B=\max(w_A,w_H),\qquad
              w_0=\max(w_B,w_Z).
$$
For $w\ge w_B$ we have
$$
                    v(u)=v_\ell(u_0)>0
$$
by the same two factors as in Section 10. If $w_A\ge w_H$
then (12) gives $`\nu_v\ge v_\ell(u_0)`$ at $w_A$. In
particular if $w_A\ge\max(w_H,w_Z)$, then at $w_A$
$$
             v(\delta)=2v(\varepsilon)+J+\nu_v
                         >2v(\varepsilon)\ge0 . \tag{26}
$$

The coefficients $b(0),x(0),y(0)$ taken in $S$ are integral
at 2 and 5 by the integer evaluations. In addition
$$
             y(0)\equiv-1\pmod\ell . \tag{27}
$$
Indeed (19) gives $y=(E/G)(x+1)-1-10^s l$.
Since $\deg l\le a<L$, the last term vanishes at $S=0$.
The first also vanishes if $\tau>0$ and has constant
coefficient divisible by $\ell$ if $\tau=0$, since then
$E/G$ is a fixed decimal power at least 10.

<a id="positive-two"></a>

### The prime 2

At $w_Z$ we claim $v(V)>v(P)$, where $P=10b+1$.
Write $d_g=-g_v(w_Z)>0$, using $w_G<w_Z$. Then
$v(\delta)=d_g-1$ and $v(\Lambda)=J$ there. At every weight
$$
              v(P)=\min(0,v(A)-v(\delta))
$$
since $1+10b(0)$ is a unit.

If $w_Z\ge w_H$ then $v(u)-v(A)\ge v_2(u_0)$ at $w_Z$.
This is immediate when $w_Z\ge w_A$. Otherwise move from
$w_A$ down to $w_Z$. The valuation of $u$ decreases by
at most $m(w_A-w_Z)$ and that of $A$ by at least
$L(w_A-w_Z)$, where $m<L$. Thus
$$
            v(V)-v(P)=J+v(u)-v(A)>0.
$$
If $w_Z<w_H$ then $w_A<w_H$ by (26), and
$w_H-w_Z=(1-d_g)/h'<1/h'$. Hence at $w_Z$
$$
             v(u)\ge v_2(u_0)-m(w_H-w_Z)>0,\qquad
             \nu_v=d_g-1-J<0 .
$$
This also gives the claim.

Now move a little below $w_Z$, keeping $g_v<0$ and
$v(V)>v(P)$ by continuity. Since $k_v>0$, both $10bZ$
and $G^{-1}$ have valuation strictly above $v(P)$.
The [dyadic conic test](window-dyadic-norm.md#conic)
contradicts the [norm identity for the discriminant](a1-js-rays.md#offsets).
Thus the prime must be 5.

<a id="positive-five"></a>

### The first nonconstant reduction of $Y$ at 5

We prove
$$
                       v(Y)\ge0\quad\text{at }w_0. \tag{28}
$$
At 5 use the substitution $t=10^w z_*$ from Section 9.
Write $j$ for the residue of $10^J$, so $j=0$ or 1.
For any $w>w_0$ we have
$$
 \bar A=1,\quad v(\delta)>0,\quad g_v<0,\quad
 E_*=v(\varepsilon)>0,\quad v(\Lambda)=2E_*+J .
$$
The coefficient of $t^a$ in $l=1/2+\theta-W$ is the
coefficient of $\theta$ multiplied by $1+10b(0)$, since
$W=(H-b)/10^r$. This is a unit multiplier. Thus
$$
       v(l)\le v(\theta)<v(\chi),\qquad
       \mu=v(\varepsilon l)>0
$$
where for positivity use $\varepsilon l=J_1-1+\varepsilon/2$.

If (28) fails, continuity and $Y(0)=1$ in $t$ give a
weight $w>w_0$ with $v(Y-1)=0$. Then $\bar Y$ is nonconstant,
with $\deg\bar Y<2L$ as the top term $y(0)\Lambda$ has
positive valuation. In (19) the terms through value
$\min(\mu,2E_*)$ in $K^2$ are
$$
          -2Y\varepsilon l(Y-1)+2Y\Lambda-\varepsilon^2Y^2/4 .
          \tag{29}
$$
Indeed use
$$
 \begin{aligned}
 X+\delta Y/G&=Y+\varepsilon l+\varepsilon\chi(Y-1)+\Lambda,\\
 J_1&=1+\varepsilon l-\varepsilon/2 .
 \end{aligned}
$$
In the sphere term $\varepsilon J_1^2(X/A)^2$ one can
replace $X$ by $Y$ and $J_1/A$ by 1 since
$v(X-Y)\ge\min(\mu,2E_*)$ and $v(\delta)\ge\mu$.
Also $v(\delta V)=v(\Lambda u)>2E_*$.

The reduction at the indicated value must vanish modulo
$z_*^{2N_X}$ by (19), since $\bar A=1$.
If $\mu<2E_*$ this is impossible. After removing the unit
$\bar Y$, the first term in (29) reduces up to a scalar to
a nonzero polynomial of degree at most $3L+a<2N_X$.
Otherwise write $L_1$ for the reduction of $10^{-E_*}l$
of degree at most $a$, and put $Q=(\bar Y-1)/z_*^L$,
a polynomial of degree less than $L$. Dividing by
$2\cdot10^{2E_*}\bar Y$ in the leading calculation gives
$$
              (L_1+z_*^L/8)Q
                     \equiv j-1/8\pmod{z_*^{2L-2\tau}} . \tag{30}
$$
The right side is nonzero in $\mathbb F_5$ for both $j$.
Write $L_1Q=j-1/8+z_*^L B_1$ with $\deg B_1\le a$.
Then $B_1+Q/8$ vanishes modulo $z_*^{L-2\tau}$.
Multiplying by $L_1$ gives the exact identity
$$
                         L_1B_1=-(j-1/8)/8 ,
$$
since $L-2\tau=4a>2a$. Thus $L_1,B_1$ are nonzero
constants, impossible in $L_1Q=j-1/8+z_*^L B_1$ by the
degree of $Q$. This proves (28).

<a id="above-Z"></a>

### If the maximum weight exceeds $w_Z$

Take $w=w_0>w_Z$ at 5. Then $E_*=v(\varepsilon)>0$,
$v(\delta/G)>0$, $v(\Lambda)=2E_*+J$ and
$v(\Lambda u)>2E_*$. Write $h_1=\bar J_1-1$.
By (26) there are just two possibilities.

* If $w=w_A$ then $v(\delta)>2E_*$ and $h_1=\bar A-1\ne0$.
* If $w=w_H$ then $w_A<w_H$ and $h_1=z_*^{h'}$.

In both cases (28) and (19) yield
$$
     (\bar Y+h_1)^2-(1+h_1)^2\bar Y^2
                               \equiv0\pmod{z_*^{2N_X}}.
$$
Taking the sign at zero gives $h_1(\bar Y-1)=0$ exactly
since $h'+2L<2N_X$. Hence $\bar Y=1$.

First take $w=w_A$. Set $F=Y-1+\varepsilon/2$.
Then $v(F)>0$ and $X=A+F+\Lambda+\delta-\delta/G$.
The terms in (19) through value $\min(v(F),2E_*)$
give
$$
               K^2\equiv
          2A\big((1-A)F+\Lambda-\varepsilon^2 A/8\big)
$$
up to terms of strictly larger value. Indeed
$Y^2+\varepsilon(X/A)^2$ agrees with
$1+2F+\varepsilon^2/4$ to this precision.
If $v(F)<2E_*$, reduction would make the product of $h_1$
and the leading part of $F$ vanish modulo $z_*^{2N_X}$,
again impossible by degree. Thus $v(F)\ge2E_*$.
Write $h_1=z_*^L H_1$ and
$\overline{10^{-2E_*}F}=z_*^L Q_1$, with $Q_1$ of
degree at most $L$. Using $h'+2L<2N_X$ once more gives
the polynomial identity
$$
                     H_1(Q_1+z_*^L/8)=j-1/8.
$$
This forces the coefficient of degree $L$ in $Q_1$ to be
$-1/8$. But that coefficient is $-j$ by (27), impossible.

Next take $w=w_H$. Put $F=Y-1$. In this case $\bar A=1$
and $\bar X=\bar J_1$. The terms in (19) through value
$\min(v(F),E_*)$ give
$$
         K^2\equiv
           2J_1\big((1-J_1)F+\varepsilon(1-J_1^3)/2\big)
$$
up to terms of strictly larger value. Here use
$X+\delta Y/G=J_1+F+\varepsilon/2+\Lambda+(\delta/G)F$.
As before $v(F)\ge E_*$. Now
$$
           h_1\,\overline{10^{-E_*} F}
             \equiv z_*^L(1-(1+h_1)^3)/2
                           \pmod{z_*^{2N_X}} .
$$
But the coefficient on the right at degree $L+2h'$
is $-3/2$, nonzero at 5, and
$$
                        h'+2L<L+2h'<2N_X .
$$
This also contradicts the degree on the left.

<a id="at-Z"></a>

### If the maximum weight is $w_Z$

It remains to take $w=w_0=w_Z$ at 5. Now $\varepsilon$
reduces to $z_*^L$, $\delta/G$ has positive valuation
and $v(\Lambda u)>0$. For this calculation use only
reductions, omitting bars. Thus
$$
 \begin{gathered}
       A=1-\varepsilon W,\qquad J_1=A+\varepsilon\theta,
       \qquad \theta\in\{0,z_*^a\},\qquad \theta W=0,\\
       l=1/2+\theta-W,\qquad X=Y+\varepsilon l+j\varepsilon^2 .
 \end{gathered}
$$
Indeed if $\theta\ne0$ then $w_H=w_Z$ and $w_A<w_H$
by (26). Use (28) and set
$$
             P_1=(Y-1)/\varepsilon+1/2,\qquad
             \deg P_1\le L,\qquad [z_*^L]P_1=-j
$$
by (27). In (19) take the formal square root of constant
term 1 to get
$$
         X\sqrt{1-\varepsilon(J_1/A)^2}
                       \equiv J_1 Y\pmod{z_*^{2N_X}} .
$$
The square root through the cubic term in $\varepsilon$ is
$$
 1-\varepsilon/2-\varepsilon^2(\theta+1/8)
          -\varepsilon^3(\theta^2/2+\theta/2+1/16).
$$
Here $\theta W=0$ removes the other cubic contribution.
Substitute $X,Y$ and divide through by $\varepsilon^2$.
With $c_1=j-1/8\ne0$ this gives
$$
 \begin{aligned}
 l P_1+\theta
 &\equiv c_1-z_*^L\big(j/2+(\theta+1/8)(P_1+l)+\theta^2/2\big)
                    \pmod{z_*^{2L-2\tau}} .
 \end{aligned} \tag{31}
$$
Thus $lP_1+\theta=c_1+z_*^L B_1$ with $\deg B_1\le a$.
In the remaining congruence modulo $z_*^{L-2\tau}$
multiply by $l$ to replace $lP_1$ by $c_1-\theta$.
This is an exact identity since all degrees are at most
$3a<L-2\tau$. It gives
$$
                       l\mid(\theta+1/8)(c_1-\theta).
$$
If $\theta=z_*^a$ then $l=1/2+\theta$, and neither
factor vanishes at $\theta=-1/2$, a contradiction.

If $\theta=0$ then $l$ is a nonzero constant.
Consequently $P_1=c_1/l-jz_*^L$, and (31) at degree
$L$ requires
$$
                        (8j-1)l^2-4jl-c_1=0 .
$$
For $j=0$ this requires $l^2=1/8=2$ in $\mathbb F_5$.
For $j=1$ the equation is $2l^2+l+1=0$ with discriminant 3.
Both are impossible. This excludes the final case and
proves that no first-wall family in Section 1 exists.

For arbitrary lifts, assuming [(V)](window-torus.md#scope),
the [fixed-family theorem](a1-js-rays.md#result) now gives
finiteness for $n_3\le2g$. The [derivative argument](a1-js-deep.md#result)
handles $n_3>2g$. Together they give **finiteness on the entire
first contact wall** without a cutoff.
