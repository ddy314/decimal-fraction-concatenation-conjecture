# Optimal contact gain for functions linear on the conic

Use the [orders and weights](a2-ray24-three-forms.md) on the
$r=24$ surface. Let $U$ be any rational vector subspace of
$$
      \mathbb Q[z]+k\mathbb Q[z]+X\mathbb Q[z]
$$
of finite dimension $r$. At infinity $W$ is the least sum of weights
of a constant basis, with weights $1,1,2$ on $z,k,X$. At a formal
branch $X=sk+O(z^2)$, $s^2=-31$, let $V$ be the greatest sum of
$z$-orders of a constant basis after extension of the constants.
Write $D=V-W$.

**Theorem.** If $D>0$, then
$$
                             r\ge 3D+3.                       \tag{1}
$$
Equality holds exactly for the following spaces. With $n=D+1$ and
some $j\ge0$, multiply the whole list by $z^j$ and take its span:
$$
 \begin{aligned}
 &z^{2i}k,\quad z^{2i}X &&(0\le i<n),\\
 &z^{2i+3}             &&(0\le i<n-1),\\
 &z^{2n}(2639k+14880z). &&
 \end{aligned}                                               \tag{2}
$$
Thus the [six forms](a2-ray24.md#six-frame) are forced up to a
common shift and a change of basis at the first possible dimension
in this class. There is no bound on the degrees in $z$ and no
assumption that the space is invariant under $X\mapsto-X$.

Set $\alpha=(2639/4)/(2s^2)$, $\beta=3720/(2s^2)$. The order of
$Pk+T+QX$ on the chosen branch is exactly
$$
  \min\{\operatorname{ord}(P+s(1+\alpha z^2)Q),
         \operatorname{ord}(T+s\beta z^3Q),4+\operatorname{ord} Q\}.
                                                               \tag{3}
$$
Indeed the leading coefficient after subtracting the displayed
expansion of $X$ and dividing by $z^4$ contains a nonzero $1/k$
term, independent of $1,k$. The weight is
$\max\{1+\deg P,\deg T,2+\deg Q\}$.
For polynomials in $z$ alone, we use adapted orders or degrees
inside the given space, taking zero to have infinite order and
degree $-\infty$.

## Spaces invariant under the sign change

Write $U=E\oplus XO$ with $E\subset k\mathbb Q[z]+\mathbb Q[z]$
and $O\subset\mathbb Q[z]$, $\dim O=n$. We prove that
$$
            c(U):=r-3D\ge3\qquad\text{if } n\ge1,             \tag{4}
$$
including $D\le0$, with equality only for (2). If $n=0$ then
$c(U)\ge r$ and equality forces a span of powers of $z$.

On $E$ refine the order filtration by testing the constant term in
$k$ first at each power of $z$, then its $k$ term. Take a basis
simultaneously adapted to this flag and to weight. Such a basis
exists for two flags by lifting intersection quotients. There
are $p$ pivots of type $k$ and $t$ of type scalar. Each pivot
position occurs at most once. For a pivot at order $a$ the weight
is at least $a+1$ or $a$, respectively. Write
$$
        W(E)-V(E)=p+\delta,\qquad
        W(XO)=2n+\sum_{i=1}^n j_i+\eta,
$$
where $j_i$ are the distinct adapted orders in $O$ and
$\delta,\eta\ge0$. A pivot attaining its lower bound is
$z^a(k+d_a z)$ or $z^a$ after rescaling. These facts also prove
the assertion for $n=0$.

Give $O$ a second order filtration by the best order achieved
after adding a vector of $E$ to $XQ$. Choose a basis $Q_i$ adapted
to both order flags, with ordinary order $j_i$ and second order
$j_i+4-\ell_i$. Formula (3) gives $0\le\ell_i\le4$. Adapted lifts
together with an adapted basis of $E$ give an adapted basis of
$U$, by exactness for the induced quotient filtration. Put
$$
 \ell=\sum_i\ell_i,\qquad m=\#\{i:\ell_i>0\},\qquad
 e=\#\{i:\ell_i=4\}.
$$
In particular $\ell\ge m+3e$. Since the weight flag splits,
$$
                D=2n-p-\ell-\eta-\delta.                     \tag{5}
$$
For $\ell_i<4$, the required correction in $E$ has a $k$ pivot
at $j_i$ with no scalar term there. Thus $p=n-e+P$ with $P\ge0$.

To count the scalar directions let $T(E)$ be the projection to
the coefficient of $1$. For the $n-m$ indices with $\ell_i=0$,
the correcting scalar parts have distinct orders $j_i+3$, so
$\dim T(E)\ge n-m$. On the other hand
$$
             \dim T(E)\le t+p-(n-m)+\delta.                  \tag{6}
$$
To see this, keep all scalar pivots, all $k$ pivots outside those
$n-m$ positions, and all the latter pivots having positive excess
weight. For any omitted pivot $z^a(k+d_a z)$ with $d_a\ne0$,
a scalar pivot at $a+1$ must occur. Indeed the correcting vector
with this initial $k$ term has zero scalar coefficient at $a+1$,
so subtracting the normalized pivot leaves such a scalar pivot.
If the scalar pivot is a monomial it supplies the missing scalar
projection. If it has positive excess weight allow one additional
direction. These charges, and the retained excess $k$ pivots,
cost at most $\delta$ in all. This proves (6).

Now $r=n+p+t\ge3n-2m-\delta$. By (5),
$$
       c(U)\ge 3P+6e+m+3(\ell-m-3e)+2\delta+3\eta.           \tag{7}
$$
Suppose $c(U)\le3$ and $n>0$. Then $e=0$. If $P=0$, all the
$k$ pivots occur at the $j_i$. Let $J$ be the greatest $j_i$.
If $\eta=1$, then $\ell=\delta=0$ and every element of $O$ has
degree at most $J+1$. This follows by simultaneous adaptation to
order and degree, since the total excess is one. If $\eta=0$ the
space $O$ is spanned by the monomials $z^{j_i}$, and (7) gives
$\ell_i\le1$ for each $i$. In either case the row of order $J$
in $O$ is missing the coefficient at $J+2$. By (3) its correction
must have a nonzero $k$ term at $J+2$ and zero scalar term there.

This is impossible. With $\delta\le1$ no $k$ pivot can have this
high a $k$ term. A scalar pivot could supply it only at order
$J+2$ itself, spending the entire excess. Its scalar term there
cannot be cancelled, since all other scalar pivots would be
monomials of different orders and all $k$ pivots would have weight
at most $J+1$.

Thus $P=1$, $c(U)=3$ and all other terms on the right of (7)
vanish. We have $p=n+1,t=n-1$. Take the monomial basis of $O$.
All its members achieve order gain four after correction, since
the two filtration sums differ by $4n$ and each individual gain
is at most four. The $k$ pivots contain every $j_i$ and every
$j_i+2$. Their number forces a single progression of step two.
For each $j_i$ the pivot $z^{j_i}(k+d_{j_i}z)$ may be taken with
$d_{j_i}=0$ by the scalar-pivot argument of (6). For every
nonfinal $j_i$ the scalar correction at $j_i+3$ must therefore
use a pure scalar monomial. These exhaust the $n-1$ scalar
pivots, leaving $d_{J+2}=\beta/\alpha$ for the last $k$ pivot.
This is (2). Conversely (3) and (5) give $D=n-1$ on (2).

## Removing the sign symmetry assumption

Let $\iota$ send $X$ to $-X$, and put $A=U+\iota U$ and
$B=U\cap\iota U$. Both are invariant. For every filtration step
the sum of the two dimensions of the intersections with $U,\iota U$
is at most the analogous sum for $A,B$. Summing over the order
steps, and over the weight steps with the opposite sign, gives
$$
  2V(U)\le V(A)+V(B),\qquad 2W(U)\ge W(A)+W(B),\qquad
  2c(U)\ge c(A)+c(B).
$$
Here the two branches give the same sums by rationality. Every
unit of strictness in either of the first two inequalities costs
three in the last. Equality for weight makes the sum of the
filtered pieces of $U,\iota U$ equal to the corresponding piece
of $A$ in every degree. In particular the even and odd parts of
$A/B$ then have identical lists of weights. Indeed $A/B$ is the
filtered direct sum of $U/B$ and $\iota U/B$, exchanged by
$\iota$.

Suppose $D(U)>0$, $c(U)\le3$ and $B\ne U$. If $B$ has a nonzero
odd part then (4) forces $c(A)=c(B)=3$ and equality for weight.
Both spaces have form (2). Their starting orders agree modulo two
by nesting of their odd parts. Every even weight in the sense of
the sign decomposition has opposite parity to every odd-part
weight in these lists. Hence the two weight lists on the nonzero
quotient cannot agree.

Otherwise put $b=\dim B$. Since $c(A)\ge3$ and $c(B)\ge b$,
we have $b\le3$, $c(U)\ge2$ and $r\ge5$. In fact $c(B)=b$,
since strictness would cost at least three and for $b=0$ equality
is automatic. Thus $B$ contains only scalar polynomials. Write
$n=r-b$ for the dimension of the odd part of $A$ by projection
of $U$. Strictness for weight would force $b=0,c(A)=3$, which
is impossible since then (2) requires $\dim A=3n$ while
$\dim A=2n$. So we have equality for weight.

Apply (7) to $A$. Since $c(A)\le6-b$, we have $e=0$ (otherwise
$m\ge1$ as well). In its even part there are $k$ pivots at all
$n$ orders $j_i$. Their classes in $A/B$ remain independent by
their distinct $k$ orders. Their total weight is at most
$\sum j_i+n+\delta$. By equality of the quotient weight lists
it must be at least $\sum j_i+2n+\eta$, the weight of the odd
part. Hence $\delta\ge n$. This contradicts
$6\ge c(A)+b\ge2n+b=2r-b\ge7$. This finishes (1) and the
classification.

The [checks](../checks/ray24/optimal_chains.py) compute the three
flags directly and test (7) and the sharp spaces. The theorem
concerns the choice of fixed forms. It imposes no bound on the
successive minima at a specific integer exponent.
