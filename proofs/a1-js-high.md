# A1. An affine conic on the high JS shells

<a id="result"></a>

## 1. Range and notation

Assume [the truncated height inequality (V)](window-torus.md#scope).
Take either [first JS shell](a1-contact-windows.md#shells), with
$k+r\ge g+1$, $k+s\ge2g+2$,
$$
 \begin{array}{ll}
 N=\max(r+g+1,s)=2k+1\le4g &\text{on curvature},\\
 N=\max(r+g+1,s)=4g+1,\quad k\ge2g+2 &\text{on radius}.
 \end{array}
$$
We consider $b_2=10^\nu$ and $n=n_3>2g$.
The [shorter 5-part](a1-js-shells.md#result) is already finite,
so we may take $v_5(b_3)\ge\nu$.

We prove **finiteness** of
$$
    v_2(b_3)\ge \nu+m_3-1
    \qquad\text{or}\qquad
    v_5(b_3)\ge \nu+m_3
$$
on these high shells. In particular the hypothesis
$v_5(b_1)<\nu$ from the [earlier exceptional depth theorem](a1-shell-depth.md#result)
is unnecessary here. The result is ineffective.

For ordinary depths we prove algebraicity of the projective
point over the denominators and the decimal powers. If the
denominators are dependent over the decimal torus, we exclude
the Laurent case and prove the two simultaneous depth bounds
[(13)](#circle) on the remaining nonreal curve. We also give
a restriction on low 5-adic depth in the independent case
[below](#independent).

We work in [sequence fields](window-torus.md#scale) at scale $k$
and use the [prefix estimates](a1-shell-depth.md#result). Write
$x,y,z$ for the three numerators. With logarithms in base ten put
$$
 \begin{gathered}
 m=m_3=n+g,\quad h=2k+r,\quad \nu=k-g+s-1,\quad
 H=10^h,\quad E=10^\nu,\quad G=10^g,\quad Z=10^k,\quad T=10^n,\\
 L=10EGZ=10^{2k+s},\qquad b=b_1=H-w,\qquad P=10b+1,\\
 i=v_2(b),\qquad f=v_5(b),\qquad
 \alpha=\log 2,\qquad\beta=\log 5,\qquad
 \chi=r-\alpha i-\beta f .
 \end{gathered}
$$
In particular
$$
 \begin{gathered}
 g\asymp k,\qquad g+1\le\nu,\qquad
 r\le\min(2k-g,3g,k+g),\qquad
 0<w\le10^r/2,\qquad\chi\ge-o(k),\\
 B=b/(2^i5^f),\qquad \log B=2k+\chi+O(1).
 \end{gathered} \tag{1}
$$
All lengths are $O(k)$. Bounded $k$ gives finitely many lifts.
The decimal torus $\mathbb T$ includes the length powers above
and $10^N,10^s$. Write $F$ for the small field and $\eta_0$
for the wedge of the logarithmic differentials of a torus basis.
We use
$$
 \begin{gathered}
 d_p=v_p(b_3)-\nu,\qquad a_p=m-d_p,\qquad X=2^{a_2}5^{a_5},
 \qquad v=\frac{b_3}{10^{m+\nu}}=\frac jX,\quad (j,10)=1,\\
 1/10\le Ev<1,\qquad X>E,\qquad D=\gcd(B,j),\qquad J=j/D .
 \end{gathered}
$$
By [C04](common.md#c04) the four functions
$$
           b,\quad v,\quad bP/v,\quad v(1+v)/b \tag{2}
$$
are integral outside $S=\lbrace\infty,2,5\rbrace$. The same is
true of $x,y,z$. The [affine and scaled equations](a1-js-shells.md#cancellation)
are
$$
 \begin{gathered}
 a=Ex/b,\quad Y=z/(GT),\quad W=Y/v,\quad R=E\mathcal R,
 \quad U=R-W,\quad A=10bZ,\quad C=(Lx+y)/G,\\
 R^2=a^2+y^2+W^2,\qquad (P+v)R=Aa+y/G+vW=C+Y,\\
 y=\lambda x+c,\qquad \lambda=EZ/H,\qquad
 c=10^s(w/10^r-C_*),\\
 C_*=\tfrac12+10^{-r-1}(1-G^{-1})+\mathcal K10^{-N}.
 \end{gathered} \tag{3}
$$
Here $\mathcal K$ is fixed on a subsequence, $c<0$ and
$y>L(1-1/(2Z^2))$.

<a id="depth"></a>

## 2. The high depths

Write $t_2=\max(i-\nu,0)$ and $t_5=\max(f-\nu,0)$.
The [dyadic comparison](a1-shell-depth.md#low) and
[high-depth calculation](a1-js-shells.md#result) give $0<d_2\le m$
and $a_2\le 2m/3$. When $a_2\ge2$ we have
$$
 d_2>g,\qquad m=3d_2-2t_2-1+[i=\nu]. \tag{4}
$$
We first dispose of $d_5\ge m$ without any restriction on $f$.
In this case $X\le2^{2m/3}$, so $m>3\nu/(2\alpha)$, and
$f<\nu+m$ by (1). If $d_5>m$, the unique maximum at the third
denominator exceeds the depth $\nu+m$ of the denominator word,
which is impossible. Thus $d_5=m$. In particular $a_2\gg k$.
We have $v_5(P+2v)\ge n$. To verify this, both $W$ and $R$
have depth $-m$ at 5 by reducedness and the unique maximum.
The depth of $a^2+y^2$ is at least $-2t_5$, so
$$
       v_5\big((R/W)^2-1\big)\ge 2(m-t_5).
$$
This is at least $n$. Indeed $X$ is now an integer, so
$B\mid j(X+j)$ by (2), whence $X^2>BE/(1+1/E)$.
Using $r\le3(2k+g)/5$ and (1) gives
$$
 2t_5\le \frac{6(2k+g)}{5\beta}+o(k)
 <\frac{3(2k+\nu)}{4\alpha}-o(k)\le m.
$$
The word gives $R/W=(v+C/W)/(P+v)$ with $v_5(C/W)=n$.
Its denominator is a unit since $v$ is a unit and $R/W$
is a unit. The option $R/W\equiv1\bmod5$ contradicts $5\nmid P$.
Thus $R/W\equiv-1\bmod 5^n$, as asserted.
The [independence and common-prime argument](a1-curvature.md#edges)
now gives $\beta n\le\log j+o(k)\le\alpha m-\nu+o(k)$,
impossible since $\beta>\alpha$ and $\nu\ge g$.

Hence $0\le d_5<m$. As in the
[low-tail comparison](a1-shell-low.md#result), at 5 the third
maximum is unique except possibly for $f=\nu$, $d_5=0$.
In every case $R,W$ have depth $-d_5$ by the word and
reducedness, and $v_5(C)=-g$. Put $Q=a^2+y^2$. From
$$
 (P+v)U=C-PW,\qquad Q=U(R+W)
$$
we obtain
$$
 \begin{aligned}
 v_5(Q)&\ge n-2d_5 &&(d_5\le g),\\
 v_5(Q)&= m-3d_5 &&(d_5>g).
 \end{aligned} \tag{5}
$$
Indeed $U$ has depth at least $a_5-g$ in the first case and
exactly $a_5-d_5$ in the second. Both are strictly greater
than $-d_5$. Consequently if $f\ne\nu$, then
$$
 d_5>g,\qquad m=3d_5-2t_5, \tag{6}
$$
since the unequal prefix depths give $v_5(Q)=-2t_5$.
It follows from (4), (6) and the
[exceptional depth theorem](a1-shell-depth.md#result) for $f<\nu$
that $\max(i,f)\ge\nu$ outside a finite set.

<a id="affine"></a>

## 3. An affine version of the conic differential

We claim the projective point $[a:y:W:R]$ is algebraic over
$F(\mathbb T,b,v)$. This holds even for $b,v$ independent
over the decimal torus. Assume the point is free. As base
use a resolution of the locus of (2) over the torus.
Choose the following regular base form $\eta$.
$$
 \begin{array}{c|c}
 \text{independent variables over the torus}&\eta\\ \hline
 b,v & \eta_0\wedge db\wedge d\log v\\
 b\text{ with }v\text{ algebraic over }F(\mathbb T,b)
     &\eta_0\wedge db\\
 v\text{ with }b\text{ algebraic over }F(\mathbb T)
     &\eta_0\wedge d\log v\\
 \text{neither} &\eta_0
 \end{array}
$$
In the first line a divisor with $v=0$ has $b=0$ or $b=-1/10$
by (2), so $db$ kills its residue. In the third line $v$ is
a unit on the generic fibre by (2) and the torus wedge kills
all vertical residues.

Define
$$
 \Delta_1=(P+v)a-AR,\qquad \Delta_2=(P+v)y-R/G,\qquad
 \Delta_3=(P+v)W-vR.
$$
Multiply the [projective form with first-coordinate pole](a1-js-torus.md#conic)
by $a$. The result, up to signs, is the nonzero top form
$$
 \begin{aligned}
 \Omega
 &=\eta\wedge\frac{W\,da-a\,dW}{2\Delta_2}
  =\eta\wedge\frac{y\,dW-W\,dy}{2\Delta_1}\\
 &=\eta\wedge\frac{a\,dy-y\,da}{2\Delta_3}.
 \end{aligned} \tag{7}
$$
Indeed the cross product of $(a,y,W)$ with its differential
is parallel to $(\Delta_1,\Delta_2,\Delta_3)$ by the sphere and
the word after wedging with $\eta$, since the base form kills $db,dv$ and differentials of
the torus powers. The projective solution determines the
affine scale by $y-\lambda x=c\ne0$.

### No outside cost

Take a resolution over the affine locus including $x,y,z$,
also resolving the projective map. Remove $b=x=0$ and
$v=z=0$. This costs $o(k)$ in the
[differential test](window-torus.md#volume) by reducedness
of $x/b,z/b_3$, as in the
[common-locus argument](a1-js-shells.md#unit). At good primes
outside $S$ the local heights of the two pulled back ideals
are zero. The errors from the small base and affine
denominators have total size $o(k)$.

We check regularity of (7) on the resulting open model.
When $b,v$ are units the three affine coordinates and $R$
are regular, the last by the sphere and normality. The
[relative residue calculation](window-torus.md#conic)
bounds the projective pole by the first-coordinate hyperplane.
Indeed the rank hypotheses hold by the same hyperplane
restriction as in [the original conic calculation](a1-js-torus.md#conic).
The factor $a$ cancels this pole. In a projective chart
with coordinate $X_j$ used for normalization one has
$a=(a/X_j)X_j$ with $X_j$ regular, even if the entire
affine vector vanishes on a divisor.

It remains to check three types of divisors. In (7) one may
use $`da=E\,dx/b`$ and $dW=dY/v$ after wedging with $\eta$.

* If $b=v=0$ on the divisor then $Y$ is a unit, $R$ is
  regular by the word, and $v\Delta_3$ restricts to $Y$.
  The third expression is regular since $v/b$ is regular
  by (2).
* If $b=0$ but $v$ is a unit then $v=-1$ on the divisor.
  Now $x$ is a unit and $W$ is regular. The sphere makes
  $bR$ a unit, so $b\Delta_2$ is a unit. Use the first
  expression.
* If $v=0$ but $b$ is a unit then $P=0$ on the divisor
  and $Y$ is a unit. This time $vR$ is a unit by the
  sphere and $v\Delta_2$ is a unit. Again the first
  expression is regular.

This proves the assertion. In particular no estimate on
the size of the factor $BJ$ clearing the projective
coordinates is needed.

<a id="gains"></a>

### Gains at the three places

At infinity, $a\asymp EG$, $y\asymp R\asymp EGZ$,
$W\asymp E/G$ and $|\Delta_1|\gg bZR$. Use the second
expression in (7) with $d\log(W/y)$. The gain apart from
the base form is $h+k+g-\nu-O(1)$. With $db$ in the
base form we use $db=-dw$ in the wedge at infinity
and $`db=b\,d\log b`$ at both finite places. The net loss
from the base is at most $\chi+O(1)$, also without $db$
up to $o(k)$ by (1).

At $p=2,5$ we can use either of
$$
        v_p(aW/\Delta_2),\qquad v_p(yW/\Delta_1) . \tag{8}
$$
We prove a gain of at least $g+\nu-v_p(b)-O(1)$ in
valuation units, except for a possible loss of $\nu+o(k)$
at 2 in one case below.

At 5, the depths in $\Delta_2$ are $-a_5,-g-d_5$.
If $2d_5>n$ the first choice gives $g+v_5(a)$.
If $2d_5<n$ the same choice gives $m-2d_5+v_5(a)$,
which is larger. At equality necessarily $f\ge\nu$ by
(6). Thus $v_5(a)=-t_5$. The first term in $\Delta_1$
leads since the second has depth higher by
$1+f+k+t_5+m-2d_5>0$. The second choice then gives
$m-2d_5+t_5\ge g$.

At 2, for $a_2=0,1$ use the
[two exceptional formulas](a1-shell-depth.md#high) in the
first choice. They give at least $g+v_2(a)-O(1)$.
Otherwise the depths in $\Delta_2$ are $-a_2,-g-d_2$
and the previous comparison works for $2d_2\ne n$.
At equality with $i\ge\nu$ use the same $\Delta_1$
calculation as at 5.

It remains to consider $2d_2=n$, $i<\nu$. By (4)
$$
          d_2=g+1,\qquad n=2g+2,\qquad a_2=2g+1.
$$
Here $f\ge\nu$ by (4), (6), hence
$2k\ge g+\beta\nu-o(k)$. We show that $1-b/H,v$
are dependent over $F$. Otherwise the
[normalized plane differential](a1-js-polynomial.md#plane)
gives $2k\le\log j+o(k)$. Since $a_5\le2g+2$ when
$d_5>g$, this requires $d_5\le g$, $f=\nu$, and
$$
      \beta(n-2d_5)\ge 4k+2\nu-4g-o(k).
$$
But $y$ must be transcendental over $F(\mathbb T,b)$.
Otherwise (3) makes $x$ algebraic too, and
$$
            (P+2v)U^2-2CU+P Q=0 \tag{9}
$$
determines $U$ algebraically from the prefix and $v$.
The [plane test with $dQ$ at 5](a1-js-shells.md#independent)
using (5) gives
$$
     \beta(n-2d_5)\le\chi+s+o(k)\le k+\alpha\nu+o(k).
$$
Its unit coefficient condition follows from
$k+r-\nu\ge k-\alpha\nu-o(k)\gg k$ by (1) and
$2k\ge g+\beta\nu-o(k)$. The last two bounds contradict
$3k+(2-\alpha)\nu-4g\gg k$, by the same inequalities.

If $b,v$ are both algebraic over the torus, they are
Laurent polynomials in divided decimal powers by
[the finite-cover argument](window-torus.md#covers).
Then $i=f+o(k)$, so $i\ge\nu-o(k)>0$ and $x$ is odd.
The calculation of $\Delta_1$ at $2d_2=n$ still works
with $i-\nu$ in place of $t_2$, giving at least $g-o(k)$.

Otherwise the [fixed plane construction](a1-js-shells.md#dependent)
applies. Its proof for the polynomial curve uses only (2)
and exponential smallness of $1-b/H,v$ at infinity.
In particular
$$
         v_2\big(1+G^2(A^2-P^2-2Pv)\big)\le o(k).
$$
From $\sum\Delta_j^2=(A^2+G^{-2}-P^2-2Pv)R^2$ and
$a\Delta_1+y\Delta_2+W\Delta_3=0$, one of $\Delta_1,\Delta_2$
has depth at most $-g-d_2+o(k)$, since $W$ is uniquely
shallowest. Thus (8) gives at least $g-o(k)$, proving
the asserted bound including the allowed loss.

Adding the three contributions gives at least
$$
       h+k+g-\nu-\chi+g+\nu-\alpha i-\beta f
          -\alpha\nu-o(k)=3k+2g-\alpha\nu-o(k).
$$
This is positive by a fixed multiple of $k$ since $\nu\le3k$
on either shell. It contradicts (V) by the differential test.
This proves the claim, and $c\ne0$ fixes the affine scale.

<a id="exceptional"></a>

## 4. Both exceptional dyadic depths are finite

We continue with $n>2g$ and allow arbitrary first-block depths.
We show that $a_2=0,1$ give only finitely many lifts under (V).

First suppose $b,v$ are dependent over $F(\mathbb T)$.
By Section 3 the numerators are algebraic over the denominators
and the torus. The [real component argument](a1-wall-curve.md#fibre)
therefore applies to (2), (3). It uses $c<0$, reducedness of
$x/b$, $G>1$, nonconstancy of $Z$ and $y>L(1-1/(2Z^2))$.
This leaves Laurent polynomials on the divided decimal torus
or a curve with two nonreal ends. In either case
[the regular-function estimate](window-units.md#lemma)
for $v$ gives $-\nu\ge-a_2-o(k)$, impossible here.

Suppose then that $b,v$ are independent over the torus field.
The [unit test](a1-js-shells.md#unit) applied to (2), (3), (9)
shows that $x,y$ are transcendental over $F(\mathbb T,b)$.
When $f=\nu$ we may again use the plane test with $dQ$ as
in Section 3. In particular
$$
                  \beta v_5(Q)\le\chi+s+o(k). \tag{10}
$$
For $a_2=0$ put $M=0$. For $a_2=1$ put
$M=\min(n,2m-3-2t_2)$. The
[dyadic estimate for $P+2v$](a1-shell-depth.md#low)
uses only the dyadic data. With the
[common-prime differential](a1-js-torus.md#differential)
wedged with $\eta_0$, using $d\log w$ at infinity and
$d\log(P+2v)$ at 2 when $M>0$, we obtain
$$
      2k+\alpha M\le\log D+o(k)
       \le\min\big(2k+\chi,\ \beta(m-d_5)-\nu\big)+o(k). \tag{11}
$$
Directly from the definition and the dyadic alternatives,
$$
 i+M\ge m-g-O(1),\qquad i+3M\ge m-O(1).
$$
Indeed $a_2=0$ requires $i>\nu+m$, and for $a_2=1$ we
have $t_2<m-1$.

By [the earlier exceptional depth theorem](a1-shell-depth.md#result)
we need only $f\ge\nu$. Thus
$$
      \alpha m\le r-\beta\nu+\alpha g+o(k). \tag{12}
$$
If $d_5\le g$ then $f=\nu$. By (5), (10) and (11),
$$
 2k+\nu\le \beta(m-d_5)+o(k)
     \le \chi+s+2\beta g+o(k)
     \le k+\alpha\nu+2\beta g+o(k).
$$
This is impossible since $2k\ge(1+\beta)g-o(k)$ and
$k>\beta g+\epsilon k$ for a fixed $\epsilon>0$.

Otherwise $d_5>g$. By (5), (6), (10) we have
$\beta(m-3d_5)\le\chi+s+o(k)$ in all cases. Therefore
$$
 \begin{aligned}
 6k+3\nu+3\alpha M
 &\le 3\beta(m-d_5)+o(k)\\
 &\le 2\beta m+r-\alpha i+\alpha\nu+g-k+o(k).
 \end{aligned}
$$
Since $i+3M\ge m-O(1)$ and $r\le2k-g$ this gives
$$
 5k+(3-\alpha)\nu\le(2\beta-\alpha)m+o(k).
$$
But $r\le3(2k+g)/5$ in (12) yields
$\alpha m\le1.2k+0.203g+o(k)$, incompatible with this
bound since $0.301<\alpha<0.302$ and $\nu\ge g$.
This finishes the exceptional depths.

<a id="circle"></a>

## 5. Both prefix depths on a dependent curve

Assume $b,v$ are dependent over the decimal torus.
The arguments in Section 4 have reduced the problem to (4)
and the two alternatives from the real component argument.
Write $i_2=i$, $i_5=f$. We claim that on this sequence
$$
 \begin{gathered}
       \nu-o(k)\le i_p\le r-\epsilon k,\qquad
       a_p\ge 2g+\epsilon k,\qquad d_p\ge g+\epsilon k
       \quad(p=2,5),\\
       m=3d_5-2t_5+o(k)
 \end{gathered} \tag{13}
$$
for some $\epsilon>0$. Only the curve with nonreal ends
can occur.

First $i_p\le r-\epsilon k$ by the
[strict displacement argument](a1-curvature.md#ordinary).
It uses (2), (3), the angular equality lemma applied to
$w/10^r$, and the sign of $b$ for small positive $Z$.
Since $\max(i,f)\ge\nu$, we have
$$
            g+\epsilon k/2\le k,\qquad
            \nu\le r-\epsilon k<2k.
$$
Suppose $a_p\le 2g+o(k)$ for either prime.
Then $1/10\le Ev<1$ gives boundedness of the positive
regular function
$$
       I=E^2\left(\frac{H v(1+v)}b-v\right)
$$
at infinity, and
$$
 v_p(I+E^2v)=2\nu+h-2a_p-i_p\gg k,\qquad
 v_p(I)\ge-o(k).
$$
Here $a_p\ge\nu-o(k)$ by the regular-function estimate.
These are precisely the hypotheses of the
[one-prime equality contradiction](a1-curvature.md#limit),
using $b(v+I/E^2)=Hv(1+v)$. This proves the strict lower
bound on both $a_p$ after taking limits.

In the Laurent case the
[positive orthant argument](a1-wall-curve.md#sign) gives
$b,v\ge0$ and $100b^2 Z^2+G^{-2}-P^2-2Pv\ge0$
on the whole positive orthant. Thus $2G^2v\le1$ whenever
$Z<1$. This is impossible since the smallest torus
exponent of $G^2v$ in the direction of the lengths is
strictly negative by the bound on $a_p$. One may take a
nearby integral direction preserving all strict comparisons
and let the parameter tend to zero through positive values.

On a nonreal curve, if $f=\nu$ then $v_5(Q)=o(k)$.
Indeed a positive limiting depth would give a cancellation
of positive limiting size in $(Ex)^2+(b y)^2$ at 5,
[impossible by the comparison on the circle](a1-js-shells.md#circle).
The depth at 2 of this sum is at most $2\nu+1$ by
reducedness, whereas its depth at 5 would exceed
$2\nu$ by a fixed positive multiple of $k$.
Now $a_2\le2m/3$ gives $m\ge3g+\epsilon k$ after reducing
$\epsilon$. Thus (5) and (6) give $d_5>g$ and the last
line of (13). Together with (4) this gives the desired
bounds on $d_p$.

### Interpolating between the two valuations

It remains to prove $i,f\ge\nu-o(k)$ simultaneously.
We give details because just ordering the two valuations of
individual functions gives a weaker conclusion.

Use the Laurent coordinate $t$ and the normalization of
[the circle comparison](a1-js-shells.md#circle), with
$\bar t=M_0/t$, $M_0\in F(\mathbb T)^\times$.
Include all the regular functions in (2) and $x,y,z$.
For any $\delta\ge0$ give the divided decimal powers their
limiting valuations divided by $k$ and give $t$ the weight
$$
          \tfrac12\operatorname{ord}(M_0)+\delta ,
$$
where $\operatorname{ord}$ on the torus field uses these
same weights. Constants have weight zero. Take the minimum
weight in a Laurent polynomial and extend to quotients.
This is a valuation since least-weight parts multiply in
a domain. For any of the real regular functions the minimum
has the form
$$
                   \min_{j\ge0}(\mu_j-j\delta)
$$
over the indices of its nonzero pairs of modes, including
a constant mode if present. Thus its value is a continuous
concave nonincreasing function of $\delta$. At the two
parameters $\delta=|\delta_p|$ from the circle comparison it
equals the actual limiting $p$-valuation divided by $k$.

Suppose the smaller of the limiting depths of $b$ is
strictly below $\nu_*=\lim\nu/k$. The other is at least
$\nu_*$, so the interval between the two parameters has
positive length. Write $l(\delta)$ for the valuation of
$b$ and $-q(\delta)$ for that of $v$. Thus the smaller
depth of $b$ occurs at the right endpoint, and $q$ is convex
nondecreasing. Write $m_*=\lim m/k$, $g_*=\lim g/k$.

On the whole interval $x$ has nonnegative valuation,
$y,z$ have valuation zero, and
$m_*-q(\delta)>g_*$ by the endpoint bounds.
Also $q(\delta)>0$ and $l(\delta)>0$ in the interior,
the latter by concavity and the positive value on the left.
Hence $P$ has valuation zero there and $C$ has valuation
$-g_*$. On the open interval just before the right endpoint
we have $l(\delta)<\nu_*$, so $Q$ has valuation zero.
Using (3) gives
$$
 \begin{aligned}
 \operatorname{ord}_\delta W&=q(\delta)-m_*,\\
 \operatorname{ord}_\delta U&=2q(\delta)-m_*,\\
 \operatorname{ord}_\delta(R+W)&=q(\delta)-m_*.
 \end{aligned}
$$
In the second equality $PW$ leads in $C-PW$, and in the
third use $R+W=U+2W$. Since $Q=U(R+W)$,
$q(\delta)=2m_*/3$ on this final open interval.
A convex nondecreasing function constant there is constant
on the entire interval. But the regular function
$v(1+v)/b$ now has valuation $-2q-l(\delta)$, which
increases strictly between the endpoints. This contradicts
the simultaneous mode comparison and proves (13).

In particular $s<N$ and $r+g+1=N$. By
[JS5](a1.md#a1-04), $x\equiv\mathcal K-1\bmod10$.
Both primes divide $b$, so the only possible slots are
$\mathcal K=2$ on curvature and $\mathcal K\in\lbrace 2,4\rbrace$
on radius.

<a id="independent"></a>

## 6. A restriction on small $d_5$

For $b,v$ independent over the torus, (10) applies whenever
$f=\nu$, since its proof used no dyadic exception.
Also
$$
              2k\le \log D+o(k)\le\log j+o(k)
$$
by the common-prime differential, without the extra gain
at 2. Suppose $d_5\le g$. By (6) we have $f=\nu$.
Write $\gamma=1-\alpha/3$. Using $a_2\le2m/3$ gives
$$
 \begin{aligned}
  2k+\nu &\le \gamma(g+n)-\beta d_5+o(k)\\
         &\le 2g+\frac{\gamma}{\beta}(\chi+s)+o(k) .
 \end{aligned}
$$
In the second line use $n\le2d_5+(\chi+s)/\beta+o(k)$
from (5), (10), and $3\gamma-\beta=2$.
Since $\chi+s\le k+\alpha\nu-\alpha i+O(1)$,
$$
   (2\beta-\gamma)k+(\beta-\alpha\gamma)\nu
          +\alpha\gamma i\le 2\beta g+o(k). \tag{14}
$$
This requires $k<1.947g$ outside a finite set, and even
$k<1.403g$ when $i\ge\nu$. In particular the **entire
first radius shell with $d_5\le g$ is finite** in the high
range of Section 1, by (13), (14).

### The part of $w$ prime to ten

There is also a uniform $\epsilon>0$ such that
$$
            \log\left(\frac{w}{2^{v_2(w)}5^{v_5(w)}}\right)
                    \ge\epsilon k \tag{15}
$$
outside a finite set, in both the independent and dependent
cases. Otherwise adjoin the single power product
$2^{v_2(w)}5^{v_5(w)}$ to the torus by the
[enlarged torus construction](a1-shell-low.md#plane).
This makes $w$ a monomial times a small coefficient.
If $b,v$ were independent over the original torus,
$v$ is still transcendental over the enlarged torus by
dimension. It is a unit on the generic fibre by (2).
Since Section 3 gives projective algebraicity, the
[real consequence for a unit](window-torus.md#covers)
allows arbitrarily large positive $v$ with $b$ fixed,
contradicting $A^2+G^{-2}-P^2-2Pv\ge0$.
In the dependent case Section 5 leaves only the nonreal
curve with $b$ nonconstant. Add $1/w$ as an affine
coordinate, whose denominators outside $S$ are small
by assumption. The same real consequence now applies
to the nonconstant unit $w$ over the original decimal torus.
Increase $w$ on the positive half-line to $H$ as in the
[enlarged torus argument](a1-shell-low.md#plane).
The functions $b,v$ stay positive until $b=0$, where (2)
gives $v=0$. The discriminant inequality would require
$G^{-2}\ge1$, impossible. This proves (15).
