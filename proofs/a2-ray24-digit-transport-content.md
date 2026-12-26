# Allowing the common divisor and a skew fourth basis

The [transport isometry](a2-ray24-digit-transport-split.md)
uses the primitive norm pair, hence division by $g=\gcd(X,Y)$.
The size of this common divisor can vary. We include division by
$g$ in the [polynomial contact bound](a2-ray24-digit-transport.md).
There is a sharp threshold involving both the size of $g$ and the
ratio of the two fourth-precision minima. Beyond it one of the
transported coordinates must vanish. After imposing that exact
vanishing the contact obstruction holds again.

The statements about orders are for generic points of the stated
charts. Only the first dichotomy is a numerical statement at each
individual legal solution.

## A pointwise dichotomy

Use $Y=d k+h C$, $C=c z^2$, $h=25 z/2$, $d=A z^2-31$,
$S=816 z^2-31$, $H=C^2/18$, $c=744/5$, $A=2639/4$,
$j=1860$. Write $x_p=-X/g$, $y_p=Y/g$. Let $u_1=(B_1,L_1)$
be a shortest nonzero vector of the root lattice at $H$ in
the metric $V^2=d B^2+L^2$. Put $V_1=V(u_1)$.

At a legal solution exactly one of the following occurs.

* If $L_1 X-B_1Y\ne0$, then
  $$
                  g\le 259 z^2 V_1/H.                         \tag{1}
  $$
* If $L_1 X-B_1Y=0$, then
  $$
      u_1=\pm(x_p,-y_p),\quad Q_H(u_1)=18 S/g^2,\qquad
      5400 z^3 < g V_1 < 6600 z^3 .                           \tag{2}
  $$

In fact $(L_1 X-B_1Y)/H$ is divisible by $g$ by transport.
Cauchy's inequality and $\sqrt{X^2+Y^2/d}<259z^2$ give (1).
In the zero case $(x_p,-y_p)$ belongs to the lattice and is
primitive even in $\mathbb Z^2$. This proves the first assertion
of (2), and the rest follows from the norm identity and
$5400<Y/z^3<5500$, $|X|<135z^2$.

For example, along any sequence with
$g=z^{\gamma+o(1)}$ and $V_1=z^{5/2-\tau+o(1)}$, (1) requires
$\gamma+\tau\le1/2$ and (2) requires $\gamma=1/2+\tau$ on
their respective subsequences. Here $0\le\gamma\le1$ and
$0\le\tau\le1/2$ by $g^2\mid S$ and the
[fourth-precision estimates](a2-ray24-fourth-sieve.md).
The larger basis vector of a reduced basis has length
$z^{5/2+\tau+o(1)}$ by the determinant.

## Orders at the two intersection points

Let $\mathcal A$ be the coordinate ring of the three frames
in the polynomial contact bound with $z$ inverted. Write $w$
for the balanced real weight, $w_\tau$ for the skew weight and
$v_+,v_-$ for the two decimal orders. Denote the residual degree
of the fourth matrix by $m$. In the base surface the equations
$$
                         X=Y=0                                \tag{3}
$$
give two points, at the two roots of $S$. There $k=C/h\ne0$,
and $X,Y$ are parameters since $Y^2-dX^2=C^2 S$ and $S$
has simple roots. For $P\in\mathcal A$ nonzero, let $n$ be
the smaller vanishing order in these two parameters at the two
points, with the other frame parameters free. In particular
$P\in(X,Y)^a$ implies $n\ge a$.

**Intersection estimate.** One has
$$
  2w(P)-v_+(P)-v_-(P)\ \ge\ \max(m,n).
                                                                    \tag{4}
$$
If the fourth matrix is absent, the right side can be replaced
by $2n$.

