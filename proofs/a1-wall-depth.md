# A1. First-block depths on the first contact wall

<a id="result"></a>

## 1. Statement

Use the [contact wall](a1-contact-windows.md#wall) with
$k+r=g$, $k+s\ge2g+2$, $N\le2k$. Thus
$$
 \begin{gathered}
 H=10^h,\quad h=2g-r,\quad k=g-r,\quad 3r\le g-2,\\
 b=b_1=H-w,\quad 0<w<10^r,\quad
 E=10^\nu=b_2,\quad g+1\le\nu\le2g-3r-1,\\
 G=10^g,\quad Z=10^k,\quad m=m_3,\quad n=m-g,\quad T=10^n,
 \quad P=10b+1,\quad A=10bZ,\\
 i=v_2(b),\quad f=v_5(b),\quad B=b/(2^i5^f),\quad
 \alpha=\log_{10}2,\quad \beta=1-\alpha .
 \end{gathered}
$$
Write $b_3=E2^{d_2}5^{d_5}j$, $(j,10)=1$, and
$$
 a_p=m-d_p,\qquad X=2^{a_2}5^{a_5},\qquad
 v=j/X,\qquad u=Ev,\qquad D=\gcd(B,j),\quad J=j/D .
$$
Here $a_p$ denotes a **depth deficit**, and the three numerator
blocks below are called $x,y,z$ to avoid ambiguity. We have
$j\mid BP$, $B\mid j(X+j)$, $i=v_2(w)$, $f=v_5(w)<\nu$,
$\alpha i+\beta f<r$ and $0.624<u<1$.

Under [the height inequality (V)](window-torus.md#scope)
we obtain the following conclusions.

* With $n\le2g$ the **entire failure of the shallow dyadic
  condition**, $i\ge\nu$, gives only finitely many lifts.
  More generally for every $\epsilon>0$ the range
  $\max(i,f)\ge r+\epsilon g$ with $n\le2g$ is finite.
* Along any infinite sequence with $i\ge\nu$ and $g\to\infty$,
  after finitely many exceptions one must have $n>2g$,
  $d_5=d>g$, $m=3d$ and
  $$
  \boxed{\log_{10}\operatorname{rad}D\ge2k+a-o(g),
       \qquad a=2k-s=2g-3r-\nu-1.} \tag{1}
  $$
  In particular $a+\alpha i+\beta f\le r+o(g)$ and
  $$
  \log_{10}(B/D)\le r-\alpha i-\beta f-a+o(g)
    \le (1/3-\alpha)g+o(g) .
  $$
  This last factor is the part of $B$ assigned to $X+j$.

The estimates are ineffective. The [six-term argument](#six)
for $n=2g$ and the preliminary depth calculations are
**unconditional**. We make no assertion of emptiness in an
unspecified initial interval.

### Depth data

We may discard $d_2=m-1$ by [the separate result under
(V)](a1-js-torus.md#result). The case $d_5=m$ is impossible
by [the elementary wall exclusion](a1-contact-windows.md#wall).
Use the [depth comparison](a1-contact-windows.md#complement)
with $a_2\ge2$ and $a_5\ge1$. For clarity, at 2 put
$t=\max(i-\nu,0)$ and
$$
 s'_2=2(d_2-t)+[i=\nu],\qquad
 t\le r/\alpha-g<g/8 .
$$
If $d_2<g$ then $n=s'_2-1$. If $d_2=g$ then $n\le s'_2-1$.
Otherwise $a_2=s'_2-1$, so
$$
 m=3d_2-2t-1+[i=\nu] .
$$
At 5 we have $n=2d_5$ for $d_5<g$, $n\le2g$ for $d_5=g$
and $m=3d_5$ for $d_5>g$.

For $n\le2g$ these imply $2d_p\ge n$ and $a_p\le2g$ at
both primes. Thus
$$
 \log_{10}j\le2g-\nu . \tag{2}
$$
If $n=2g$, then $d_5=g$ and necessarily $i\ge\nu$.
Indeed $i<\nu$ would require $d_2>g$ and $3g=3d_2-1$.

For $n>2g$ both $d_p>g$. Necessarily $i\ge\nu$ as well,
since $3d_5=3d_2-1$ is impossible. Write $d=d_5$,
$q=d_2-d$. Then
$$
 m=3d,\qquad
 q=\begin{cases}0&i=\nu,\\ (2t+1)/3&i>\nu,\end{cases}
 \qquad 0\le q\le t,\qquad
 \log_{10} j=2d-\alpha q-\nu+O(1). \tag{3}
$$
Since $j\le BP$, we have $d=O(g)$. In all cases
the lengths are $O(g)$, so bounded $g$ gives a finite set.

<a id="six"></a>

## 2. Six coordinates at the endpoint

Suppose $n=2g$ in the regular range $a_2\ge2$, $a_5\ge1$.
Use the integer
$$
 j'=G^2 v,\qquad 0<j'<10^{2g-\nu},
$$
which is integral by $a_2,a_5\le2g$. Define
$$
 M=v_5\big(1-2Pj'+G^2(A^2-P^2)\big),\qquad
 M_0=\min(M,3g).
$$
The argument of the valuation is positive, for instance
by $A>P+v$. Along any such sequence with $g\to\infty$ for
which $M_0>h$, we claim
$$
 \boxed{\beta M_0\le
  8r+2g-\nu-6\alpha i-6\beta f+o(g).} \tag{4}
$$
This part uses only the integer conditions above.

Put $P_0=1-10w<0$ and $Q=(1-2P_0j')/5^h$.
Then $Q$ is a positive odd integer since $P=P_0+10H$ and
$M_0>h$. Moreover
$$
 Q\ll10^{r+2g-\nu}5^{-h}.
$$
Reduce the defining congruence modulo $5^{M_0}$, using
$2g+2k\ge3g$, $2g+h\ge3g$. This gives
$$
 5^h Q\equiv20 H j'+G^2 P_0^2\pmod{5^{M_0}} .
$$
Divide by $5^h$, multiply by $P_0$, and substitute
$2P_0j'=1-5^hQ$. Since $2h>3g$ we obtain
$$
 QP_0\equiv10\cdot 2^h+2^{2g}5^r(1-10w)^3
       \pmod{5^{M_0-h}} . \tag{5}
$$

Use the six integer coordinates
$$
 QP_0,\qquad 2^h,\qquad 2^{2g}5^r w^j\quad(0\le j\le3),
$$
where $j$ here is just an index. Their dyadic valuations are
$0,h,2g,2g+i,2g+2i,2g+3i$. Consecutive gaps grow at least
linearly in $g$ since $r>\alpha i\ge\alpha\nu$.
Thus no nonzero fixed rational linear relation can hold along
an infinite subsequence. Use coordinate forms at infinity
and 2. At 5 replace the first form by the difference in (5).
All the powers of 2 and 5 in the last five coordinates cancel
by the product formula. The product is therefore at most
$$
 |QP_0|\, (w/(2^i5^f))^6\,5^{-(M_0-h)}
 \ll 10^{8r+2g-\nu-6\alpha i-6\beta f-\beta M_0}.
$$
The logarithmic height is $O(g)$. If (4) failed with any
fixed positive margin times $g$, the ordinary
[Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)
would give exactly the excluded linear relation. This proves
(4). In using this estimate one may replace $M_0$ by $M$ for
large $g$. Indeed the right side is at most
$(11/3-6\alpha)g+o(g)<3\beta g$.

<a id="conic"></a>

## 3. The projective solution over a moving first denominator

For the rest of the proof assume (V). Suppose
$\max(i,f)\ge r+\epsilon g$ for some $\epsilon>0$ on an
infinite sequence, with $g$ tending to infinity. Use the
[sequence fields](window-torus.md#scale) at scale $g$, with
the decimal torus $\mathbb T$ of the powers in Section 1,
including $10^s,10^a$, and its basis form
$\eta_0=\bigwedge d\log T_i$.

The function $b$ is transcendental over the decimal torus.
Otherwise $w=H-b$ would be a Laurent polynomial in divided
decimal powers by [the finite-cover and divisibility arguments](window-torus.md#covers),
since $w$ is integral. Its largest limiting exponent is at
most $\lim r/g$, and its least is at least $\lim\max(i,f)/g$,
a contradiction. As usual one may pass to convergent ratios.

Suppose first that $v$ is algebraic over the torus and $b$.
We will rule this out. Use the affine denominator locus with
coordinates $b,v,bP/v,v(1+v)/b$ over the torus, integral
outside $2,5$ by the two divisibilities. We claim that
the projective solution of
[the scaled sphere (8)](a1-js-torus.md#conic) is algebraic
over this denominator field. Recall the equations
$$
 \begin{gathered}
 X_1=EGx/b,\quad X_2=Gy,\quad X_3=z/(Tv),\quad
 \rho=EG\mathcal R,\quad C=P+v,\\
 X_1^2+X_2^2+X_3^2=\rho^2,\qquad
 A X_1+X_2/G+v X_3=C\rho .
 \end{gathered} \tag{6}
$$
Write $B_1=A,B_2=1/G,B_3=v$ and $\Delta_l=C X_l-B_l\rho$.

For a free projective point use exactly
[the two expressions (9)](a1-js-torus.md#conic) of the relative
form with base $\eta_0\wedge db$. They have the same rank
and regularity properties as there, since $B_2$ is a unit
and $A>C$. The archimedean gain is at least
$(h+k+2g-r)\log 10-O(1)$ by the same digit intervals, and
the cost outside $2,5$ is at most $\log(xJ)$ by clearing
the coordinates with $BJ$. At $p=2,5$ the base change
$`db=b\,d\log b`$ contributes $v_p(b)$. The two expressions
with a logarithmic differential on the fibre give the
following choices of additional gain in valuation units,
up to $O(1)$,
$$
 v_p(X_3/\Delta_2),\qquad
 v_p\big(X_2 X_3/(X_1\Delta_1)\big). \tag{7}
$$
In particular if we obtain gains $b_2',b_5'$ respectively,
[the top form inequality](window-torus.md#volume) and
$x\ll10^{h+g}$ require
$$
 2k+\alpha i+\beta f+\alpha b_2'+\beta b_5'
      \le\log_{10} J+o(g) . \tag{8}
$$
Here $k+g-r=2k$. We will use even the weaker right side
$`\log_{10} j+o(g)`$.

### The dyadic gain

At either prime $X_2,X_3,\rho,C$ have respective depths
$g,g-d_p,g-d_p,-a_p$. Indeed the third coordinate is
uniquely shallowest in the sphere since $d_2>t$, $d_5>0$.
The two terms of $\Delta_2$ have depths $g-a_p$ and
$-d_p$, differing by $2d_p-n$.

If $n\le2g$ and $2d_2>n$, the first choice of (7) gives
$b_2'=g$. Equality $2d_2=n$ is possible only for $i=\nu$
by the depth formulas of Section 1. Then $X_1$ has depth $g$
and $C X_1$ leads strictly in $\Delta_1$. Hence the second
choice gives the same gain.

If $n>2g$, use (3). The depth of $X_1$ is $g-t$.
The depth $g-t-2d+q$ of $C X_1$ is strictly less than
$1+i+k+g-d-q$ for $A\rho$. Thus the second choice gives
$b_2'=d+2t-2q\ge d$.

### The 5-adic gain away from the endpoint

If $n>2g$ then $2d<n$ by (3), so the first choice gives
$b_5'=d$. By (8) we would have
$$
 2k+d\le 2d-\alpha q-\nu+o(g).
$$
But $j\le BP$ gives $d\le h+(\nu+\alpha q)/2+O(1)$.
Since $h=2k+r$ and $\nu/2-r\ge g/6$, this is impossible.

If $n<2g$ and $2d_5>n$ we obtain $b_5'=g$ by the first
choice. For $2d_5=n<2g$, put
$$
 \mathcal L=T(10^{2k+s}x+y)/z,\qquad
 \mathcal D=P/v .
$$
The valuations of these two quantities are $n$ and
$a_5=g+d_5>n$ respectively. By the word,
$\rho/X_3=(1+\mathcal L)/(1+\mathcal D)$, so the sphere
and $f<\nu$ give
$$
 (X_2/X_3)^2/\mathcal L\equiv2\bmod5 .
$$
Since $C/v\equiv1\bmod5$ and $X_2/X_3=G y T v/z$, it follows
that $C G X_2/\rho\equiv2\bmod5$. Thus the equal-depth
terms in $\Delta_2$ do not cancel and $b_5'=g$ still works.
In either case (8) contradicts (2), since $2k>g$.

### The 5-adic endpoint

Suppose $n=2g$. In this case $d_5=g$ and $X_3,\rho$ are
5-units. The identities
$$
 \sum_l X_l\Delta_l=0,\qquad
 \sum_l\Delta_l^2=(A^2+G^{-2}+v^2-C^2)\rho^2
$$
show that one of $\Delta_1,\Delta_2$ has valuation at most
$-g+M/2$ with the notation of Section 2. Indeed $X_3$
is uniquely shallowest, and the last right side has
valuation $M-2g$. For $\Delta_2$ the first expression in
(7) gives gain at least $g-M/2$. For $\Delta_1$ the
second expression gives at least
$$
 g-\nu+f-v_5(x)-M/2 .
$$
In this latter case we may restore $v_5(x)$, because the
outside cost used in (8) omits the factor $5^{v_5(x)}$ of
$x$. Thus in either case (8) applies with
$b_5'=g-\nu+f-M/2$. By (2) this would imply
$$
 \beta M/2\ge g-2r+\alpha(\nu+i)+2\beta f-o(g). \tag{9}
$$
If $M\le h$, the left side is at most $\beta g$, whereas
the right side is at least $(1/3+2\alpha)g-o(g)$.
Otherwise we may use (4). Subtracting twice (9) from
(4) gives
$$
 0\le12r-(1+2\alpha)\nu-8\alpha i-10\beta f+o(g)
   \le (3-10\alpha)g+o(g).
$$
This is a strict contradiction since $2^{10}>10^3$.
This proves the claim about the projective point.

<a id="last"></a>

## 4. The curve and the remaining alternative

We still suppose $v$ algebraic over $F(\mathbb T,b)$.
The contact integer is one. By
[the affine identity (7)](a1-js-torus.md#conic),
$$
 \begin{gathered}
 L=10^{2k+s}=10EGZ,\qquad \lambda=EZ/H,\qquad
 C_*=\tfrac12+10^{-r-1}(1-G^{-1})+10^{-s},\\
 y=\lambda(x-10G b)+10^s(Z^2-C_*),\qquad
 y>L(1-1/(2Z^2)) . \tag{10}
 \end{gathered}
$$
In particular $y-\lambda x$ is nonzero by transcendence of
$b$. Thus the projective solution determines $x,y,z$
themselves. They are algebraic over the denominator field.

As in [the last curve calculation](a1-js-torus.md#last)
take the affine locus over the torus with the four denominator
coordinates and $x,y,z$. Its geometric generic fibre on the
smooth model, after taking the relative constant field,
is a projective line with one or two points removed.
The one-point case is impossible by the argument there, which
uses only the regularity of those coordinates, (6) and (10).

With two points removed apply [the constant-term lemma](window-curve.md#statement)
directly to $w=H-b$. At infinity $|w|<10^r$, while either
$v_2(w)$ or $v_5(w)$ is at least $r+\epsilon g$,
fixing the prime on a subsequence. Hence every positive
power of $w$ has zero constant term. By the
[one-variable Laurent polynomial argument](a1-js-torus.md#last)
we can orient the fibre coordinate so that $w$ is a
polynomial with no constant term. Its zero and pole ends
are distinct and hence individually rational over the
relative constant field. Thus
$$
 b(0)=H,\qquad b\text{ has a pole at infinity}.
$$
Work on the real half-line containing a point with $b,v>0$,
over a real closure with the ordering from the sequence.
As in the linked proof, the complementary divisors and (6)
keep $b,v$ positive throughout this half-line. In particular
the triangle inequality in (6) gives
$$
 |y|\le E\sqrt{Z^2-1}\,|x|/b .
$$
At infinity (10) thus bounds $y$. At zero a pole of $y$
would give $x/y\to1/\lambda$, implying
$H\le E\sqrt{Z^2-1}/\lambda<H$. Consequently $y$ has no
pole at either end and is constant. But then $x/b\to10G$
at infinity and $|y|\le L\sqrt{1-Z^{-2}}$, contradicting
(10). This excludes algebraicity of $v$ over the torus
and $b$.

### The independent case

We now have both $b,v$ independent over the decimal torus.
On the denominator model use
$$
 \eta_0\wedge d\log b\wedge d\log v .
$$
By [the common-prime calculation](a1-js-torus.md#differential)
the outside cost is at most $\log\operatorname{rad}D+o(g)$.
At infinity use $d\log w$ and $d\log(1-Ev)$ instead of the
last two differentials. The multiplier has absolute value
$$
 \frac{w}{b}\,\frac{1-u}{u}\ll10^{-2k-a}
$$
by [the wall interval](a1-contact-windows.md#shells).
There is no loss at the two finite places, so this proves (1).
For $n\le2g$ it contradicts (2), since $D\le j$ and $2k>g$.
For $n>2g$ we use $D\le B$ to obtain the final bounds of
Section 1. This finishes the proof.
