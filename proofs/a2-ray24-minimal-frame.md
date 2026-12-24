# Minimal dimension and uniqueness of the six forms

Use the surface and [filtrations](a2-ray24-three-forms.md)
$$
 R=\mathbb Q[z,k,X]/(X^2-F),\quad
 F=(Az^2-31)k^2+bz^3k-c^2z^4,\qquad
 A=2639/4,\quad b=3720,\quad c=744/5 .
$$
For a finite-dimensional rational subspace $U\subset R$, let $W(U)$
be the minimum total weight of a constant basis for weights $(1,1,2)$.
Let $V(U)$ be the maximum total $z$-order of a constant basis on
the formal branch $X=sk+O(z^2)$ with $s^2=-31$ and $k$ free.
Extend the constants to the algebraic closure before taking ranks.
The two signs give the same total by rationality. Set $D(U)=V(U)-W(U)$.

**Theorem.** If $D(U)>0$ then $\dim U\ge6$. At dimension six
one necessarily has $D(U)=1$ and, for some integer $j\ge0$,
$$
 U=z^j\operatorname{span}_{\mathbb Q}
    \{ k,X,z^2k,z^3,z^2 X,z^4(2639k+14880z)\}.              \tag{1}
$$
Conversely all spaces (1) have this gain. The degrees in every
variable are unrestricted. The assertion classifies fixed function
spaces, without ruling out exceptional evaluations at integer points.

## Projection at the top fibre degree

Give $k,X$ fibre degree one and $z$ fibre degree zero. Always use
the representative of degree at most one in $X$. Let $m\ge1$ be
the largest fibre degree in $U$. Write its highest layer as
$$
             P(z)k^m+Q(z)k^{m-1}X .
$$
Project to $H=P(t)+YQ(t)$ on the fixed conic
$$
             Y^2=d(t)=At^2-31,\qquad
             \partial=Y\partial_t+At\partial_Y .
$$
Write $U_0$ for the kernel and $r$ for the dimension of the image.
Degree on the conic means $\max(\deg P,1+\deg Q)$. It is additive
on rational products since $A$ is nonsquare. Equivalently this
is the pole order at either point at infinity for rational functions
regular on the affine conic.

The projected degree of a row is at most its weight minus $m$.
At $t=0,Y=s$ the projected order is at least the original branch
order. In fact the coefficient of $k^m$ in the Laurent expansion
at $k=\infty$ is $P(z)+\sqrt{d(z)}Q(z)$ with the appropriate sign.
This expansion can be taken coefficientwise in the $z$-series,
since $X/k$ is a unit power series in $z,1/k$.

For a rational basis of the image take the column $H$ of its
entries. The Wronskian $J=\det(H,\partial H,\ldots,\partial^{r-1}H)$
is nonzero. The constants of the derivation after extension of
constants are just the constant field, as the conic is geometrically
integral and the derivation nonzero. The Wronskian criterion follows
also by dividing by one function, expanding along the constant row
and inducting on the derivatives of the remaining ratios.
The derivation preserves the degree bound and loses at most one
order at either branch. Thus the degree of $J$ is at most the
minimum total degree in the image. Its order at each sign is at
least the maximum total order in the image minus $\binom r2$.
These estimates may use different bases since the determinant only
changes by a constant. The order at both signs implies divisibility
by that power of $t$ in the conic ring.

Using the induced filtrations on the kernel and quotient now gives
$$
        D(U)\le D(U_0)+\binom r2-mr.                          \tag{2}
$$
Indeed the two sums on a filtered space are additive for the
induced filtrations. Projection can only raise quotient orders
and lower quotient weights by at least $m$ per coordinate.

In particular, if no proper rational subspace has positive gain,
then $r\ge2m+2$. For $m\le1$ the
[optimal chain theorem](a2-ray24-optimal-chains.md) proves the
claimed bound and classification. For dimensions through five a
minimal positive subspace would therefore be impossible. At
dimension six the sole case left is $m=2,r=6$, with $U_0=0$.

## The next two coefficients on the same conic

Assume this last case with $V=V(U)>W=W(U)$. Use $x=1/k$ and write
$$
 x^2 f=P(z)+Y Q(z)+x(P_1(z)+YQ_0(z))+x^2P_0(z),\qquad Y=xX.
$$
Change the parameter by
$$
 t=z\sqrt{1+(b/A)zx-(c^2/A)z^2x^2},\qquad
 z=t-g t^2 x+h t^3 x^2+O(x^3),
 \quad g=b/(2A),\quad h=(5g^2+c^2/A)/2 .
$$
The square root starts at one. Now $Y^2=d(t)$ exactly. Let $H,L_1,L_2$
be the first three coefficients in the new $x$ expansion of $x^2 f$,
again used as columns for a rational basis. On each row of weight
$w$ and order $v$ these coefficients have degrees at most
$w-2,w-1,w$, respectively, and all have order at least $v$.
Indeed changing variables preserves divisibility by the parameter
in the two-variable series, and each additional power of $x$ in a
substituted monomial in $z$ adds one to its degree in $t$.

We claim
$$
      L_i=\sum_{j=0}^i t^j a_{ij}(t,Y)\partial^j H,
      \qquad \deg a_{ij}\le i-j,\qquad i=1,2,                \tag{3}
$$
with rational polynomials on the conic. To prove it, put
$R_0=J/t^{V-15}$ for the six-row Wronskian above. Then
$$
                0\ne R_0\in\mathbb Q[t,Y]/(Y^2-d),\qquad
                \deg R_0\le 3-D(U)\le2 .
