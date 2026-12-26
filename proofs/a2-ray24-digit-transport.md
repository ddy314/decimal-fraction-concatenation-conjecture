# Products of the three nested root bases

The two shorter root lattices at a solution have prescribed columns.
At fourth precision the two columns have a prescribed determinant,
and there are also integer quotients of products involving them.
This note gives an exact limitation on using **all these data at
once** in polynomial identities. It concerns generic contact at the
two local branches. It does not assume that the entries of each basis
are independent indeterminates.

Put
$$
 s^2=-31,\quad A=2639/4,\quad j=1860,\quad c=744/5,\quad
 d=A z^2-31,\quad Y=dk+jz^3,
 \qquad X^2=dk^2+2j z^3 k-c^2z^4 .
$$
Use the following frames over the original surface, in addition to
$z,k,X$. All fixed nonzero rational factors below are harmless for
orders. Write $J(a,b)^t=(-b,a)^t$.

* At precision two use the actual
  [Gaussian columns](a2-ray24-digit-window.md#nested-changes-of-basis)
  $a,b$ with
  $a^ta=k$, $b=(Xa+c z^2 Ja)/k$.
* At precision three use the two rows $(k,X),(p,q)$ with
  $kq-Xp=\nu z^3$ for a fixed $\nu\ne0$. Here $p$ is free.
* At precision four use rows $(B_i,L_i)$, $i=1,2$, with
  $B_1L_2-B_2L_1=\delta z^4$ for a fixed $\delta\ne0$.
  For the [fourth root lattice](a2-ray24-fourth-root.md)
  take $(B_i,L_i)=(b_i,-r_i)$ in that notation.

Consider **any polynomial** in these entries with Laurent
polynomial coefficients in $z$, over $\overline{\mathbb Q}$.
All identities between entries are imposed first. In particular
the ring includes the entries of the transition matrices in both
directions between any of the three invertible frames, their
products, and all the quotients
$$
 \frac{r k+B X}{620z^3},\quad
 \frac{r X+B Y}{H},\quad
 \frac{r^2-d B^2}{H},\qquad H=c^2 z^4/18,\quad r=-L,
$$
and their polarizations. It also includes the two Cartesian
coordinates of the fourth-precision Gaussian image. Indeed the
coordinates of $\sigma$ there are Laurent polynomials by
[the traceless Gram identity](a2-ray24-angular.md#projection-of-the-exact-solution),
up to the fixed choice of orientation. Formula (8) of the
[fourth-root calculation](a2-ray24-fourth-root.md#gaussian-image)
then applies.

## Statement and interpretation

Use $w$ for pole order on the generic real scaling, counting a factor
$z$ as one. The weights of $k,X$ are $1,2$, those of $a,b$ are
$1/2,3/2$, those of $p,q$ are $1,2$ and those of $B_i,L_i$ are
$3/2,5/2$. Thus, for example, $k/z$ and $X/z^2$ have free limiting
ratio on the conic
$y^2=A x^2+2jx-c^2$. Use a generic rotation for the Gaussian
columns, a generic second row with the specified determinant at
precision three, and a generic normalized matrix of determinant
$\delta$ at precision four. Equivalently use the order after
substituting these scaled parameters and expanding in $1/\sqrt z$.
The leading coefficients may be taken on an open subarc of the real
window.

At sign $\sigma=s,-s$ denote by $v_\sigma$ the $z$-order with
$k$ a free unit, $X=\sigma k+O(z^2)$ continued by the conic,
$a$ generic subject to $a^ta=k$, $p$ generic integral, and
$$
        L_i=\rho_\sigma B_i+z^4 e_i,\qquad
        \rho_\sigma^2=d,\quad \rho_\sigma(0)=\sigma,\qquad
        B_1 e_2-B_2 e_1=\delta .
$$
All parameters other than those constrained by the displayed
equations are free. The generic substitutions are faithful, since
on the open set $zkB_1\ne0$ the conic, a multiplicative Gaussian
parameter, the additive parameter $p$ and three matrix entries
give a chart. The three orders are additive on products.

For a nonzero function $F$, let $m$ be its degree in the fourth
matrix after using $B_1 L_2=B_2 L_1+\delta z^4$ to remove every
monomial divisible by $B_1 L_2$. Equivalently this is the smallest
degree giving the same class. The leading homogeneous part in
these entries does not vanish identically on rank-one matrices,
by division by the determinant.

**Theorem.** With these conventions
$$
       \boxed{\qquad v_+(F)+v_-(F)\le 2w(F)-m.\qquad}          \tag{1}
$$
If both orders are at least $w(F)$, then $F$ is a constant times
a power of $z$. If the real weights of the two rows at precision
four are shifted by $-\tau,+\tau$, respectively, with
$0\le\tau\le1/2$, the bound becomes
$$
                  v_+(F)+v_-(F)\le 2w_\tau(F)-(1-2\tau)m .    \tag{2}
$$
The same equality classification holds for $\tau<1/2$.
The loss of $m$ in (1) is sharp. For example
$(B_1X-L_1 k)^m$ has real weight $7m/2$ and order $3m$ at both
signs.

In particular, for any residual fourth-matrix degree, a uniform
polynomial estimate by these divisibilities and the full real
sizes loses at least half a power of $z$ per degree in the balanced
case. The [general contact inequality](a2-ray24-variable-columns.md)
for independent columns gives a non-strict inequality at these
weights. Here we also impose the Gaussian identities, the actual
row at precision three and the determinant at precision four.
Constants and powers of $z$ are the only surviving balanced tests.

## The sharp calculation for a single fourth row

First omit the other frames and take a polynomial homogeneous
of degree $m$ in one row $(B,L_0)$. Temporarily give this row
weights $0,1$. Let $w_0=w-3m/2$. Reduce powers of $X$ by the
conic. Then $w_0$ is the largest remaining monomial weight, since
the limiting quadratic is irreducible. It is an integer. Multiplying
the function by $z^{-w_0}$ gives a polynomial in
$$
       T=s/z,\quad x=k/z,\quad y=X/z^2,\quad B,\quad L=L_0/z .
$$
Write $d_0=T^2+A$, so $y^2=d_0x^2+2jx-c^2$. Introduce
$$
 V=yB-xL,\qquad W=yL-(d_0 x+j)B,\qquad
 D=L^2-d_0B^2,\qquad G=d_0 V-j L .                           \tag{3}
$$
These are exact polynomials in the normalized variables. The two
local expansions, now at $T=\infty$, have pole bounds
$$
\begin{array}{c|rrrrrrrrr}
 &T&x&y&B&L&V&W&D&G\\ \hline
 \text{pole}&1&1&2&0&1&-1&-1&-2&0\\
 \text{row degree}&0&0&0&1&1&1&1&2&1
\end{array}                                                    \tag{4}
$$
Indeed $L/B=\rho_\sigma/z+O(z^3)$,
$X=\rho_\sigma k+jz^3/\rho_\sigma+O(z^4)$, and
$BG=LW-yD$. The variables $V,W$ give exactly the two linear
quotients above after fixed rescaling by $z$, while $D$ gives
the quadratic quotient after rescaling by $z^2$.

We claim that **the actual maximum pole at the two signs can be
attained as a polynomial weight using (4)**. The following
verification includes the cancellation of products of arbitrarily
large degree. Let $r$ denote the leading value $\pm T$ of
$\rho_\sigma/z$, using the same letters for leading forms.
They satisfy
$$
 \begin{gathered}
 r^2=T^2,\qquad y=rx,\qquad L=rB,\qquad r V=jB,\\
 x^2 D=2xBW+c^2B^2,\qquad BG=LW-yD .                         \tag{5}
 \end{gathered}
$$
Here the fifth relation follows from the exact identity
$x^2D=V^2+2xBW+c^2B^2$. After inverting $xTB$, (5) gives
**all** the leading relations. In fact $T,x,B$ are free and
the term of $D$ at order two is free by the choice of $e$.
The equations determine $y,L,V,W,G$ uniquely at either sign.
Thus the ideal of simultaneous relations is obtained by adjoining
$i x T B-1$ and eliminating $i,r$.

For clarity, the next table gives generators for this elimination
ideal on the left and the exact value of each generator on (3)
on the right. Put $b_0=c^2$ in the table.
$$
\begin{array}{r|l}
 LW-yD-BG &0\\
 VG-j(BW-xD)& W^2+b_0D\\
 yW+xG+b_0L&-jV\\
 jB^2-LV &-BW+xD\\
 yB-xL&V\\
 jxB-yV&xW+b_0B\\
 y^2D+2yBG+b_0L^2&-jLV+VG\\
 xyD+2xBG+b_0BL&-jBV-VW\\
 x^2D-2xBW-b_0B^2&V^2\\
 T^2V-jL&G-A V\\
 jx^2L-y^2V&-x^2G-2jxV+b_0 V\\
 T^2W^2+b_0T^2D-G^2&-j^2D-A(W^2+b_0D)\\
 T^2xW+b_0T^2B+yG&-jW-j^2B-A(xW+b_0B)\\
 T^2x^2-y^2&-A x^2-2jx+b_0
\end{array}                                                     \tag{6}
$$
The [checker](../checks/ray24/digit_agent_transport.py)
uses lexicographic elimination over $\mathbb Q$ in the order
$i,r,T,x,y,B,L,V,W,D,G$. It verifies both ideal inclusions,
all right-hand entries by polynomial substitution, and the strict
weight drop in every row. Extension to the algebraic closure
preserves the computation.

If the top weight cancels at both signs it belongs to the ideal
on the left of (6). Express it using these generators, taking the
bihomogeneous components for pole weight and row degree. Replacing
the generators by their right sides lowers the top weight strictly.
The weight is bounded below by $-m$ at fixed row degree $m$ by
(4), so this process terminates. For a nonzero class the last
top weight is its actual maximum pole. We have proved
$$
    \min(v_+,v_-)\le w_0+m=w-m/2.
$$
Apply this to the product of the input and its transform under
$(X,L_0)\mapsto(-X,-L_0)$. This exchanges the two branch orders
and preserves real weight. The resulting bound is (1) for one row.

## Keeping the determinant and the lower frames

For two fourth rows $f,g$ replace them by
$$
                   f+\lambda g,\qquad t f+(1+t\lambda)g
$$
with constant parameters. This preserves the determinant and
the generic local conditions. The coefficient of $\lambda^m$
is the top homogeneous part restricted to $(g,tg)$, nonzero
for generic $t$ by the rank-one test. Thus it retains a single
free row. Extracting a coefficient cannot lower a local order
or raise the real weight. This follows also by evaluating at
enough distinct constant parameters and interpolating.

For the third frame use the global parameter
$$
  (p,q)=\frac{\nu}{c^2 z}(X,dk+2j z^3)+\lambda(k,X).          \tag{7}
$$
The determinant is $\nu z^3$. A constant translation in $\lambda$
preserves both local charts and the real weights. The top
coefficient in $\lambda$ is obtained by such translation and
interpolation, so its local orders can only increase and its real
weight can only decrease. It is independent of this frame and has
only Laurent powers of $z$ in its coefficients.

For the Gaussian frame put $g=a_1+i a_2$, $g'=a_1-i a_2$,
$h=b_1+i b_2$, $h'=b_1-i b_2$, now with $i^2=-1$. Then
$$
 gg'=k,\qquad hg'=X+i c z^2,\qquad gh'=X-i c z^2,\qquad
 hh'=dk+2j z^3 .
$$
Extract any nonzero component for the action
$(g,h,g',h')\mapsto(tg,th,t^{-1}g',t^{-1}h')$. Again this is
interpolation by constants, preserving the bounds. Multiply by
its complex conjugate acting on the coefficients in Cartesian
coordinates. The two local orders add and are equal on the product
because conjugation interchanges the signs. The two torus degrees
cancel, so the four identities remove all Gaussian entries. The
remaining single fourth row has degree $2m$. Applying the one-row
result proves (1) for the original function.

For (2), use the real scaling with row multipliers
$z^{-\tau},z^\tau$. In determinant normal form the torus components
of opposite row degrees $i_1-i_2$ remain separate on the real
limiting variety. Hence their leading terms cannot cancel each
other. Their weights shift by $\tau(i_2-i_1)$ and
$|i_2-i_1|\le m$, giving $w_\tau\ge w-m\tau$.

## Removing all balanced cases

If $\tau<1/2$ and both orders reach $w_\tau$, (2) gives $m=0$.
We record a sharper fact about the Gaussian frame by itself.
For a nonzero torus component of degree $n$, with the third and
fourth frames absent,
$$
                  \min(v_+,v_-)\le w-|n|/2.                  \tag{8}
$$
By conjugation take $n\ge0$. The four Gaussian identities show the
component is $g^n H/k^n$, where $H$ is a Laurent polynomial on the
original surface. It vanishes to order at least $n$ on the divisor
$k=0$, $X=-i c z^2$, since $H$ is a combination of products of
$n$ entries from $k,X+i c z^2$. At the two decimal branches $g,k$
are units. Divide $H$ by $z^{\min(v_+,v_-)}$ to make it regular on
both branches. The result $H_1$ is polynomial. Indeed in normal
form $P+XQ$ the two signs have leading values $P\pm skQ$,
so no negative power of $z$ can survive.

We show that the weight of $H_1$ is at least $n$. Substitute
$k=z^2 t$, $X=z^2 y$, obtaining
$$
               y^2=(A z^2-31)t^2+2j z t-c^2 .
$$
Write the first nonzero term as $z^l H_l(t,y)$, reducing to
degree at most one in $y$. On the smooth conic at $z=0$ this
coefficient still vanishes to order at least $n$ at $t=0,y=-ic$.
Indeed expand $y$ in $t$ starting at $-ic$. Its coefficients are
regular in $z$ since $-2ic$ is a unit. The first $n$ coefficients
of the substitution in $H_1$ vanish identically in $z$, and
taking the first $z$-term preserves their vanishing.

If $W=w(H_1)$, a monomial $k^a z^b X^e$ contributing at $l$ has
$2a+b+2e=l$ and $a+b+2e\le W$. Thus $t^{\max(0,l-W)}$ divides
$H_l$. Its nonzero norm under $y\mapsto-y$ has degree at most
$l$ in $t$. At $t=0$ it has order at least
$n+\max(0,l-W)$ by the two signs. Consequently $W\ge n$.
Since $w(g^n/k^n)=-n/2$, this proves (8).

Finally suppose a balanced class without fourth rows has positive
degree in the parameter (7). Translate and take a finite difference
of order one less than that degree. This gives a nonzero affine
function $P\lambda+Q$ still satisfying the balanced inequalities.
The coefficient $P$ is balanced too, by another difference.
By (8) all its nonzero torus components have degree zero. On the
base a balanced Laurent polynomial is a constant times $z^w$ by
the same two-sign argument used for $H_1$. Dividing by $P$ and
projecting onto Gaussian degree zero gives $\lambda+Q_0$ of real
weight at most zero, integral at both branches. But (7) gives
$$
                 \lambda=-\nu\sigma/(c^2 z)+O(1)
$$
there. Thus $z Q_0$ is a base polynomial of weight at most one
whose constant terms at the two signs would have to be opposite
nonzero constants. A linear combination of $1,k,z$ cannot have
this property. This excludes positive degree in (7) and finishes
the classification.

The result controls identities with fixed coefficients and generic
error parameters. In particular it does not bound an additional
congruence holding at one particular basis, nor does it constrain
an auxiliary polynomial whose coefficients use the changing digits
of a chosen root. These distinctions matter for the outstanding
[simple specialization factor](a2-ray24-digit-plane.md).
