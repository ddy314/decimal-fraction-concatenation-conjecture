# A1. A length bound for arbitrary third denominators

<a id="theorem"></a>

## 1. Statement

Put $S=m_1+m_2$. There is an absolute constant $C$ such that
every [A1](a1.md) lift satisfies

$$
 \boxed{g+k+m_3\le C S.} \tag{1}
$$

In particular **fixing $b_1,b_2$ alone gives finiteness** for the
three numerators and $b_3$ together. The [four layers](a1.md)
bound $n_1$ once $g$ is bounded, and $n_2=m_2+g+k$,
$n_3=m_3-g$. This is a relative bound. It allows arbitrarily
large $S$ and gives no numerical value of $C$.

For [balanced denominators with a positive second depth](a1-balanced-windows.md#balanced)
and [one local sign choice](a1-balanced-windows.md#local) there
are elementary effective bounds. The new difficulty here is that
the sphere can give **opposite signs at 2 and 5**. We use the
$p$-adic Subspace Theorem to control the length of the second
numerator and then compare two bases on the sphere equation. No finite check is
used in (1).

### The sequence argument

Use the notation

$$
 \begin{gathered}
 G=10^g,\quad Z=10^k,\quad T=10^{m_2} Z,\quad n=n_3,\quad
 x=a_1,\quad y=a_2,\quad A=GT x,\\
 u=b_3/10^{m_3},\quad Q=b_1 10^{m_2}+b_2,\quad P=Q+u,\quad
 \omega=G r_3,\quad c=u\omega=a_3/10^n,\quad d=P\omega .
 \end{gathered}
$$

Here $1/10\le u<1$, $1/10<\omega<10$. The word and sphere give

$$
 \begin{aligned}
 P G\mathcal R&=A+y+c,\\
 (A+y+c)^2&=a A^2+bG^2 y^2+d^2,\qquad
 a=\left(\frac{P}{b_1 T}\right)^2,\quad b=(P/b_2)^2 .
 \end{aligned} \tag{2}
$$

By [C03](common.md#c03), $n\le6S+3$. By the
[second-coordinate gap](a1-balanced-windows.md#balanced),
$k\le 2g+O(S)$, since $q=\operatorname{lcm}(b_1,b_2,b_3)<10^{S+g+n}$.
Thus failure of (1) gives a sequence with $g\to\infty$ and $S=o(g)$.

Take a nonprincipal ultrafilter on this sequence and identify
rational sequences agreeing on a set in it. All limits and bounds
below are along this ultrafilter. Write $F$ for the field of
sequences with logarithmic height $o(\log G)$, using the logarithm
of the maximum of absolute numerator and positive denominator
in lowest terms. Call its elements small. Each nonzero small
element has absolute value $G^{o(1)}$ and valuations $o(g)$ at
2 and 5. The element $G$ is transcendental over $F$ by the
fixed-degree root bound.

Here $u$ is small. Indeed in lowest terms its numerator divides
$b_1b_2 Q$ by [C04](common.md#c04), and its denominator is at
most ten times its numerator. Hence $P,\omega=c/u,c,d,b$ are
all small. The coefficient $a$ is small once $k=o(g)$.

<a id="subspace"></a>

### Form of the Subspace Theorem used below

We use the rational case of [the small-coefficient argument
for (13)](a2-ray24.md#stop-avoidance). Let $v$ be a vector of
rational sequences independent over $F$, of logarithmic heights
$O(\log G)$, with a common denominator of height $o(\log G)$.
Take at each of $\infty,2,5$ a basis of linear forms on $v$ with
coefficients in $F$. Then

$$
 \prod_{\nu\in\lbrace\infty,2,5\rbrace}\prod_i
 |L_{\nu i}(v)|_\nu\ \ge\ G^{-o(1)} . \tag{3}
$$

Here $|p|_p=p^{-1}$. To recall the reduction to fixed forms,
let $D_i$ be the dimension over $\mathbb Q$ of the span of
products of at most $i$ of all the coefficients, including 1.
Polynomial growth lets us choose $`D_{i+1}/D_i`$ arbitrarily
close to 1. Multiply the coordinates by a basis through degree
$i+1$ extending one through degree $i$. These products are
independent over $\mathbb Q$. The $D_i$ multiples of each local
basis are independent fixed rational forms on the new coordinates.
Complete them by coordinate forms. A loss $G^{-\eta}$ in (3)
would give a product at most

$$
 G^{-\eta D_i+O(D_{i+1}-D_i)+o(1)}
$$

with the implied constant independent of $i$. For fixed $i$
clearing denominators costs $G^{o(1)}$. Choose $i$ so the
exponent stays strictly negative. The integer vector has size
$G^{O(1)}$, so the [ordinary $p$-adic Subspace Theorem](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)
(Section 1) puts it in finitely many proper rational subspaces.
Passing to primitive vectors can only decrease the product.
One fixed relation then holds along the ultrafilter, a contradiction.
In dimension one use the product formula.

<a id="signs"></a>

## 2. The two signs and the size of $k$

For $p=2,5$ put $\epsilon_p\in\lbrace-1,1\rbrace$ and
$\xi_p=\epsilon_p d-c$ with the sign chosen so that

$$
 v_p(A+y-\xi_p)\ge 2g-o(g),\qquad
 v_p(y-\xi_p)\ge g-o(g). \tag{4}
$$

Such signs exist by (2). Indeed $(A+y+c)^2-d^2$ is
$G^2 P^2(x^2/b_1^2+y^2/b_2^2)$ and the two factors differ
by $2d$. Also $G\mid A$. Both possible $\xi_p$ are nonzero.

We claim $k=o(g)$. Suppose $k\ge\eta g$ for a fixed $\eta>0$.
Set

$$
 V=P G(\mathcal R-r_2)=A+y+c-(P/b_2)G y>0 .
$$

Then $V\le G^{2+o(1)}/Z$ by the second-coordinate gap, and

$$
 v_p\big(V-\epsilon_p d+(P/b_2)G \xi_p\big)\ge2g-o(g).
$$

Apply (3) to $1,G,V$, using the coordinates at infinity
and $1,G,V-\epsilon_p d+(P/b_2)G \xi_p$ at each $p$.
The product is at most $G^{o(1)}/Z$. All denominators are
small. Hence $V=\lambda G+\mu$ with $\lambda,\mu\in F$.
The last valuation forces $\mu=\epsilon_p d$ and then
$\lambda=-(P/b_2)\xi_p$ at each $p$. In particular the signs
agree. Write them as $\epsilon$ and put $r=\epsilon d-c$.

Since $r\ne0$, this gives $V=G^{1+o(1)}$. In fact
$V=G^{2+o(1)}/Z$ by

$$
 V=P G\frac{r_1^2+r_3^2}{\mathcal R+r_2},
 \qquad r_1=G^{1+o(1)},\qquad
 \mathcal R+r_2=ZG^{1+o(1)} .
$$

These size estimates follow from the four layers and the digit
lengths. Thus $Z/G$ and $\theta=T/G$ belong to $F$, since they
are powers of 10 with exponent $o(g)$.

The identity for $V$ gives $A+y-r=(P/b_2)G(y-r)$. Put
$l=(y-r)/(GT)$. Then

$$
 x=((P/b_2)G-1)l,\qquad y=\theta G^2l+r.
$$

Here $l\in F$. It has bounded real size, small denominator away
from $2,5$ by its definition, and $v_p(l)\ge-o(g)$ by the first
formula since $(P/b_2)G-1$ is a unit. Substituting in the sphere
and canceling the last square gives

$$
 G^2(\theta G l/b_2)^2+2\epsilon\omega\,\theta G l/b_2
      = x^2/b_1^2+y^2/b_2^2 .
$$

This would be a polynomial identity in $G$ over $F$ with
$0=l^2/b_1^2+r^2/b_2^2$ at zero. This contradiction proves
$k=o(g)$. In particular $T,Z,a$ now belong to $F$.

### Equal signs

If both signs are positive, then $20\mid H-y_3$ for large $g$.
Indeed $H-y_3=q(A+y+c-d)/(PG)$, with $q$ integral, so this
follows from (4). The [effective local bound](a1-balanced-windows.md#local)
contradicts $S=o(g)$.

If both signs are negative, put $r=-d-c$,

$$
 t=(y-r)/G,\qquad U=(A+y-r)/G^2>0 .
$$

Both are in $F$ by (4) and their real sizes, since any
denominators away from 2 and 5 come from $r$. Now $T x=GU-t$,
$y=Gt+r$. Equation (2) gives

$$
 G^2 U^2-2dU=P^2(x^2/b_1^2+y^2/b_2^2).
$$

The constant terms have opposite signs. This leaves precisely
the opposite-sign case.

<a id="independence"></a>

## 3. Opposite signs force algebraic independence

We prove that $G,y$ are algebraically independent over $F$.
The argument uses only

$$
 |y|\le G^{1+o(1)},\qquad v_p(y-\xi_p)\ge g-o(g),\qquad
 \xi_2\ne \xi_5,\quad \xi_2,\xi_5\in F . \tag{5}
$$

In (5) the subscripts on $\xi_p$ refer to the two primes.
Suppose the least total degree of a nonzero polynomial relation
is $D$. Consider all monomials $G^i y^j$ with $i+j\le D$.
Write $h$ for the dimension of their relation space. All
monomials of degree below $D$ are independent, so a basis of
their full span is obtained by omitting $h$ monomials of degree
$D$. At infinity take this basis. Its product is at most
$G^{W+o(1)}$ where

$$
 W=\sum_{i+j\le D}(i+j)-hD .
$$

At each prime use $G^i(y-\xi_p)^j$ in the same degree range.
The change of variables is invertible over $F$. Any basis
obtained by omitting $h$ monomials has sum of degrees at least
$W$. Furthermore, if a relation in the shifted variables
contains any term of degree below $D$, one can omit this term
first and then extract a basis. This raises the sum to at least
$W+1$. A sum of degrees $W_p$ gives a local product at most
$p^{-gW_p+o(g)}$ by (5). Thus even one strict increase
contradicts (3).

It follows that every polynomial relation of degree $D$ is
homogeneous in $G,y-\xi_2$ and also in $G,y-\xi_5$. This is
impossible. For a fixed power $G^i$ its coefficient polynomial
in $y$ must be a multiple of both $(y-\xi_2)^{D-i}$ and
$(y-\xi_5)^{D-i}$ of degree at most $D-i$. Hence only the term
$G^D$ can occur, which cannot vanish. This proves independence.

<a id="conic"></a>

## 4. Two bases on the conic

Use indeterminates $t,X,Y$ for $G,A,y$. By (2) there is the
relation

$$
 f=(X+Y+c)^2-aX^2-bt^2Y^2-d^2 .
$$

It is the **only relation up to multiples** over $F$. To see
this, over $F(t)$ the homogenized conic has matrix

$$
 (1,1,c)^{\mathsf T}(1,1,c)-\operatorname{diag}(a,bt^2,d^2).
$$

It is nonsingular since $1-1/a-1/(bt^2)-c^2/d^2\ne0$.
Consequently $f$ is irreducible over $F(t)$ in $X,Y$ and,
since its $X^2$ coefficient $1-a$ is a nonzero constant
($0<a<4/Z^2$), over $F(t,Y)$ in $X$. Section 3 identifies
$F(G,y)$ with $F(t,Y)$, so $f$ is the minimal polynomial up
to scaling. Division in $X$ introduces no denominators in
$t,Y$. Thus every polynomial relation is a polynomial multiple
of $f$.

Consider the 18 monomials

$$
 t^i\cdot (1,X,Y,X^2,XY,Y^2),\qquad 0\le i\le2.
$$

Their only relation is a scalar multiple of $f$, by the separate
degree bounds in $t$ and in $(X,Y)$. At infinity delete $X^2$
from the row $i=0$. The remaining 17 values are independent.
At each prime $p$ replace $Y$ throughout by $W_p=X+Y-\xi_p$
and again delete $X^2$ from the row $i=0$. This gives another
basis over $F$. Indeed the coefficient of $t^0 X^2$ in
$f(t,X,W_p-X+\xi_p)$ is $-a\ne0$.

The following weights are upper exponents of $G$ at infinity
and lower multiples of $g$ in the valuations at 2 and 5,
up to errors $o(1)$ and $o(g)$ respectively. Add $i$ to each
entry in row $i$.

| Place | $1$ | $X$ | $Y$ or $W_p$ | $X^2$ | $XY$ or $XW_p$ | $Y^2$ or $W_p^2$ |
|---|---:|---:|---:|---:|---:|---:|
| $\infty$ | 0 | 2 | 1 | 4 | 3 | 2 |
| $p=2,5$ | 0 | 1 | 2 | 2 | 3 | 4 |

The finite weights use $G\mid A$ and (4). Before the deletion,
each place has total weight $3\cdot12+6(0+1+2)=54$.
The deletion leaves 50 at infinity and 52 at both primes.
The coordinates at infinity are integers of logarithmic height
$O(\log G)$. Thus (3) applies, but its product is at most

$$
 G^{50+o(1)}\,2^{-52g+o(g)}\,5^{-52g+o(g)}=G^{-2+o(1)}.
$$

This rules out opposite signs and finishes the proof of (1).