$$
Expand $L_i$ in the six columns $\partial^jH$ over the conic
function field. For the greatest index $j$ with nonzero coefficient
$u$, put $a=6-j$. Replace the last $a$ columns of the Wronskian
by $L_i,\partial L_i,\ldots,\partial^{a-1}L_i$. By triangularity
the new determinant is $u^aJ$. Its degree is at most $W-12+ia$
and its orders are at least $V-15+ja$. Thus
$$
      R_0(u/t^j)^a\text{ is regular on the affine conic, of degree }
                  \le 3-D(U)+(i-j)a.                         \tag{4}
$$
If $j>i$ this is negative, since $(j-i)(6-j)\ge3$. Otherwise
$a\ge4$. The conic has no rational point. In homogeneous
coordinates $4Y^2=2639t^2-124T^2$, reduction modulo 13 forces
$13\mid Y,T$ since $-31$ is nonsquare there, and then $13\mid t$.
A rational polynomial of degree at most two has at most four
geometric zeros counting multiplicity, by intersection with the
conic. A pole of $u/t^j$ at a finite point would require at least
four zeros there and at every conjugate, impossible. Hence $u/t^j$
is a polynomial on the smooth affine conic. From (4) its degree
is at most $i-j$. Subtracting $u\partial^j H$ preserves both
row bounds, so descent on $j$ proves (3), including the zero case.

## There are at most two possible starting orders for unequal contacts

Primes on $P,Q$ below denote polynomial derivatives in $t$.
Formula (3) gives
$$
      L_1=(a_0+a_1t+a_2Y)H+\lambda t\partial H
$$
for rational constants. Comparing the coefficient of $Y$ with
the substitution defining $L_1$ gives
$$
 Q_0=(a_0+a_1 t)Q+a_2 P+\lambda tP'+g t^2 Q'.              \tag{5}
$$
Set $l=\min(\operatorname{ord}P,\operatorname{ord}Q)$.
All coefficients in $f$ have order at least $l$. In fact
$H$ has at least that order at both points over zero, so (3)
gives the same for $L_1,L_2$. Undo the substitution, which
preserves these orders for the first three coefficients.
Consequently $l$ is precisely the minimum of the two orders
of $f$. This last assertion follows also by evaluating the first
nonzero normal-form coefficient on both lines $X=\pm sk$.

The odd part (coefficient of $Y$) of $L_2$ from substitution is
$$
           -g t^2 Q_0'+h t^3 Q'+(g^2/2)t^4 Q'' .
$$
Compare this with its odd part in (3), after using (5). This
gives a **nonzero** rational linear differential equation on
$P,Q$. Indeed the coefficient of $Q''$ on the displayed side
after (5) is $-(g^2/2)t^4$, whereas on the other side it is
$a_{22} t^2 d(t)$ with $a_{22}$ constant. They cannot agree.
All derivative terms of order $j$ carry $t^j$, so the equation
can be written with $\theta=t\,d/dt$ as
$$
        \sum_{u\ge0}t^u\big(C_u(\theta)P+B_u(\theta)Q\big)=0,
          \qquad \deg C_u,\deg B_u\le2 .
$$
Take the least $u$ for which the two rational polynomials are
not both zero. If the two branch orders of a row differ, the
coefficients at $l$ satisfy $P_l=\pm sQ_l$, $Q_l\ne0$.
Therefore $C_u(l)=B_u(l)=0$, since $s$ is irrational. This
allows at most two different $l$, even for rows formed over
the algebraic closure.

## Maximum extra orders at these two positions

Choose a simultaneous basis for the two branch flags. Its minima
$l$ give an adapted basis for ordinary divisibility by $z$ since
the corresponding steps are intersections. At a fixed $l$ there
is at most one basis row with a strict gain on the plus side,
and at most one on the minus side. Indeed at that order the
pair $(P_l,Q_l)$ must lie on a specified line, and these initial
pairs must be independent within the ordinary graded piece by
the equality of ordinary orders proved above.

For such a row the gain is at most eight. To see this, use the
Laurent expansion at $k=\infty$ on the sign of higher order,
now with $y^2=d(z)$:
$$
 X=yk+p+r/k+u/k^2+v/k^3+\cdots,
 \quad p=\frac{bz^3}{2y},\quad r=\frac{-c^2z^4-p^2}{2y},
 \quad u=-pr/y,\quad v=-\frac{r^2+2pu}{2y}.
$$
The four orders are $3,4,7,8$. The negative coefficients at
$k^{-1},k^{-2}$ in $f$ are $rQ_0+uQ$ and $uQ_0+vQ$.
A gain of at least six forces $\operatorname{ord} Q_0\ge l+2$.
Then the second coefficient has order exactly $l+8$.

For a gain of at least six, the coefficient at $l$ in (5) gives
$a_0=0$ and $a_2+\lambda l=0$ by irrationality. If this occurs
at two distinct orders, $a_2=\lambda=0$. The coefficient at
$l+1$ would then give $a_1+g l=0$ at both orders, impossible
since $g\ne0$. Thus the sum of the gains on the plus side is at
most $8+5=13$. The same holds on the minus side.

Finally write $M$ for the sum of the ordinary orders. The top
projection and ordinary divisibility give $W\ge M+12$. Since
$V>W$, the sum of gains on each side must be at least 13.
This uses both available starting orders on each side. In
particular an ordinary graded piece contains two independent
initial pairs. Take a simultaneous basis for weight and ordinary
order. In that piece one row has $Q_l\ne0$, so has weight at
least $l+3$ instead of $l+2$. Thus $W\ge M+13$, contradicting
$V\le M+13$. This eliminates the quadratic case and proves (1).

The [algebra checks](../checks/ray24/minimal_frame.py) cover the
parameter change, the mixed determinants, the differential equation,
the negative Laurent coefficients and the numerical inequalities.
