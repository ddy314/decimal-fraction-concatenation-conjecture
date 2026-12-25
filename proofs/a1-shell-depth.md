# A1. Exceptional tail depths on both first shells

<a id="result"></a>

## 1. Statement and notation

Take either [first JS shell](a1-contact-windows.md#shells),
with $k+r\ge g+1$, $k+s\ge2g+2$:
$$
 \begin{array}{ll}
 N=\max(r+g+1,s)=2k+1\le4g &\text{on curvature},\\
 N=\max(r+g+1,s)=4g+1,\quad k\ge2g+2 &\text{on radius}.
 \end{array}
$$
Suppose $b=b_1=H-w$, $H=10^h$, $h=2k+r$, $b_2=E=10^\nu$,
$\nu=k-g+s-1$ and $f=v_5(b)<\nu$.
There is **no restriction on $i=v_2(b)$**. Under
[the height inequality (V)](window-torus.md#scope) the union
$$
 \boxed{\quad v_2(b_3)\ge\nu+m-1
        \quad\text{or}\quad v_5(b_3)\ge\nu+m,\qquad m=m_3\quad} \tag{1}
$$
is finite. This includes a unique dyadic maximum at the
**first** block and the near-beta case at the third.
The conclusion is ineffective.

Use $g+1\le\nu$, $0<w\le10^r/2$, $n=n_3=m-g$,
$G=10^g$, $Z=10^k$, $T=10^n$, $P=10b+1$ and
$$
 \begin{gathered}
 d_p=v_p(b_3)-\nu,\quad \ell_p=m-d_p,\qquad
 X=2^{\ell_2}5^{\ell_5},\quad j=b_3/(E2^{d_2}5^{d_5}),\quad v=j/X=u/E,\\
 B=b/(2^i5^f),\quad D=\gcd(B,j),\quad J=j/D,\quad
 \alpha=\log_{10}2,\quad\beta=1-\alpha .
 \end{gathered}
$$
As before $1/10\le u<1$. The four coordinates
$$
 b,\qquad v,\qquad bP/v,\qquad v(1+v)/b \tag{2}
$$
are integral outside 2 and 5 by [C04](common.md#c04).

### An unconditional prefix bound

We use $k$ as scale on a hypothetical infinite sequence.
The [length bounds](a1-boundary-depth.md#bounds) and
[C03](common.md#c03) give $g\asymp k$ and all lengths
$O(k)$, with only finitely many lifts at bounded $k$.
On either shell
$$
 r\le\min(2k-g,3g),\qquad k+g\ge r,\qquad 3k\ge2g+1.
$$
In addition,
$$
 \boxed{\alpha i+\beta f\le r+o(k),\qquad
        \log_{10}B\ge2k-o(k).} \tag{3}
$$
For this step use the [Subspace Theorem](a1-two-denominators.md#subspace)
on $(H,w)$, with coordinate forms at infinity and forms
$H,H-w$ at 2 and 5. The product is $w/(2^i5^f)$.
A fixed linear relation is impossible since $0<w/H<10^{-2k}$.
This proves (3) even if one of the depths reaches $h$.

<a id="low"></a>

## 2. The depth comparison and low tails

Let $`\beta_{\rm word}=E10^m(P+v)`$ be the concatenated
denominator. By [C05](common.md#c05) there is a unique
dyadic maximum. It cannot be at the second block since
$`v_2(\beta_{\rm word})`$ would be smaller than $\nu$.
If it is at the first block, $`v_2(\beta_{\rm word})\ge i`$
by the word equation. Thus the two terms of
$E10^mP+b_3$ must have equal depth and
$$
 d_2=m,\qquad i>\nu+m,\qquad v_2(P+v)=i-\nu-m . \tag{4}
$$
For the last equality the numerator word is odd by
reducedness. If the maximum is at the third block, the
same equation requires $`v_2(\beta_{\rm word})=\nu+d_2`$
and hence $\max(0,i-\nu)<d_2<m$.

At 5, $0<d_5\le m$ by the
[local comparison](a1-contact-windows.md#complement),
which uses only $f<\nu$ there. In particular $X$ is an
integer, and [the complementary divisibilities](a1-contact-windows.md#complement)
give
$$
 j\mid BP,\quad B\mid j(X+j),\quad X>E,\quad
 X^2>B E/(1+1/E). \tag{5}
$$
For $d_5=m$, (4) is impossible since $X> E$.
The [5-adic beta proof](a1-curvature.md#edges) applies
verbatim to either shell. It uses $v_5(P+2v)=n$,
$X=2^{m-d_2}$ and $m-d_2\gg k$, with no condition on
$i$ in the independence or differential argument.
This gives finiteness under (V) for that case.

We may now take $\ell_2=0$ or $1$, $d_5<m$.
The 5-adic depth formulas give two possibilities:
$$
 \begin{aligned}
 &d_5\le g,\quad n\le2g,\quad \ell_5\le g+n/2,\\
 &d_5=d>g,\quad m=3d,\quad \ell_5=2d .
 \end{aligned}
$$
Since $X>E$, both $\ell_5$ and $n$ are $\gg k$.
For $\ell_2=1$ put $t=\max(i-\nu,0)$ and
$$
 M=\min(n,2m-3-2t).
$$
Then $v_2(P+2v)\ge M-1$. Indeed write
$\mathcal L=T(10^{2k+s}x+y)/z$, $\mathcal D=P/v$
for the quantities of [the depth identity (3)](a1-contact-windows.md#complement)
with $(x,y,z)=(a_1,a_2,a_3)$ denoting here the **numerator**
blocks. Their depths are $n,1$. Thus
$v_2(2+\mathcal L+\mathcal D)=2m-3-2t+[i=\nu]$.
Multiplying $2+\mathcal D$ by $v$ gives the bound.
For $\ell_2=0$ set $M=0$.

In both cases, under (V),
$$
 \alpha M\le\log_{10}\operatorname{rad}D+o(k). \tag{6}
$$
This is automatic if $M=o(k)$. Otherwise pass to a
subsequence where $M\gg k$ and use
[the independence test and the common-prime form](a1-js-torus.md#curve)
on (2). The poles at infinity and 5 are distinguished by
$v$, and neither $b$ nor $v$ has a pole at 2. The small
nonzero function at 2 is $P+2v$. In
$d\log b\wedge d\log v$ its use at 2 gives gain
$(M-1)\log 2$, with polar cost at most
$\log\operatorname{rad}D$ outside the three places.

In the low case $M=n$ would give
$\alpha n\le\beta(g+n/2)-\nu+o(k)$ by (6) and $D\le j$.
This contradicts $n\le2g$ and $4\alpha>1$.
If $M<n$, then $i\ge\nu+g+n/2-O(1)$ by its definition
or by (4). Now (3) and (5) require
$$
 \alpha(2g+n/2)
 \le r+o(k)\le 2k-g+o(k)
 \le 2\beta(g+n/2)-\nu-g+o(k)
 \le \beta n-2\alpha g+o(k).
$$
This implies $4\alpha g\le(2\beta-\alpha)g+o(k)$,
contrary to $7\alpha>2$. In particular the endpoint
$n=2g$ does not require a conic estimate here.

<a id="high"></a>

## 3. High tails

It remains to consider $m=3d$, $d>g$. When $i<\nu$ the
[shallow near-beta proof](a1-js-torus.md#result) applies
on the whole of both shells. Suppose $i\ge\nu$. We have
$$
 i+M\ge3d-O(1),\qquad
 \log_{10} j=2\beta d-\nu+O(1). \tag{7}
$$
For $M=n$ this follows from $i\ge g$. For $M<n$, $\ell_2=1$,
use $i=\nu+t$ and $t<m-1$, and for $\ell_2=0$ use (4).

Use the [decimal torus](window-torus.md#scale) of all the
length powers, including $H,E,G,T,Z,10^s,10^N$.
If $b,v$ are independent over the torus, wedge the
[common-prime form](a1-js-torus.md#differential) with its
basis form $\eta_0$. At infinity replace $d\log b$ by
$d\log w$ with multiplier $-w/b$. At 2 use the estimate
as in (6), or the original expression when $M=0$.
Then
$$
 2k+\alpha M
 \le\log_{10}\operatorname{rad}D+o(k)
 \le\min(h-\alpha i,\ 2\beta d-\nu)+o(k).
$$
Consequently $r\ge3\alpha d-o(k)$ and
$2\beta d\ge2k+g-o(k)$. But
$$
 r\le\min(2k-g,3g)\le\tfrac35(2k+g),\qquad
 \frac{3\alpha}{2\beta}>\tfrac35 .
$$
This contradiction gives relative dimension at most one.

### The projective point

Write $x,y,z$ for the three numerators and retain the
[scaled conic and affine equation](a1-js-torus.md#conic):
$$
 \begin{gathered}
 X_1=EGx/b,\quad X_2=Gy,\quad X_3=z/(Tv),\quad
 \rho=EG\mathcal R,\quad C=P+v,\quad A=10bZ,\\
 X_1^2+X_2^2+X_3^2=\rho^2,\qquad
 A X_1+X_2/G+v X_3=C\rho,\\
 y=\lambda(x-10Gb)+10^s(Z^2-C_*),\quad
 \lambda=EZ/H,\quad
 C_*=\tfrac12+10^{-r-1}(1-G^{-1})+\mathcal K10^{-N}.
 \end{gathered} \tag{8}
$$
Here $w/10^r\le1/2<C_*$, $y>L(1-1/(2Z^2))$ with
$L=10EGZ$, and the contact integer $\mathcal K$ is fixed
on a subsequence.

If the projective point were free over the denominator
field, use [the relative conic form (9)](a1-js-torus.md#conic).
The base form is $\eta_0\wedge db$ when $b$ is
transcendental. When $b$ is algebraic use $\eta_0$ if
$v$ is algebraic and $\eta_0\wedge d\log v$ otherwise,
as in [the regular curve proof](a1-wall-curve.md#fibre).
The latter form is regular on the resolved open base since
$v$ is a unit on the generic fibre by (2) and the base form
kills vertical residues.

In decimal logarithms the real gain is at least
$h+k+2g-r-O(1)$ with $db$ and $h+k+2g-O(1)$ otherwise.
The base gains at the two finite places are $\alpha i+\beta f$
with $db$ and zero otherwise. By (3) the combined contribution
is always at least $h+k+2g-r+\alpha i-o(k)$.
The outside cost is at most $`\log_{10}(xJ)`$ by clearing
with $BJ$ as in the linked proof.

The additional finite gains are obtained from
$X_3/(2(C X_2-\rho/G))$.

* At 5 the third coordinate and $\rho$ have depth $g-d$.
  The depths of the terms in the difference are $g-2d$
  and $-d$ respectively. This gives gain $d$ in valuation
  units.
* At 2 for $\ell_2=1$, $X_3,\rho$ have depth $1-n$ since
  $i<\nu+m-1$ and the third block is uniquely deepest.
  The depths in the difference are $g-1$ and $1-m$,
  giving gain $g-1$.
* At 2 for $\ell_2=0$, put $q=i-\nu-m>0$.
  Now $X_3$ has depth $-n$, $X_1,\rho$ have depth
  $-n-q$ and $C$ has depth $q$ by (4). The depths in
  the difference are $g+q$ and $-m-q$. The gain is
  $g+q-1$.

By [the top differential test](window-torus.md#volume),
$x\ll10^{h+g}$ and (6), we need
$$
 k+g-r+\alpha i+\alpha g+\beta d
 \le\log_{10} J+o(k)\le 2\beta d-\nu-\alpha M+o(k).
$$
This is impossible by (7), $k+g\ge r$ and $3\alpha>\beta$.
Thus the projective point is algebraic over the denominator
field. The scale is fixed because $y-\lambda x=10^s(w/10^r-C_*)<0$.

### Excluding the last parameter

Apply [Sections 2 and 3 of the real component argument](a1-wall-curve.md#fibre)
to (2), (8) and the integral numerators. The exclusions
there use precisely these relations, $G>1$ at the sequence,
nonconstancy of $Z$ on the torus, the lower bound on $y$
and coprimality of $b,x$. In particular a free $v$ with
$b$ algebraic would give unbounded positive $v$ at fixed
$b$, violating $A^2+G^{-2}-P^2-2Pv\ge0$. When $b$ moves
on a curve the affine line, split multiplicative group and
two real conjugate ends are all excluded by that proof.

In the two remaining cases, a Laurent polynomial on the
divided decimal torus or a curve with nonreal ends, the
[regular-function estimate](window-units.md#lemma) gives
$$
 -\nu+O(1)=\log_{10}|v|_\infty\ge v_2(v)-o(k)\ge-1-o(k).
$$
This contradicts $\nu>g\asymp k$ and completes the proof.