**Proof for one homogeneous fourth row.**
Use the normalized polynomial and the generators
$T,x,y,B,L,V,W,D,G$ of the
[single-row calculation](a2-ray24-digit-transport.md#the-sharp-calculation-for-a-single-fourth-row).
Here $x=k/z$, $y=X/z^2$ and $T=\sqrt{-31}/z$. In particular
$x,y$ in this calculation are distinct from $x_p,y_p$.
Let $p$ be the maximum pole of the normalized polynomial at
the two decimal signs, so
$$
        r=2p+3m=2\big(w(P)-\min(v_+(P),v_-(P))\big).
$$
The filtered elimination there gives a representative of pole
weight at most $p$ in those nine generators. For each monomial
define its cost to be twice its pole weight plus three times its
row degree. Thus every cost is at most $r$.

Write $h_0=j/c$, $x_*=c^2/j$, $u=x-x_*$. Restrict to the family
$$
 y=\alpha u,\quad T^2=\frac{y^2-2jx+c^2-Ax^2}{x^2},\qquad
 B=x b,\quad L=y b+l .
$$
The parameters $\alpha,b,l$ are free. This is a generic change
of variables away from $u x=0$. At $u=0$ the two signs of $T$
are the two points (3), where $T^2=-816$. The normalized
polynomial has order at least $n$ in $u$ on both signs.
Substitution gives
$$
 \begin{aligned}
 V&=-xl, & W&=j u b+y l,\\
 D&=l^2+2yl b+(2jx-c^2)b^2,&
 G&=-\frac{y^2-j u}{x}l-j y b .
 \end{aligned}
$$
Separate the even and odd parts in $T$, removing the unit $T$
from the latter. Both resulting functions have order at least $n$
at $u=0$ and at least one is nonzero. The following table lists
each generator's cost minus row degree, its possible denominator
exponent at $x=0$ and its growth degree as $x\to\infty$.
$$
\begin{array}{c|rrrrrrrrr}
 &T^2&x&y&B&L&V&W&D&G\\ \hline
 \text{cost minus row degree}&4&2&4&2&4&0&0&0&2\\
 \text{denominator exponent at most}&2&0&0&0&0&0&0&0&1\\
 \text{growth degree at most}&0&1&1&1&1&1&1&1&1
\end{array}
$$
Thus each nonzero part has denominator dividing
$x^{\lfloor(r-m)/2\rfloor}$ and growth degree at most
$m+\lfloor(r-m)/2\rfloor$. Its numerator after clearing this
denominator has degree at most $r$. Since $x_*\ne0$, it follows
that $n\le r$. Also $m\le r$ by the nonnegative first row
of the table. Apply the result to the product with the transform
under $(X,L)\mapsto(-X,-L)$, which exchanges the two decimal
orders and preserves the two intersection orders. This gives (4).

**Improvement without fourth rows.** In this case the normalized
representative uses only $T,x,y$, of weights $1,1,2$.
Replace $x$ by $x_*+u$ and put $Z=T^2+816$. Then
$$
                         y^2=Z x^2-h_0^2 u^2 .
$$
After reducing the powers of $y,T$, the terms are
$u^a Z^b y^e T^f$ with $e,f\in\{0,1\}$ and
$a+2b+2e+f\le p$. At each point (3), $u,y$ are local parameters.
Separate the two parities in $T$ as before. For fixed $f$,
the leading homogeneous forms are proportional to
$$
                      u^a (y^2+h_0^2 u^2)^b y^e .
$$
These are linearly independent by the two parities in $y$ and
the invertible substitution $y^2\mapsto y^2+h_0^2 u^2$ in
the polynomial ring in $u,y^2$. Hence $n\le p$.
Taking the product with the sign transform proves the stronger
bound.

**Returning to all frames.** The projection to one homogeneous
row, translation of the third row and Gaussian weight projection
in the [frame argument](a2-ray24-digit-transport.md#keeping-the-determinant-and-the-lower-frames)
preserve the lower bound on $n$. All are interpolations of changes
of variables regular along the two generic fibers of (3), since
$z,k$ are units there. The Gaussian conjugate product doubles
the lower bound, as it permutes the points. The same operations
retain the residual fourth degree until that product doubles it.
This proves both assertions for the original ring.

## The common divisor as a varying parameter

Adjoin an independent $g$ with real weight $\gamma$ and free
unit value at each decimal branch. Allow Laurent powers of $g$
and division by $S$, subject to the following regularity tests.

1. When $g$ is a free unit require regularity at every generic
   component above $S=0$.
2. At both points (3) substitute $X=g a$, $Y=g b$ for independent
   $a,b$, with free remaining frame parameters. Require no pole
   as $g\to0$.

These tests cover the polynomial ring in the original entries,
$g,X/g,Y/g,S/g^2$ and all forward transported entries, including
the powered bases. Inverses are allowed in combinations meeting
the same tests. The second test incorporates the simultaneous
divisibility of $X,Y$ by $g$.

Write a nonzero expression as $F=\sum_i g^i P_i$. By the
[reduced-fiber argument](a2-ray24-digit-transport-split.md#the-three-transported-frames-and-generic-divisibility)
the first test gives $P_i\in\mathcal A$ coefficientwise.
The second gives $n(P_i)\ge\max(0,-i)$ for every nonzero term.
Indeed the terms of total degree $l$ in the local expansion in
$X,Y$ contribute homogeneous forms of degree $l$ in $a,b$
to the coefficient of $g^{i+l}$. Distinct $i$ cannot cancel at
a fixed exponent because these degrees differ.

Let $m_i$ be the residual fourth degree of $P_i$ and use
$w_{\tau,\gamma}$ for the resulting real weight. The generic
leading value of $g/z^\gamma$ is free at infinity. Hence by
(4) and $w_\tau(P_i)\ge w(P_i)-\tau m_i$,
$$
 \boxed{
 2w_{\tau,\gamma}(F)-v_+(F)-v_-(F)
 \ \ge\ \max(m_i,-i)-2\tau m_i+2\gamma i
 }                                                               \tag{5}
$$
for **every** nonzero coefficient. If $\tau+\gamma\le1/2$ the
right side is nonnegative. In the strict interior
$0<\gamma$, $\tau+\gamma<1/2$ it is positive unless $i=m_i=0$.
The [balanced classification](a2-ray24-digit-transport.md#removing-all-balanced-cases)
then leaves only a constant times a power of $z$ if both decimal
orders reach the real weight. The threshold is sharp. The expression
$$
                     (L_1 X-B_1 Y)/(H g)
$$
has orders zero and weight $1/2-\tau-\gamma$.

## After the forced zero

In case (2) impose $u_1=(x_p,-y_p)$, adjusting signs to keep
the determinant. Use a free second row with that determinant
and the same real weights as before. At the generic decimal
branches its first entry is free and the other is determined.
Use the two regularity tests above on this specialized chart.
In the second test the prescribed row is $(-a,-b)$, so its
first entry is generically a unit. For $1/2\le\gamma\le1$ and
$\tau=\gamma-1/2$ the bound
$$
               v_+(F)+v_-(F)\le2w_{\tau,\gamma}(F)             \tag{6}
$$
holds again for every nonzero expression on this chart.

To prove this, translate the second row by a constant multiple
of the prescribed first row, and extract the highest nonzero
coefficient in the translation parameter. Interpolation preserves
both regularity tests and the decimal lower bounds. It cannot
raise the real weight, since the first row is no larger than the
second. The top coefficient is independent of the second row,
as the determinant fiber is an affine line in the direction of
the first row. Before the two regularity tests it has denominators
only from $z,g,S$. Indeed on $X\ne0$ one can solve the determinant
for the second entry, and on $Y\ne0$ for the first. These two
charts cover after inverting $S$ because $Y^2-dX^2=C^2 S$.

Apply the no-fourth-row improvement of (4) to this coefficient.
In place of the right side of (5) it gives
$2\max(0,-i)+2\gamma i\ge0$ for all $i$. This proves (6).

Combining (1)–(6) rules out a strict generic gain throughout
the admissible scaling range, including the range where one must
first impose an exact parallelism. It leaves open exceptional
cancellations at particular integral bases, prime-dependent
choices of components, and coefficients that use changing digits.
It does not exclude an isolated legal solution.

The [checker](../checks/ray24/digit_agent_transport_content.py)
verifies the substitutions, the degree table, the common-divisor
identities and the bounds in the pointwise dichotomy.
