# A1. Tests for the polynomial families on the JS boundaries

<a id="result"></a>

## 1. Two strict inequalities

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
On the **first wall**,
$$
                 \boxed{s'<2k'\ \Longrightarrow\ n'<2p.} \tag{2}
$$
Thus the end $n_3=2g-O(1)$ cannot occur together with
$2k-s\to\infty$ there. These tests of polynomial identities are
unconditional. Applying them to all lifts outside a finite set
uses [(V)](window-torus.md#scope) through the fixed-family theorem.
For instance, the finite number of families and (2) show that on
the stated wall, outside a finite set, either $2k-s$ is bounded or
$2g-n_3\ge\epsilon g$ for some absolute $\epsilon>0$.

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
$[z^j]\,(H_1 C_1^2)\ne0$, the square term at degree $j$ must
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

## 9. A square at the other end of the wall

On the first wall suppose $s'<2k'$ and $W(0)>0$ in the
reciprocal variable $t$. Then
$$
                         \boxed{2c\le a.} \tag{18}
$$
Thus under (V) on this wall with $n_3\le2g$ a sequence
satisfying $2k-s\to\infty$ and $\liminf w/10^r>0$
must have $2(2g-n_3)\le r+O(1)$, by the fixed list.

### A prime and a weight

Here $u(0)=1$, $c>0$ and $W(0)\le1/2$ by Sections 3 and 4.
As $W=Z^2(1-A)$, Section 3 gives a prime $\ell\in\{2,5\}$
such that $`v_\ell(W(0))\le-1`$. Write $G=G_0t^{-p}$,
$Z=Z_0t^{-k'}$ and put
$$
 w_G=v_\ell(G_0)/p,\qquad w_Z=v_\ell(Z_0)/k',
 \qquad w_A=w_\ell\quad\text{from Section 6}.
$$
We have
$$
               w_G<w_Z,\qquad
               w_A\ge w_Z+1/(2k'). \tag{19}
$$
Indeed at the positive real argument with $G=1$, the
[discriminant inequality](a1-js-rays.md#offsets) forces
$Z>1$ since $b,V>0$. The coefficients $G_0,Z_0$ are
decimal powers, giving the first comparison. For the
second use the term of degree $2k'$ of $A$.

Give $t$ weight $w$ and denote the resulting Gauss valuation
by $v$. Within this argument use lower-case letters with
subscript $v$ for the values of the length powers,
$$
 g_v=p(w_G-w),\qquad k_v=k'(w_Z-w),\qquad
 \nu_v=v(E),\qquad r_v=g_v-k_v .
$$
At $w=w_A$ we have $g_v<k_v\le-1/2$. Thus $v(10H)<0$,
since $H=GZ$. In the factorization of Section 6, $B$ has
constant 1 and divides $A+1/(10H)$ by (3). Hence $v(B)=0$
at $w_A$ by multiplicativity and the constant terms. Since
$u=DB$ this gives $v(u)=0$ there. Now (12) gives
$\nu_v=-v(V)\ge0$ there, so $\nu_v>g_v$ for all $w\le w_A$
by $e\ge p$.

For $w<w_A$ we have
$$
 v(V)<v(A)\le-2k_v-1 .
$$
The first inequality holds since $V/A=t^e B/(E_0 A_1)$
has valuation at most zero at $w_A$ and all slopes of
this valuation as a function of $w$ are at least
$e-\deg A_1\ge e-m>0$. For the second use (19) and the
exponents of $A$ that can give the least weight below $w_A$.

Set $P=10b+1$, $\gamma=G^2 V$ and $`\lambda_* = v_\ell(2)`$.
There is a unique weight $w<w_A$ with
$$
                        v(P\gamma)=\lambda_* . \tag{20}
$$
Indeed $P\gamma$ is a polynomial in $S=1/t$ of order
$c>0$ and its valuation at $w_A$ is negative. Here $v(P)\le0$
since the constant of $b$ in $S$ is integral at $\ell$
by evaluation. In the rest of the proof use the weight (20)
and put $b_v=v(b)$, $P_v=v(P)=\min(0,1+b_v)$. We have
$$
 b_v\le r_v-1,\qquad
 \lambda_*< P_v+2r_v-1,\qquad
 g_v+P_v>\lambda_* . \tag{21}
$$
The first two follow from the bounds on $v(A),v(V)$.
In particular $r_v>0$, so $g_v>0$ by (19), and
$k_v>(k'/p)g_v\ge2g_v/3$. This gives the last inequality.

### The degree of the initial polynomial

Take initial polynomials in the **growing** variable $S$,
substituting $S=\sigma^{-1}z_*$ with $`v_\ell(\sigma)=w`$
and scaling each polynomial to valuation zero before
reduction. Use a bar for these polynomials up to a nonzero
constant. We claim
$$
        \operatorname{ord}_0\overline{P\gamma}\ge c,\qquad
        \deg\overline{P\gamma}\le a . \tag{22}
$$
The order is immediate. For the degree, $v(V)<v(A)<0$
implies that $u$ dominates $E(1-A)$ in
$A C^\circ=u(u+E(1-A))$. In $t$, the smallest index of
a least-weight term of $A$ is at least $2k'$. Hence that
of $u$ is at least $k'$ by this identity and polynomiality
of $C^\circ$. In $S$ this means
$\deg\bar\gamma\le2p-e-k'=a-\tau$. Also $\deg\bar b\le a$
as $b=H A$. This proves (22) if $b_v>-1$.

Suppose $b_v\le-1$. In fact $\deg\bar b<a$. Otherwise
the term of degree $a$ in $b$ gives
$`b_v=r_v+v_\ell(W(0))`$. At $w_A$ one has
$`\nu_v-g_v\ge-g_v>-k_v\ge-v_\ell(W(0))/2`$.
This lower bound on $\nu_v-g_v$ persists at (20) since
$e\ge p$. On the other hand $v(C^\circ)\le0$ by the
constant term 1 in $t$. The same dominance as above gives
$2v(u)\le v(A)=b_v-g_v-k_v$, and hence
$$
 \frac{r_v-b_v}2<\nu_v-g_v
    \le\frac{r_v+b_v}2+P_v-\lambda_* ,
$$
impossible for $b_v\le-1$. Thus $\deg\overline{b\gamma}<2a$.

For the remaining degrees use (10). The Laurent polynomial
$$
  \frac{T_*}{\chi}
       =(G^2/E-\gamma)\big(3/2+5w_{\rm block}-W\big),
       \qquad w_{\rm block}=H-b ,
$$
has no terms of degrees 1 through $a-1$ in $S$ since
$`P_{\rm low}`$ has degree at most $p$ in $t$. The identity
uses $`W=(Z/G)w_{\rm block}`$ in (5). The same gap holds for
$$
              -(Z/G)b\gamma-(3/2-5b)\gamma ,
$$
since the other terms have degrees at least $a$, using
$p-\tau\ge3a$. The first summand has valuation
$\lambda_*-1-r_v<0$, the second at least zero by
$b_v\le-1$ and (20), for either choice of $\ell$.
Consequently $\overline{b\gamma}$ has no degrees from $a+1$
through $2a-1$, as $Z/G$ has degree $-a$ in $S$. This
proves (22).

### A square from the word

Use the three numerator blocks $x,y,z$ of Section 4, and put
$$
    L=10EGZ,\qquad \Psi=1+Lx/y,\qquad A_*=\frac{Ex}{by}.
$$
We have $v(A_*)>0$ and $v(\Psi-1)>0$. Indeed $v(y)\le0$
as its constant term in $S$ is a unit at $\ell$ by
coprimality with $b_2$. On this wall the affine equation is
$$
    \frac E G x-y = 1-E/G+E+10(EG/Z)(1/2-W).
$$
Since $v(W)=b_v-r_v$ and $\nu_v>g_v>0$, this gives
$$
 v(A_*)\ge\min(g_v-b_v,1+g_v+\nu_v)>0 .
$$
For $\Psi-1=10b ZG A_*$ use the same bound, (21)
and $b_v\ge P_v-1$.

Now eliminate $\rho$ from the [word and sphere](a1-js-rays.md#setup)
with $X_3/y$ as the unknown. The resulting quadratic has
discriminant
$$
 4(P+V)^2\big(\Psi^2-G^2P(P+2V)(1+A_*^2)\big).
$$
Thus for some rational function $R_*$,
$$
 R_*^2=1-U_*,\qquad
 U_*=(2P\gamma+G^2P^2)(1+A_*^2)/\Psi^2 .
$$
By (20) and (21), $v(U_*)=2\lambda_*$ and
$\overline{U_*/4}$ equals the reduction of $P\gamma/2$.
Write $D_*$ for this nonzero polynomial, using the substitution
of (22) without any further scaling.

At $\ell=5$, $1-D_*$ is a square in the residue field, hence
the square of a polynomial. Choose the square root with
constant term 1. Its difference from 1 has order at least
$c$, so $\deg D_*\ge2c$.
At $\ell=2$, $v(R_*-1)\ge1$ since otherwise
$(R_*-1)^2+2(R_*-1)$ would have valuation less than 2.
Consequently the reduction $F_*$ of $(R_*-1)/2$ satisfies
$F_*^2+F_*=D_*$. It too must be a polynomial, since a finite
pole would persist in the sum. Add 1 if necessary to make
its constant term zero. Its order is at least $c$, so again
$\deg D_*\ge2c$. This proves (18) by (22).
