# Removing the degree and the length of a coefficient list

Use [the marked coordinates](a2-ray24.md#joint-count)
$$
             x=X/k,\quad y=z/k,\quad z=10^E,\quad L=\log z .
$$
Write $\|P\|_\infty$ for the largest absolute coefficient and
$\|P\|_1$ for the sum of the absolute coefficients. The polynomial
$P$ in this note can be reducible and have **arbitrary degree in
$Y$**. Even the number of nonzero coefficients is unrestricted.

**Consequences.** For a nonzero $P\in\mathbb Z[T,Y]$ with
$\deg_T P\le a$, $a\ge1$, write $H=\|P\|_\infty$. At any legal
solution the following statements hold. Here the
[interval certificate](a2-ray24-gap.md#window-certificate) gives
$E\ge2418706$, so $L>4600000$ for the spectral input below.

* Unconditionally, if $P(x,y)=0$ and $L$ exceeds the explicit
  threshold below, $P$ has an irreducible factor through the
  point of the [exceptional shape](a2-ray24-spectra-both-shape.md)
  with first degree $2m\le a$ and total degree $4m$. The
  coefficient sum of that factor is at most
  $\sqrt{3(a+1)(4m+1)}\,2^{6m}H$.
* Assuming only Theorem 10.2 of the absolute spectral height
  preprint, the [square-value test](a2-ray24-spectra-shape-square.md)
  gives
  $$
     P(x,y)=0\quad\Longrightarrow\quad
      \begin{cases}
       L<60000+2200\log H & (a\le2),\\
       L<2937(90+2\log H) & (a\le3).
      \end{cases}                                             \tag{1}
  $$
  At $E\ge2418706$ this gives $H>10^{1087}$ for $a\le2$
  and $H>10^{392}$ for $a\le3$.
* Assuming the input of the
  [power bound in all bidegrees](a2-ray24-spectra-shape-power.md),
  namely Chen's Theorem 2.1 and the stated local rules, one has
  for every fixed $a$
  $$
       P(x,y)=0\quad\Longrightarrow\quad
                      L\le D_a(1+\log H)                     \tag{2}
  $$
  with $D_a$ effective. This includes $a=4$ and all larger
  first degrees, with no hypotheses on the end fibres.

The proof of compression uses only $5z<k<6z$, $|X|<139z^2$
and $\gcd(z,k)=1$. The surface equation enters with the shape
test. The point of the argument is to keep the coefficient bound
independent of the length of the list even for a **factor** of
the input.

## The unconditional compression theorem

Put
$$
 \begin{aligned}
 c&=2a,\qquad d=ac,\qquad n=(a+1)(c+1),\\
 M_*&=2^{a+d}(a+1)(c+1)^a(nH)^n,\qquad
 B_* =3(a+1)(d+1)2^{a+d}H .
 \end{aligned}
$$
For $P(x,y)=0$ assume
$$
        z>\max\big((a+1)139^a(nH)^n,\ M_*^{2a}\big).          \tag{3}
$$
Then **some primitive irreducible factor $f$ of $P$ through the
point** has positive $T$-degree, $Y$-degree at most $d$, and
$\|f\|_1\le B_*$. All constants in (3) are independent of
$\deg_Y P$.

### Bounded integer coefficients after division

Let $M=\deg_Y P$ and write
$$
  P(T,Y)=\sum_{j=0}^a P_j(Y)T^j,\qquad
  P_j(Y)=\sum_i b_{ij}Y^i,\qquad
  C(Y)=k^a P(x,Y)=\sum_i C_i Y^i .
$$
Extend every coefficient list by zeros outside its range.
The polynomial $C$ is integral. The primitive linear factor
$kY-z$ divides $C$, so $C=(kY-z)D$ with integral $D=\sum_i D_iY^i$.
Take $D=0$ when $C=0$. We have
$$
 C_i=kD_{i-1}-zD_i,\qquad
             \max |D_i|\le \frac{(a+1)H(139z^2)^a}{k-z}.       \tag{4}
$$
Indeed bound the coefficient next to a largest $D_i$ and use
$|X|,k\le139z^2$. Thus the bound does not grow with $M$.

Consider the integer matrix with rows indexed by $0\le i<M+c$
and columns $(h,j)$, $0\le h<c$, $0\le j\le a$, with entry
$b_{i-h,j}$. We claim the column $(D_i)$ is in its rational
column span. Its left kernel has a spanning set of integral
vectors $q$ with
$$
                  \|q\|_1\le n(nH)^{n-1}.
$$
Indeed the rank is at most $n-1$. Choose independent rows and
the same number of pivot columns. Express each remaining row
using the independent rows, clearing the pivot determinant by
Cramer's rule. The sum norm bound follows by the determinant
bound on entries of size at most $H$.

For any such $q$, $\sum_i q_i C_{i-h}=0$ for $0\le h<c$.
Iteration of (4) gives
$$
 z^c D_i=k^c D_{i-c}
                 -\sum_{h=0}^{c-1} k^h z^{c-1-h} C_{i-h}.
$$
Hence $k^c\mid\sum_i q_i D_i$ by coprimality. The absolute value
is smaller than $k^c$ by (3), (4) and $c=2a$. This proves the
column claim. Equivalently, with rational polynomials $A_j$ of
degree below $c$,
$$
                         D=\sum_{j=0}^a A_j P_j .
$$
The row range includes all coefficients of every $Y^h P_j$
in this equality. In particular we have a polynomial relation
among the $P_j$ of degree at most $c$ whose coefficient vector
at $y$ is $k^a(1,x,\ldots,x^a)$. Its entries are
$$
                  S_j(Y)=k^a x^j-(kY-z)A_j(Y).              \tag{5}
$$
No size estimate for the $A_j$ is required.

### Relations of bounded degree with controlled minors

Let $\mathcal S$ denote the rational space of all polynomial
vectors $S$ of degrees at most $c$ with $\sum S_j P_j=0$.
It is the kernel of the coefficient matrix with $n$ columns
for the map $S\mapsto\sum S_j P_j$. This time the shifts run
through $c$ inclusive. Keep $\rho$ independent rows, giving a
matrix $B$ with entries bounded by $H$. For $0\le j\le a$
let $E_j(Y)$ be the length-$n$ row evaluating the $j$-th
polynomial of a coefficient vector at $Y$. Its nonzero entries
are $1,Y,\ldots,Y^c$.

Over $\mathbb Q(Y)$ let $s$ be the dimension of the span of the
$E_j$ modulo the rows of $B$. Thus $s$ is also the dimension
of the span of the polynomial vectors in $\mathcal S$ over
$\mathbb Q(Y)$. We have $1\le s\le a$ by (5) and $P\ne0$.
Choose an ordered index set $I$ of $s$ independent directions
modulo $B$ and complete $B,E_I$ to a square matrix with
coordinate rows. Denote its determinant by $\Delta$, and the
determinant replacing $E_h$ by $E_j$ by $\Delta_{hj}$.
For $j\notin I$ put
$$
          G_j(T,Y)=\Delta(Y)T^j-\sum_{h\in I}\Delta_{hj}(Y)T^h.
$$
Each is nonzero. Cramer's rule expresses $\Delta E_j$ as
$\sum_{h\in I}\Delta_{hj} E_h$ modulo $B$. The added coordinate
rows have zero coefficients since $I$ spans modulo $B$.
Applying the resulting polynomial identity to (5) and evaluating
at $y$ gives $G_j(x,y)=0$. This remains true even if $\Delta(y)=0$.

In the other direction, $\sum_j P_j E_j$ is zero modulo $B$
because it annihilates its kernel. Independence of $I$ now gives
$$
                   \Delta P=\sum_{j\notin I}P_j G_j .         \tag{6}
$$
Expansion on the $s$ evaluation rows gives
$$
 \deg_Y G_j\le cs\le d,\qquad
          \|G_j\|_1\le(a+1)(c+1)^a(nH)^n.
$$
Each choice of entries on those rows leaves one numerical
minor of the remaining rows. This avoids raising a separate
kernel basis bound to the power $s$.

### Keeping a factor of the original polynomial

Choose any $G_j$ and one of its primitive irreducible factors
$f$ vanishing at $(x,y)$. By the elementary factor bound
$\|f\|_1\le2^{a+d}\|G_j\|_1\le M_*$, as recalled below. A factor
in $Y$ alone is impossible by the rational root bound $k\le M_*$
and (3). If $f$ fails to divide another $G_i$, their resultant
in $T$ is nonzero, vanishes at $y$, and has sum norm at most
$M_*^{2a}$ by multiplying the row sum norms of the Sylvester
matrix. Again this contradicts $k>z$. Thus $f$ divides every
$G_j$, and by (6) divides $P$ since it has positive $T$-degree.

We can now replace the large minor bound by a linear bound in $H$.
For any integral factor $f$ of $P$ of bidegree $(a',d')$,
$$
                   \|f\|_1\le
                 \sqrt{3(a+1)(d'+1)}\,2^{a'+d'}H.                    \tag{7}
$$
To see this, use multiplicative Mahler measure $\mathcal M$ on the
two unit circles. The bound
$\|f\|_1\le 2^{a'+d'}\mathcal M(f)$ follows by applying the
one-variable binomial coefficient bounds in $T$, integrating
their logarithms in $Y$, and applying the same bounds to
each coefficient in $Y$. Also $\mathcal M(g)\ge1$ for any nonzero
integer polynomial $g$ by successive use of Jensen's formula.
This proves the elementary factor bound used above.

For (7) reverse the $Y$-coefficients of each polynomial using
its own degree, marking the result by a star. Write $P=fR$.
Then $P^*=f^*R^*$ and $R^*(T,0)$ is a nonzero integer polynomial.
For $0<\tau<1$ Jensen's formula gives
$$
  \mathcal M(R^*(T,\tau Y))\ge\mathcal M(R^*(T,0))\ge1 .
$$
Rescaling a one-variable polynomial of degree at most $d'$ by
$\tau$ reduces its Mahler measure by at most the factor $\tau^{d'}$,
as follows by factoring into linear terms. Therefore
$$
 \mathcal M(f)\le\tau^{-d'}\mathcal M(P^*(T,\tau Y))
                \le \tau^{-d'}\sqrt{\frac{a+1}{1-\tau^2}}\,H .
$$
The last step uses the quadratic mean on the two circles. By
orthogonality its square is at most $(a+1)H^2\sum_{j\ge0}\tau^{2j}$.
Take $\tau^2=d'/(d'+1)$ when $d'>0$, and let $\tau$ tend to zero
when $d'=0$. This proves (7) and finishes the compression theorem.

## Thresholds and the conditional power bounds

In addition to (3), impose
$$
 L>(a(R+4)+3s)\big(2\log B_*+a\log(3000000(a+1))\big),
 \quad s=2a^2-a,\quad R=4s(s+1).                            \tag{8}
$$
The [single-relation shape theorem](a2-ray24-spectra-both-shape.md)
applies by monotonicity. It forces $\deg_T f=2m$,
$\deg_Y f=\deg f=4m$ and the stated shape. By (7) this gives
the sharper norm bound
$$
                       \|f\|_1\le \sqrt{3(a+1)(4m+1)}\,2^{6m}H.        \tag{9}
$$
Applying [the all-degree power estimate](a2-ray24-spectra-shape-power.md)
to $f$ now proves (2), since a failure of either (3) or (8)
already gives that estimate.

For (1) use $a=2$ or $3$ throughout as an upper bound. Both
proposed upper bounds for $L$ exceed the respective thresholds
in (3) and (8). In detail, for $a=2$ we have $n=15$,
$\log B_*<12+\log H$ and $a(R+4)+3s=362$. For $a=3$ we have
$n=28$, $\log B_*<20+\log H$ and $a(R+4)+3s=2937$. Also
$\log(12000000)<16.4$. Thus a violation of either bound
forces $2m=2$, and (9) gives
$\|f\|_1\le64\sqrt{60}H<e^{6.5}H$. By (2) of the
[square-value test](a2-ray24-spectra-shape-square.md) we get
$L<45000+2200(6.5+\log H)$, a contradiction. This proves (1).

### Scale of direct counting

One can force a relation by increasing the number of coefficients,
but the direct box count has a different scale. For $0\le i\le a$,
$0\le j\le M$ take independent coefficients in $[0,H]\cap\mathbb Z$.
There are $(H+1)^{(a+1)(M+1)}$ polynomials and their integral
values after multiplication by $k^{a+M}$ lie in
$$
   [-C_a H z^{2a}k^M,C_a H z^{2a}k^M],\qquad C_a=2(a+1)139^a ,
$$
using $y<1/5$. For $(H+1)^{a+1}>k$ the first number eventually
exceeds the number of integers in the interval. Subtraction gives
a relation of maximum coefficient at most $H$. For
$(H+1)^{a+1}\le k$ this comparison fails at every $M$, since
$k<6z<C_a z^{2a}$. Thus merely taking $M$ large in this box
estimate does not reach the lower bounds above.

The [exact checks](../checks/ray24/spectra_agent_shape_compression.py)
cover the division, coefficient matrices, determinant identities,
examples with high-degree extraneous factors, and the numerical
thresholds. Neither (1) nor (2) produces an additional equation
through a general point.
