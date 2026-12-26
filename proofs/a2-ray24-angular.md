# Linear relations on the two Gaussian coordinates

Use $z=10^E$, $l=\log z>4600000$. The following result assumes the
[three-order comparison](a2-ray24-layers.md) from the spectral height
preprint. It is uniform in the representation as a sum of two squares.

**Theorem.** For integers $m,n$ with $m^2+n^2=816z^2-31$,
$(p,q)\in\mathbb Z^2\setminus\{0\}$ and $g$ a positive divisor of $z$,
$$
      \frac zg \mid pm+qn\quad\Longrightarrow\quad
         \boxed{\max(|p|,|q|)^{15} g^8>z.}                     \tag{1}
$$
In particular the minimum for the full modulus exceeds $z^{1/15}$.
The allowance for a divisor $g$ will matter when two factors share
the required divisibility.

An [unconditional effective variant](a2-ray24-angular-effective.md)
uses two $5$-adic logarithms and gives growth of order
$\log z/(\log\log z)^2$ for $g\sqrt{p^2+q^2}$.

## A Pell equation with small coefficients

Suppose (1) fails. Set $\delta=\log\max(|p|,|q|)/l$ and
$\gamma=\log g/l$. Then $15\delta+8\gamma\le1$, so
$\eta=\delta+\gamma\le1/8$. Write
$$
   g(pm+qn)=cz,\quad D=g^2(p^2+q^2),\quad Q=g(qm-pn),
   \quad A=816D-c^2,\quad B=31D .
$$
Then
$$
 Q^2=A z^2-B,\quad 0<A\le 1632 z^{2\eta},
 \quad 1\le B\le62 z^{2\eta}.                               \tag{2}
$$
Put $r=\sqrt A$, $t=(Q+rz)/(Q-rz)$ and $x^{12}=t$. Here
$t\ne0,1,\infty$. Use $\mathcal E=\mathbb Q(r,\mu_{12},x)$,
Galois of degree at most 96 since conjugating $r$ replaces $t$ by
its reciprocal. It is totally imaginary. Use the valuation and
local degree conventions of the [sixth-root argument](a2-ray24-kummer.md).

Let $2\beta$ be the log of the part of $B$ supported at 2 and 5.
In particular $\gamma l\le\beta\le\eta l+5/2$.
At $v\mid10$ above $P$, both $Q\pm rz$ have valuation $\nu_v(B)/2$.
Indeed their product is $-B$ whereas the valuation of their difference
is at least $\nu_v(z)>\nu_v(B)/2$, since $\log 2/\log 10>1/4$.
The projective coordinates of $t$ are algebraic integers, of modulus
at most $82z^{1+\eta}$ at every embedding. Subtracting their common
valuation at the places over 10 gives
$$
             h(x)\le ((1+\eta)l+5-\beta)/12.                  \tag{3}
$$
Choose $\zeta_v\in\mu_{12}$ maximizing $\nu_v(x-\zeta_v)$ at those
places and put $w_v=(\nu_v(x-\zeta_v)-3\log P)_+$, with zero weights
elsewhere. Factoring $x^{12}-1$ as in [(11)](a2-ray24-kummer.md)
gives
$$
 W=\sum n_v w_v\ \ge\ l-\beta-\log 12-3\log10
     \ >\ l-\beta-11 .                                       \tag{4}
$$
In particular $h(x)+10<W/2$.

## Accounting for ramification

Consider a prime $P\ge13$. If $t$ is a unit, adjoining the twelfth
root adds no ramification locally, by Hensel lifting after unramified
extension. Only the square root of $A$ can contribute. This gives
type A in the [comparison](a2-ray24-layers.md), costing
$D_A\le\log A$. If $t$ is not a unit then the two terms $Q,rz$ must
have equal valuations. Thus $\nu_v(A)/\log P$ is even, so $r$ is
unramified. The numerator and denominator have different valuations
and $P\mid B$. This gives type B since the nonzero valuation of $t$
is an integer multiple of $\log P$ and adjoining $x$ has ramification
index at most 12. Therefore $D_B\le\log B-2\beta$.

Use $R_i,R,J$ from that comparison. Write
$$
 T=R/12,\qquad m_0=J-\log2-T,\qquad
 c_A=T/2+R_2/2+R_3,\qquad c_B=11R_2/12+R_3 .
$$
Substituting (2)–(4) into (2) of the comparison gives
$$
  m_0 l\le 2(c_A+c_B)\eta l+(m_0-2c_B)\beta+10100
      \le 2(c_A+c_B)\delta l+(2c_A+m_0)\gamma l+10100.
$$
Here $m_0<2c_B$. On the triangle $15\delta+8\gamma\le1$ the
difference $m_0-2(c_A+c_B)\delta-(2c_A+m_0)\gamma$ exceeds $.019$
at all three vertices. This is impossible for the stated $l$.
The [rational checks](../checks/ray24/angular.py) verify the margins.

## Projection of the exact solution

Return to [Gaussian descent](a2-ray24.md#a2-g25). Write $g=a+ib$,
$k=a^2+b^2$, $u=a^2-b^2$, $v=2ab$, $C=744z^2/5$, $h=25z/2$.
In the orientation
$$
         (m+in)(u+iv)=C-hk+iX
$$
we have $km\equiv s v$, $kn\equiv s u$ modulo $z/2$.
Indeed $k^2m=(C-hk)u+Xv$, $k^2n=Xu-(C-hk)v$ and
$X\equiv sk\pmod{z/2}$. Both $s,k$ are units. In particular
$$
     pu+qv\equiv0\pmod{z/2}
     \quad\Longrightarrow\quad \max(|p|,|q|)>(z/2^8)^{1/15}       \tag{5}
$$
for nonzero $(p,q)$, by applying (1) to $(q,p)$ with $g=2$.
The factor two is needed in this argument because $h=25z/2$.

Here is the link with the [intersection matrices](a2-ray24-intersection.md).
Use the two actual Gaussian pairs as rows before passing to a basis
of the quadratic congruence. In these coordinates let $A_0=(a,b)^t$,
$J_0 A_0=(-b,a)^t$, $B_0=(XA_0+C J_0 A_0)/k$ and put
$$
 U_0=A_0 A_0^t,\quad W_0=4(B_0B_0^t+31U_0)/z^2,\quad
 T_0=W_0-2639U_0 .
$$
Expanding the defining quadratic of the ray gives
$$
 \operatorname{tr}T_0=14880z,\qquad
 ((T_0)_{11}-(T_0)_{22},\ 2(T_0)_{12})
                =8(744/5)(-m,n).
$$
Thus the trace is prescribed, and (1) controls new congruences on
the traceless coordinates after removing the displayed constant.
Equation (5) controls the traceless coordinates of $U_0$ too.
For a single solution the coordinates $U_0,W_0$ and $U,W$ differ
by simultaneous rational congruence. To see this, $40(A_0,B_0)$
is an integral combination of the chosen basis of $\mathcal H$.
The coefficient matrix has determinant $40^2(744/5)$, and bounded
entries at the exact centre by Cramer's rule and the two basis
bounds. Its inverse also has bounded entries and denominators.
The result leaves open congruences involving both traceless pairs
or the trace $k$ of $U_0$.
