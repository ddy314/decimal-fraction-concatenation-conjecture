# A1. Finiteness along three JS boundaries

<a id="bounds"></a>

## 1. Results

Use $`d_{\rm layer}=2`$, $g,k,r,s\ge1$, $h=2k+r$,
$N=\max(r+g+1,s)$ and $b_1=10^h-w$ as in
[the boundary calculation](a1-contact-windows.md).
The bounds below are **absolute but ineffective**.

| Boundary | Hypotheses | Conclusion |
|---|---|---|
| First contact wall | $k+r=g$, $k+s\ge2g+2$, $N\le2k$ | $g\ll r$ |
| First radius shell | $N=4g+1$, $k\ge2g+2$ | $k\ll g$ |
| First curvature shell | $N=2k+1\le4g$, $k+r\ge g+1$, $k+s\ge2g+2$, $b_2$ a power of 10 | $k\ll r$ |

In fact on the radius shell **with $b_2$ a power of 10** we have
$k\ll r$. Without that restriction the assertion $k\ll g$
includes the entire fifth slot. Thus there are only finitely many
lifts on the wall at any fixed $r$, or on the radius shell at any
fixed $g$. On the stated part of the curvature shell there are
only finitely many at any fixed $r$. Indeed the bounds control
$m_1,m_2$, and then [C03](common.md#c03) bounds $n_3$.

The essential step deals with the 2-adic near-beta case
$d_2=m_3-1$, $d_5>g$. We use both complementary divisors in
[(14)](a1-contact-windows.md#shells) at the **same** prime.
In their product the quadratic term is known exactly. This
gives twice the local precision in one linear form.

### Sequences to exclude

Let $L$ tend to infinity on a putative counterexample sequence.
We give the reductions to the common situation in Section 3.
They will always yield

$$
 h=2L+o(L),\qquad r=o(L),\qquad g\le L+o(L),\qquad
 b_2=10^\nu,\qquad L-o(L)\le\nu=O(L).
$$

Write $b=b_1$, $A=2^{v_2(w)}5^{v_5(w)}$, $B=b/A$,
$P=10b+1$. Since $1\le w<10^r$, the prefix depths are less
than $\nu$ and $B$ is prime to 10. Write $d=d_5$, $U=25^d$,
$X=2U$, $j$ for the part of $b_3$ prime to 10. The high
near-beta conditions to be used are

$$
 \begin{gathered}
 m_3=3d,\quad d>g,\quad d=O(L),\quad
 u=\frac{10^\nu j}{2U}\in[1/10,1),\\
 j\mid BP,\qquad 2^{3d-g-1}\mid j+PU .
 \end{gathered} \tag{1}
$$

<a id="product"></a>

## 2. A product of the two complementary congruences

We use the [small-coefficient Subspace Theorem estimate](a1-two-denominators.md#subspace)
with scale $10^L$. The field $F$ consists of rational sequences
of logarithmic height $o(L)$ along a nonprincipal ultrafilter.
The estimate also applies when the common denominator outside
$2,5$ is small and the full denominator has logarithmic height
$O(L)$. Indeed multiplication of the vector by powers of 2
and 5 clears these two primes without changing the product over
the three places. Here $w,A$ belong to $F$.

Let $`\alpha=\log_{10}2`$, so $0.300<\alpha<0.302$. Put

$$
 H=10^h,\qquad z=j/U,\qquad z'=U BP/j,\qquad n=3d-g-1 .
$$

We claim

$$
 d\ \le\ \max\left(h,\frac{4h}{15\alpha}+\frac g3\right)+o(L).
 \tag{2}
$$

Suppose this fails by a fixed positive multiple of $L$. The
following seven coordinates are linearly independent over $F$,

$$
 1,\ H,\ H^2,\ z,\ Hz,\ z',\ Hz'.
$$

In fact their 5-adic valuations are
$0,h,2h,-2d,h-2d,2d,h+2d$. Since $d-h$ is at least a positive
multiple of $L$, every two differ by at least a positive multiple
of $L$. Thus no nontrivial linear combination with small
coefficients can cancel its unique term of least valuation.

Use the coordinates themselves at infinity and at 5. At 2 use

$$
 1,\ H,\ H^2,\ H(z+P),\ z'+B,\ H(z'+B),\ (z+P)(z'+B).
$$

These are linear forms in the seven coordinates. In particular

$$
 (z+P)(z'+B)=Bz+Pz'+2BP,\quad
 B=(H-w)/A,\quad P=10H+1-10w.
$$

They constitute a basis. The last form is the only one involving
the unshifted $z$, with nonzero coefficient $-w/A$.
After dropping it, the remaining three forms after $1,H,H^2$
have independent terms $Hz,z',Hz'$.

By (1), $v_2(z+P)\ge n$. Also $z'+B=(B/z)(P+z)$ with $B,z$
2-adic units. Thus in addition to the powers of $H$ the sum of
the finite weights at 2 gains $5n$, including **$2n$ in the
last form**. All the powers of $H$ cancel across the three places.
The powers of $U$ in $z,z'$ cancel as well. Since $zz'=BP$ is
a unit at 5, the full product is at most

$$
 (BP)^2 2^{-5n}<10^{4h+2-5\alpha(3d-g-1)}.
$$

This contradicts the Subspace Theorem estimate, proving (2).
In particular $d\le(19/9)L+o(L)$, and if $g\le L/2$ we have
$d\le2L+o(L)$.

<a id="single"></a>

### The small divisor at the remaining depths

There is a complementary lower bound. If
$|j-2U/10^\nu|\ll U10^{-\nu-a}$ for some $a\ge0$, then

$$
 (2-5\alpha)d-\nu-a+\alpha g\ge-o(L). \tag{3}
$$

In particular $a=0$ is always allowed by (1).
Use the four coordinates

$$
 U10^{-\nu},\quad U,\quad HU,\quad j .
$$

The first three are independent over $F$ by their real sizes.
Their 5-adic valuations are all at least $2d-\nu$, which is a
positive multiple of $L$ or more, since $10^\nu\le2U$ and
$\nu\ge L-o(L)$. The last coordinate is a 5-unit, so the four
are independent. Keep the first three at every place. Use
$j-2U10^{-\nu}$ at infinity, $j+PU$ at 2 and $j$ at 5.
The first three coordinates are $S$-units for $S=\lbrace2,5\rbrace$,
so their total contribution is 1. The product is therefore

$$
 \ll U10^{-\nu-a}2^{-(3d-g-1)}
 \ll 10^{(2-5\alpha)d-\nu-a+\alpha g}.
$$

This proves (3).

<a id="applications"></a>

## 3. Application to the boundaries

### Contact wall

Suppose $r=o(g)$ and take $L=g$. On the
[wall](a1-contact-windows.md#wall), $h=2g-r$,
$g+1\le\nu\le2g-3r-1$. In particular both prefix depths
$v_2(w),v_5(w)$ are below $\nu$. The 5-adic beta case is
impossible, and the [regular bound](a1-contact-windows.md#regular)
and [low near-beta bound](a1-contact-windows.md#near) would
each give $g<10r$. This leaves precisely (1), with $d=O(g)$
by $j\mid BP$ and $2U\le10^{\nu+1}j$.

Here the [wall interval](a1-contact-windows.md#wall) gives
$1-u<0.471\cdot 10^{-a}$ with $a=2k-s=2g-3r-\nu-1\ge0$.
Thus $\nu+a=2L-o(L)$. By (2), the left side of (3) is at most

$$
 \left(\frac{19}{18}-2+0.302\right)L+o(L),
$$

a contradiction.

### Radius

First assume $b_2$ is a power of 10 and $r=o(k)$, and set $L=k$.
Since $\max(r+g+1,s)=4g+1$, we have $r\le3g$. Here
$h=2k+r$ and $\nu=k-g+s-1$. If $s=4g+1$ then
$\nu=k+3g$. Otherwise $r=3g$, so $g=o(k)$ and
$\nu=k+o(k)$. In either case $\nu=k+3g+o(k)$.
The [shallow-prefix result (13)](a1-contact-windows.md#shallow)
gives (1). Since $g\le L/2$, (2) gives $d\le2L+o(L)$.
At $a=0$ the left side of (3) is at most

$$
 (3-10\alpha)L-(3-\alpha)g+o(L).
$$

This is impossible since $10\alpha>3$.

Finally, if $k\ll g$ failed on the whole shell we could take
$g=o(k)$. Then $r\le3g=o(k)$ and $s\le4g+1\le k+g+1$.
[JS4](a1.md#a1-04) forces $b_2$ a power of 10, returning to
the case just excluded.

### Curvature

Assume $b_2$ is a power of 10, $r=o(k)$ and $L=k$.
Then $g\le k+r-1\le L+o(L)$, $r+g+1<2k+1$ eventually,
$s=2k+1$ and $\nu=3k-g\ge2L-o(L)$.
For $k\ge g$, [(13)](a1-contact-windows.md#shallow) gives (1)
directly. If $k<g$, then $g=k+o(k)$, $\nu=2k+o(k)$.
We check that the same conclusion still holds along this sequence.

The [depth comparison](a1-contact-windows.md#complement) applies.
The argument excluding $d_5=m_3$ in the proof of (13) uses
$X^2>10^{2\nu}$ and
$604(h+1+0.698g)<1490\nu$, both still valid here.
If $d_5>g$, the two regular high equations
$m_3=3d_2-1=3d_5$ are incompatible, and $d_2\le g$
would give $m_3\le3g$. Thus we have (1).

If $d_5\le g$, the same depth comparison gives $n_3\le2g$
and $d_2,d_5\ge n_3/2$, including $d_2=m_3-1$. Hence both
$m_3-d_2$ and $m_3-d_5$ are at most $2g$. In the notation
of that comparison,

$$
 10^\nu<X=2^{m_3-d_2}5^{m_3-d_5}\le10^{2g}.
$$

Each exponent is therefore $2k+o(k)$. Write $X=(p/q)10^h$
with small positive integers $p,q$. Also $j<X/10^\nu$ is small.
But $B\mid j(X+j)$ and $10^h\equiv w\bmod B$ give

$$
 B\mid j(pw+qj).
$$

This is a positive integer of size $10^{o(k)}$, whereas
$B=10^{2k+o(k)}$. This completes the reduction to (1).
Now (2) and (3) with $a=0$ contradict $\nu\ge2L-o(L)$
exactly as on the wall.

The argument leaves open the proportional ranges and the
general impure second denominator on the curvature shell.
