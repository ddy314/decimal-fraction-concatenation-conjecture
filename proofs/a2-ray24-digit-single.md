# A single solution forces a large trace error at a neighbouring basis

Assume **one** solution at $z=10^E$, $E\ge3$. Use the
[Gaussian columns](a2-ray24-digit-window.md#nested-changes-of-basis)
$A,B$ of this solution. Write
$$
 a=2639/4,\quad b=3720,\quad c=744/5,\quad h=b/(2c)=25/2,
 \qquad a+h^2=816.
$$
In particular $A$ is primitive, $|A|^2=k$, $\det(A,B)=cz^2$,
$A\cdot B=X$. The symmetric matrices
$$
 U=AA^t,\qquad W=(BB^t+31U)/z^2
$$
satisfy
$$
 \operatorname{tr} W=a\operatorname{tr}U+bz,\qquad
 [U,W]=c^2z^2,\qquad \det W=31c^2,\qquad 8W\in M_2(\mathbb Z).
                                                               \tag{1}
$$
Here $[V,W]=\det(V+W)-\det V-\det W$. Integrality follows from
$B\equiv s A\pmod{z^2/8}$ at the two decimal primes.

Choose integers $1=t_1<t_2<t_3<t_4=T$ with consecutive ratios
at least ten. Take rational two-by-two matrices $M_i$, $M_1=I$,
$\det M_i=t_i^2$, with $K M_i$ integral for a positive integer $K$.
Write $A_i=M_i A$, $B_i=M_i B$, $z_i=t_i z$. Suppose only that
$$
 \begin{aligned}
 5.38&\le x_i=|A_i|^2/z_i\le5.50,\\
 129&\le |\xi_i|=|A_i\cdot B_i|/z_i^2\le136,\\
 7150&\le y_i=|B_i|^2/z_i^3\le7450 .
 \end{aligned}                                                   \tag{2}
$$
The first point satisfies these inequalities by the
[sharpened window](a2-ray24.md#opposite-sign-branches-cannot-both-contain-a-solution)
and $y_1=(a-31/z^2)x_1+b$. Neither a root congruence nor a conic
equation is imposed at the later indices.

**Theorem.** The three trace errors cannot all be small. More precisely,
$$
 \delta_i=\frac{|B_i|^2+31|A_i|^2}{z_i^2}-a|A_i|^2-bz_i,
 \qquad
 \boxed{\quad
      \max\left(1,\max_{2\le i\le4}\frac{|\delta_i|}{t_i^3}\right)
      >\frac{z^{1/8}}{10^{36} K^8(t_2t_3t_4)^5}.\quad}          \tag{3}
$$
This estimate allows nonintegral auxiliary columns. For bounded scales
and denominators, the error grows at least as a fixed power of $z$.
An explicit family satisfying (2) is given at the end.
[Longer chains](a2-ray24-digit-single-chain.md) give exponents
$1/4$ and $1/2$ and a simultaneous construction at all decimal scales.
The theorem does not supply a competing upper estimate giving a contradiction.

## Four affine relations

Take $C_i=M_i^tM_i$. In the eight entries of $(U,W,Z,D)$, with three
entries per symmetric matrix, use the four rational linear equations
$$
 \operatorname{tr}(C_i W)-a t_i^2\operatorname{tr}(C_i U)
             -b t_i^3 Z-t_i^2\delta_i D=0 .                      \tag{4}
$$
The input from (1) has $Z=z$, $D=1$. All four rows become integral
on multiplication by $8K^2$ because the last coefficient can be
read from the other three terms at that input. In particular only
the first row has been assumed to have zero error.

Let $P=[A/\sqrt z\ B/z^{3/2}]$. We have
$$
   P^t C_i P=\begin{pmatrix} t_i x_i&t_i^2\xi_i\\
                    t_i^2\xi_i&t_i^3 y_i\end{pmatrix}.
$$
Thus any three $C_i$ are independent. Also (4) has rank four,
using the three $W$ columns in these coordinates and the off-diagonal
$U$ column. After rescaling columns and rows the determinant has
columns $x_i,t_i\xi_i,t_i^2 y_i,t_i^3\xi_i$. In each column the
absolute multipliers vary by less than a factor $1.1$. The
[diagonal-term argument](a2-ray24-digit-window.md#nonvanishing-at-four-distinct-scales)
applies since $1.1^4(3/10+20/100)<1$. The argument with three columns
uses $1.1^3(2/10+3/100)<1$.

Two further facts will be used to exclude an identity of quadratic
forms. For $i=3,4$,
$$
  1.06<\frac{2t_i^3}{\operatorname{tr}C_i}
      =\frac{2c^2}{x_1 y_i-2\xi_1\xi_i/t_i+y_1 x_i/t_i^2}
      <1.18 .                                                   \tag{5}
$$
This follows by inverting $P^tP$, using $t_i\ge100$ in (2).
In particular the two ratios
$$
 \frac{2t_i^3/\operatorname{tr}C_i-1}{t_i^2-1}                    \tag{6}
$$
are distinct, since $t_4\ge10t_3$.

Let $H$ be the maximum absolute four-rowed minor of the integral rows
above. We will prove
$$
                     \sqrt z<10^{38}H^4.                         \tag{7}
$$
Suppose the reverse holds. Whenever the projection of the common
kernel onto $U$ has dimension below three, extending independent
columns of a kernel basis to a column basis gives a nonzero relation
on $U$ with integral coefficients bounded by $H$. Indeed the maximal
minors of a basis of the saturated kernel are the complementary
minors of the rows divided by their gcd, up to signs. Substituting
$U=AA^t$ contradicts the rational root test since $|A|_\infty>\sqrt z$.
We may therefore use the three entries of $U$ and one additional
coordinate $w$ as free variables. Each of $W,Z,D$ has linear
coefficients with common denominator $d$, $1\le d\le H$, and
numerators bounded by $H$, by Cramer's rule. The two functions
$Z,D$ are independent, since if dependent their ratio $z$ at our
point would be at most $H$.

For $v=(p,q)^t$ substitute $U=vv^t$ and leave $w$ free. Consider
$$
       f=[U,W]-c^2 Z^2,\qquad g=\det W-31c^2 D^2 .                \tag{8}
$$
These polynomials are homogeneous of weight four for weights $1,1,2$
on $p,q,w$. We next rule out two degeneracies of this elimination.

## No common polynomial section

There is no homogeneous quadratic $w=w(v)$ over $\mathbb Q$ for which
both equations (8) vanish identically. Suppose there is one, and use
the resulting quadratic forms $W,Z,D$. Write $Z=v^t S v$ for a
rational symmetric $S$, $k_v=v^tv$, and set $J(p,q)=(-q,p)$.
The mixed equation and the first row of (4) give
$$
 \begin{aligned}
 W&=c^2 Z\operatorname{adj}(S)+(Nv)v^t+v(Nv)^t,\\
 N&=(a/2)I+\lambda S+d_1 J,\qquad
 \lambda=(b-c^2\operatorname{tr} S)/2 .                         \tag{9}
 \end{aligned}
$$
Indeed $[U,\operatorname{adj} S]=Z$. The residual symmetric matrix
$T$ satisfies $q^2 T_{11}-2pq T_{12}+p^2T_{22}=0$. Thus $p\mid T_{11}$
and $q\mid T_{22}$, determining $Nv$ by the two diagonal entries and
forcing the indicated off-diagonal entry. The trace fixes the symmetric
part of $N$.

Put $L=(Jv)^t S v$. Computing the determinant of $W$ in the orthogonal
columns $v,Jv$ and using (9) gives
$$
 \big((\lambda k_v-c^2 Z)L+d_1 k_v^2\big)^2
       +31c^2 k_v^2D^2
   =c^2 Z^2(a k_v^2+b k_v Z-c^2 Z^2).                            \tag{10}
$$
First take $S$ nonscalar. In an oriented orthogonal eigenbasis,
$k_v,Z$ span the diagonal quadratic forms and $L$ is a nonzero multiple
of the product of the coordinates. In particular $k_v,Z$ are
algebraically independent. We have
$$
      L^2=(\operatorname{tr} S) k_v Z-(\det S) k_v^2-Z^2 .
$$
Write $D=D_0+eL$ where $D_0$ is a rational linear combination of
$k_v,Z$. The coefficients are rational since the original basis
of three quadratic forms is rational. The odd part of (10) under
reflection of one eigenvector gives
$$
           d_1(\lambda k_v-c^2 Z)+31c^2eD_0=0 .
$$
If $e\ne0$, set $m=31c^2e^2>0$. The left side of (10) becomes
$$
   \big(L^2+d_1^2 k_v^2/m\big)
   \big((\lambda k_v-c^2 Z)^2+m k_v^2\big).
$$
As a polynomial in $k_v,Z$ the second factor is a definite binary
quadratic. The right side splits into real linear factors, impossible.

Thus $e=d_1=0$. If $\lambda\ne0$ evaluate (10) at $k_v=1$,
$Z=\tau=\lambda/c^2$ after substituting for $L^2$. This gives
$$
              816=(h-c\tau)^2+31(D_0(1,\tau)/\tau)^2 .
$$
The right side has even 3-adic order because $-31$ is nonsquare
modulo 3. The left has order one. If $\lambda=0$, (10) forces
$Z\mid D_0$. By (9), $W=aU+c^2Z\operatorname{adj} S$. For each
$i>1$ equation (4) now makes $\operatorname{tr}(C_i U)$ proportional
to $Z$ identically. This contradicts independence of the matrices.

Finally if $S$ is scalar, (10) forces $D$ proportional to $k_v$,
possibly zero. On the traceless part of $U$ the linear map (9)
acts as $U\mapsto (a+2\lambda S_{11})U+d_1(JU-UJ)$.
For a nonscalar $C_i$ equation (4) requires that the transpose of
this map have real eigenvalue $a t_i^2$ on its traceless part.
The commutator squares to $-4I$ on the traceless plane. Hence
$d_1=0$ and $a+2\lambda S_{11}=a t_i^2$. This cannot hold at two
different $i>1$, all of which have nonscalar $C_i$.

## No proportional pair

We also claim that $g=r f$ cannot hold identically in $v,w$ for
$r\in\mathbb Q$. Such an equality on replacing $vv^t$ by arbitrary
symmetric $U$ gives, for some $\gamma\in\mathbb Q$,
$$
             \det(W-rU)+r c^2 Z^2
                   =\gamma\det U+31 c^2 D^2.                    \tag{11}
$$
Indeed the only homogeneous quadratic vanishing after $U=vv^t$
is a multiple of $\det U$, and there is no linear relation on $vv^t$.
If $D$ is not free over $U$, then $D$ is a linear form in $U$ alone.
We treat these two cases separately when $\gamma\ne0$.

For $\gamma=0$ the map
$(U,w)\mapsto W-rU$ depends only on $Z,D$. In fact if $r\ne0$,
the pullback of the three-dimensional nonsingular determinant form
has rank two. Thus the map has rank two and its kernel is the
radical of the pullback, namely $Z=D=0$. If $r=0$, the pullback
is $31c^2D^2$. A vector with positive determinant is definite, so
its orthogonal complement for the determinant pairing contains no
nonzero null vector. The map then vanishes on $D=0$.
For each $i$ with $a t_i^2\ne r$, (4) would therefore express
$\operatorname{tr}(C_i U)$ in the span of $Z,D$. There are at
least three such $i$, contradicting independence.

Now suppose $\gamma\ne0$ and $D$ is free over $U$. The right
side of (11) is nondegenerate on the
four coordinates $(U,D)$. Thus $r\ne0$ and (11) is an invertible
change to coordinates $(W-rU,Z)$. Compare the inverse quadratic
pairings on the following equal linear forms:
$$
 \operatorname{tr}(C_i(W-rU))-b t_i^3 Z
        =(a t_i^2-r)\operatorname{tr}(C_i U)+t_i^2\delta_i D .
$$
The inverse determinant pairing of $\operatorname{tr} V$ with
$\operatorname{tr}(C V)$ is $2\operatorname{tr} C$ by direct
inversion of $V_{11}V_{22}-V_{12}^2$. Pair row 1 with itself and
then with row $i$, using $\delta_1=0$. We get
$$
 \frac{(a-r)^2}{\gamma}=1+\frac{h^2}{r},\qquad
 \frac{(a-r)(a t_i^2-r)}{\gamma}
        =1+\frac{h^2}{r}\frac{2t_i^3}{\operatorname{tr} C_i}.
$$
Here $a\ne r$ by the first equation. Subtraction makes (6)
independent of $i$, contradicting (5).

It remains to consider $\gamma\ne0$ when $D=D(U)$ is a linear
function of $U$. Then $Z$ is free over $U$, since the $C_i$ span the
symmetric matrices. Write $W-rU=V Z+L(U)$. Comparing coefficients
in (11) and the central row gives
$$
 \det V=-rc^2,\quad \operatorname{tr} V=b,\quad
 [V,L(U)]=0,\quad \operatorname{tr}L(U)=(a-r)\operatorname{tr}U,
 \quad \det L(U)=\gamma\det U+31c^2D(U)^2.
$$
The last quadratic has rank at least two, as the determinant has
rank three. If $r=0$, the determinant on $V^\perp$ would have rank
one since $V\ne0$ is null. Thus $r\ne0$ and $L$ maps onto $V^\perp$.
If $r=a$ this entire plane would be traceless, forcing $V$ scalar,
impossible by $\det V=-ac^2$. Hence a nonzero $U_0$ in the kernel of
$L$ is traceless. Polarizing the last identity against $U_0$ gives
$$
           0=\gamma[U_0,U]+62c^2D(U_0)D(U)
$$
for every $U$. Nondegeneracy shows $D(U_0)\ne0$, so $D(I)=0$.
Polarizing instead against $I$ gives
$[L(I),L(U)]=\gamma\operatorname{tr} U$. Since $V^\perp$ is
nondegenerate this determines
$$
          L(I)=\frac{\gamma}{a-r}
                    \left(I+\frac b{2rc^2}V\right).
$$
Equation (4) gives $\operatorname{tr}(C_i V)=b t_i^3$ and
$\operatorname{tr}(C_i L(I))=(a t_i^2-r)\operatorname{tr}C_i$.
Substitution gives exactly the two pairing equations above and the
same contradiction. This proves the claim in every case.

## Elimination and height

If a coefficient of $w^2$ in (8) is nonzero it is constant.
A common root over $\mathbb Q(p,q)$ then belongs to
$\mathbb Q[p,q]$ by monic division and integral closure, and is a
homogeneous quadratic by the weights (or the quadratic formula).
If two quadratics have a common irreducible factor of degree two
in $w$, they are proportional by their constant leading coefficients.
Both possibilities have been excluded. The case $g=0$ is covered by the proportional-pair argument
with $r=0$. The case $f=0$ needs one further check. For $f=0$, the $w^2$ and $w$ terms give
$Z_w=0$ and $W_w=0$, where the subscript denotes the coefficient of
$w$. Then (4) forces all $\delta_i=0$, as $D_w\ne0$. In this case
the four homogeneous equations on $U,W,Z$ already rule out $f=0$:
their kernel projects isomorphically to $U$, and the mixed identity
on every rank-one input contradicts the derivative in the
[four-scale argument](a2-ray24-digit-window.md#nonvanishing-at-four-distinct-scales).
That argument uses only (2), the actual $U,W,Z$ and zero errors.
In its determinant the multipliers $2y_i-b$ still vary by less
than a factor $1.1$.

If both $w^2$ coefficients vanish then $Z_w=0$ and
$\det W_w=31c^2D_w^2$. Here $D_w\ne0$ because otherwise
$\operatorname{tr}(C_i W_w)=0$ for all $i$ and $W_w=0$, impossible.
Thus $W_w$ is definite. The $w$ coefficient $[vv^t,W_w]$ of $f$
is a definite, hence irreducible, rational quadratic. If the two
linear equations in $w$ have zero resultant, this coefficient divides
either the constant term of $f$ or the $w$ coefficient of $g$.
The first case gives a common polynomial section. In the second the
two coefficients are proportional and the zero resultant implies
$g=r f$, also excluded.

It remains to bound the nonzero resultant. With both equations at
most linear in $w$, or one independent of $w$, multiply each by
$25d^2$. Each linear numerator has coefficient sum at most $4H$,
so each cleared equation has coefficient sum below $10^9 H^2$.
Use the nonzero equation independent of $w$ if present, or the
two-by-two Sylvester determinant. This gives a nonzero binary form
of coefficient sum below $10^{19}H^4$ vanishing at $A$.

If at least one equation is quadratic in $w$, a direct Sylvester
estimate would lose a power of the height. Let $V(v),T$ be the
eight-dimensional columns such that the general point after
substituting $U=vv^t$ is $(V(v)+wT)/d$. The three $U$ entries
of $T$ vanish and the three of $V$ equal $d(p^2,pq,q^2)$. Then
$$
                V(v)\wedge T=d\,\Gamma(v),\qquad
                \|\Gamma_{ij}\|_1\le3H
$$
with integral quadratic entries. Indeed the coefficient of each
monomial is a two-rowed minor of the parametrization in the four
free coordinates, multiplied by $d^2$. Before this multiplication
each such minor equals a maximal minor of the row equations divided
by $\pm d$, or is zero. This follows by adjoining the two unused
free coordinates to the minor and taking complementary minors.

Take symmetric integral matrices $F,G$ of the quadratic forms
$50([U,W]-c^2Z^2)$ and $50(\det W-31c^2D^2)$ on the eight
coordinates. Their entry sums in absolute value are below $4\cdot10^7$.
Write $S=[V\ T]$ and set
$$
     \Delta_0+\lambda\Delta_1+\lambda^2\Delta_2
       =d^{-2}\det(S^t(F+\lambda G)S).
$$
By Cauchy–Binet the right side is the sum of products of two
entries of $\Gamma$ with the corresponding two-rowed minors of
$F+\lambda G$. In particular it is integral of coefficient sum
below $2(3H)^2(8\cdot10^7)^2<10^{18}H^2$.

The binary form $\Delta_1^2-4\Delta_0\Delta_2$, multiplied by
$d^4$, is the resultant of the two binary quadratics restricted to
$S$. This follows by expanding the determinant of the pencil of
two symmetric two-by-two matrices. At least one quadratic is nonzero
at the point $T$ at infinity, so the exclusion of a common finite
root over the function field shows this resultant is nonzero.
At $v=A$ the two quadratics do have a common root. Thus the form
vanishes there, and has coefficient sum below $10^{38}H^4$.
All the forms used in either case are homogeneous by the weights.
The rational root test now contradicts $|A|_\infty>\sqrt z$,
proving (7).

From (2) and $M_i=[A_i\ B_i][A\ B]^{-1}$ each entry of $M_i$
has modulus at most $5t_i^{3/2}$. Thus, except in the last column,
each entry of the integral rows is bounded by $10^6 K^2 t_i^5$.
In the last column allow the additional factor on the left of (3).
Each term of a maximal minor uses that column at most once, so
$$
     H\le10^{26}K^8(t_2 t_3 t_4)^5
           \max(1,\max_i |\delta_i|/t_i^3).
$$
Combining with (7) gives (3).

## A general consequence for five affine relations

Let $V$ be **any** rational subspace of dimension three in the eight
coordinates above containing $(U,W,z,1)$. Let $H_V$ be the maximum
absolute maximal minor of a basis of its saturated integral lattice.
Then
$$
                     \sqrt z<10^9 H_V^2 .                         \tag{12}
$$
This assertion does not require any changes of basis.

Suppose the reverse holds. Projection to $U$ must be full as in the
proof of (7). Hence $W,Z,D$ are linear in $U$ with common denominator
and numerators bounded by $H_V$. Both equations (8) and the central
trace equation hold identically at $U=vv^t$ by the rational root test.
Indeed after multiplication by $25d^2$ the quartics have coefficient
sums below $10^9 H_V^2$, and after multiplication by $4d$ the
trace quadratic has coefficient sum below $10^6 H_V$. Apply (9) and
(10). If $S$ is scalar, the form $D$ is proportional to $k_v$.
This is impossible as $D(A)=1$ and $k>H_V$. If $S$ is nonscalar,
the only case left by the norm obstruction is $\lambda=0$ and $D$
proportional to $Z$. Again $D(A)=1$ while $Z(A)=z>H_V$, impossible
by the same common denominator and numerator bounds. This proves (12).

The final coordinate $1$ matters here. Adding it as an independent
direction to a three-dimensional subspace in the
[seven homogeneous coordinates](a2-ray24-intersection.md#the-bottom-two-ranks)
gives a space of dimension four, outside (12).

## Auxiliary points without additional solutions

For instance take $t_i=100^{i-1}$. Round every entry of $P$ down to
a multiple of $10^{-16}$, obtaining $P_0$. Set
$$
          M_i=P_0\operatorname{diag}(\sqrt{t_i},t_i^{3/2})P_0^{-1}.
$$
These are rational with common denominator at most $10^{35}$,
since $|\det(10^{16}P_0)|<10^{35}$. The real matrices at scale
$z_i$ are
$$
 [A_i/\sqrt{z_i}\ B_i/z_i^{3/2}]
     =P_0 D_i (P_0^{-1}P)D_i^{-1},\qquad D_i=\operatorname{diag}(1,t_i).
$$
As $|\det P_0|>148$ and all entries have modulus below 100,
$|P_0^{-1}(P-P_0)|_\infty<2\cdot10^{-16}$. Thus each displayed
matrix differs entrywise from $P$ by less than $5\cdot10^{-8}$.
The strict margins of the first point give (2). This constructs
three additional frames from the one input without a search or
a second solution. Clearing the common denominator and multiplying
once more by $T^2$ gives integral columns satisfying the quadratic
root congruence modulo $z_i^2/8$, since the original columns satisfy
it modulo $z^2/8$. The resulting determinants have the square of
this extra scaling factor.

The rounding ensures small *relative* errors only. At fixed scales
the resulting upper bound on absolute errors is still of order $z$.
Equation (3) would exclude a first solution if a construction supplied
three frames with a small enough weighted error and denominator.
For this particular family, a [stronger obstruction](a2-ray24-digit-single-scales.md)
comes from quadratic interpolation and the two decimal primes.
The simultaneous approximation for arbitrary matrices remains open.

The [checker](../checks/ray24/digit_agent_single.py) verifies the
polynomial identities, both pairing computations, the determinant
margins and the height inequalities.
