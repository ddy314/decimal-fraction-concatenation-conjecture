# A1. Denominator restrictions at the JS boundary

We use [A1-04](a1.md#a1-04) with $d=2$, $g\ge1$. Write $m=m_3$, $n=n_3=m-g$,
$u=b_3/10^m$ and $h=2k+r$. The following argument uses **both** directions of the
[denominator complement](common.md#c04).
For the qualitative bounds on the infinite tails, see
[the two complementary divisors](a1-boundary-depth.md#bounds).
The elementary bounds here are independent of that argument.
Under the separate hypothesis (V), [the curve argument](a1-js-torus.md#result)
gives finiteness for the full near-beta part of the contact
wall and for the [shallow shell families](#shallow).
The [curvature extension](a1-curvature.md#result) also treats
$s<2k+1$, $k\ge g$ under the same prefix hypotheses. The
[depth argument](a1-wall-depth.md#result) under the same
assumption treats failure of `(2S)` with $n\le2g$.
Its [six-term estimate](a1-wall-depth.md#six) is unconditional.

<a id="complement"></a>

## 1. A denominator bound for a pure second block

Suppose that

$$
 b=b_1=10^h-w,\qquad b_2=10^\nu,\qquad
 i=v_2(b)<\nu+m,\qquad f=v_5(b)<\nu,\qquad \nu\ge1.
$$

Put $P=10b+1$, $A=2^i5^f$, $B=b/A$. Then
$Q=10^\nu P$. We claim that

$$
 b_3=10^\nu 2^{d_2}5^{d_5}j,\qquad (j,10)=1,\qquad
 \max(0,i-\nu)<d_2<m,\qquad 0<d_5\le m.
 \tag{1}
$$

Indeed, the unique dyadic maximum in [C05](common.md#c05) cannot
be in the prefix. Otherwise $v_2(\beta)=v_2(b_3)$ would be strictly
smaller than that maximum. The numerator of the last block is now
odd, so $v_2(\beta)=v_2(b_3)$. Both equality and excess at
$v_2(b_3)=\nu+m$ or above are impossible by addition in $\beta$.
At 5, a tail depth below $\nu$ leaves the second block uniquely
maximal, again with insufficient depth in $\beta$. At depth $\nu$,
$\beta/5^\nu$ and $\alpha$ are units. On the sphere two coordinates
are units and one vanishes modulo 5. Two nonzero squares add to
$0,2$ or $3$ modulo 5, never a nonzero square. A tail deeper than
$\nu+m$ contradicts [C04](common.md#c04).

Set

$$
 X=2^{m-d_2}5^{m-d_5},\qquad u=10^\nu j/X .
$$

In particular $X>10^\nu$ and $n\ge3$ if $\nu\ge g+1$.
Applying C04 first to $b_3$ and then to $b$ gives

$$
 j\mid BP,\qquad B\mid j(X+j),\qquad
 \boxed{\quad X^2>\frac{B\,10^\nu}{1+10^{-\nu}}.\quad} \tag{2}
$$

In fact $(B,P)=1$, and off $2,5$ the other two factors in the
first-block complement are $j$ and $X+j$. They are coprime. The
inequality follows from $j<X/10^\nu$. In particular it costs only
one power of $P$ to supply $j$.

### The exact depth comparison

Write $C=a_1 10^{n_2}+a_2$, $L=C10^n/a_3$ and $D=PX/j$.
Both $C$ and $a_3$ are units at 2 and 5. The word and sphere give

$$
 \frac{\mathcal R}{r_3}=\frac{1+L}{1+D},\qquad
 \frac{(L-D)(2+L+D)}{(1+D)^2}
 =\left(\frac{r_1}{r_3}\right)^2+\left(\frac{r_2}{r_3}\right)^2 .
 \tag{3}
$$

The right side has 5-adic depth $2d_5$ because $f<\nu$. At 2 its
depth is $s_2'=2d_2$ if $i<\nu$, $2d_2+1$ if $i=\nu$, and
$2(d_2-i+\nu)$ if $i>\nu$. In the tie, the two odd squares add
to $2\bmod4$.

* For $d_5<m$ the second factor in (3) is a 5-unit. Thus
  $n=2d_5$ for $d_5<g$, $n\le2g$ for $d_5=g$, and
  $m=3d_5$ for $d_5>g$.
* For $d_5=m$ (the 5-adic beta case), $1+D$ is a unit since the
  third coordinate is uniquely maximal and $\alpha$ is a unit.
  The first factor is a unit and $v_5(2+L+D)=2m>n$, so
  $v_5(PX+2j)=n$. In particular

  $$
  5^{m-g}\le PX+2j <10^{h+1}X. \tag{4}
  $$

* If $n\ge2$ and $d_2\le m-2$, the second factor has dyadic
  depth one. Thus $s_2'-1$ equals $n$ for $d_2<g$, is at least
  $n$ for $d_2=g$, and equals $m-d_2$ for $d_2>g$.
* For $n\ge2$, $d_2=m-1$ (the 2-adic near-beta case), the
  first factor has depth one. If $i<\nu$ and $m+g>3$, then
  $s_2'-1=2m-3>n$. Consequently

  $$
  v_2(P5^{m-d_5}+j)=n-1 . \tag{5}
  $$

<a id="wall"></a>

## 2. The first contact wall

Assume $k+r=g$, $k+s\ge2g+2$ and $N\le2k$. Then
$s\ge g+r+2$, $N=s$, $g\ge3r+2$, $h=2g-r$, and
$g+1\le\nu=s-r-1\le2g-3r-1$.
Since $s\le k+g$, the bound $Y<0.535$ in
[JS4](a1.md#a1-04) gives $y=0$, so $b_2=10^\nu$.
Here $0<w<0.534\cdot10^r$ and $2^h>10^r$,
so $i=v_2(w)$, $f=v_5(w)<\nu$, and $A\mid w$.
In particular (1) applies even when $i\ge\nu$.

Put $v=\nu-g\ge1$ and $a=2k-s=g-3r-v-1\ge0$.
Here the contact term $T\delta$ in [JS10](a1.md#a1-04) is
exactly $u$. The lower bound in the proof of JS11 and JS14 give

$$
 0.065\,10^{-a}<\mathcal K-u
 <0.47\,10^{-a}+\tfrac12 10^{s-4g}<0.471\,10^{-a}.
$$

Indeed $a+s-4g=-2(g+r)\le-12$. Integrality forces
$\mathcal K=1$, so

$$
 0.065\,10^{-a}<1-u<0.471\,10^{-a}. \tag{6}
$$

Since $b>0.99\cdot10^h$ and $A\le w$, (2) yields

$$
 X^2>10^{h-r+\nu}=10^{3g-2r+v}>10^{7g/3}. \tag{7}
$$

### No 5-adic beta case, at any first-block depth

Suppose $d_5=m$. If $d_2\le g$, (3) implies
$n\le s_2'-1\le2d_2$, so $m\le3g$ and $X\le2^{3g}<10^\nu$.
Otherwise $m\le3d_2$ by (3), also true at $d_2=m-1$.
Thus $X\le 2^{2m/3}$. From (4),

$$
 5^{m-g}<10^{2g}2^{2m/3}.
$$

This forces $m<11g/2$ by monotonicity and
$5^{27}>10^{12}2^{22}$. But $X^2<2^{22g/3}<10^{7g/3}$
since $2^{22}<10^7$, contradicting (7).

<a id="regular"></a>

### The regular case under $(2S)$

Assume $i<\nu$ and $d_2\le m-2$. Then $d_2,d_5\le g$.
In fact $d_2>g$ gives $m=3d_2-1>3g$, forcing $d_5>g$ and
$m=3d_5$, impossible. Conversely $d_5>g$ forces $d_2>g$.
Nor can both be below $g$, as $2d_2-1\ne2d_5$.

Put $c=2g-n$. We obtain $c\ge1$ and $X=10^n l$ where the list
of choices is

$$
 \begin{array}{c|c|c}
 (d_2,d_5)&c&l\\ \hline
 (g,g)&c\ge1&1\\
 (g,g-D)&2D,\ D\ge1&5^D\\
 (g-D,g)&2D+1,\ D\ge1&2^D
 \end{array}
$$

In particular $l^2\le5^c$. Write $t=10^{\max(c-r,0)}$,
$W=l w10^{\max(r-c,0)}$. Since $10^h\equiv w\bmod B$,
$tX\equiv W\bmod B$. By (2) the quantity $I$ below is a **positive integer**.

$$
 I=\frac{j(tj+W)}B,\qquad
 I_0=A l^2 10^e,\qquad e=r-2c-2v+\max(c-r,0).
$$

Here $e$ is local to this calculation. Substituting $j=10^{n-\nu}l u$ gives

$$
 \frac I{I_0}=\frac{u(u+w10^{\nu-h})}{1-w10^{-h}},
 \qquad
 (1-0.942\cdot10^{-a}) I_0<I<I_0. \tag{8}
$$

For the right inequality, $w10^{\nu-h}<0.534\cdot10^{-a-r-1}$
so $w10^{\nu-h}+w10^{-h}<1-u$ by (6). The left follows from
$I/I_0>u^2$.

Since $5^{10}<10^7$, (8) implies

$$
 0<r+0.7c+e,\qquad a<r+0.7c+\max(0,-e).
$$

For the second inequality use $I_0-I\ge10^{\min(e,0)}$.
For $c\le r$ the first inequality gives $v<r$, while for
$c>r$ it gives $0.3c<r-2v$. In particular $c<4r$ throughout.
If $e>0$, then $c\le r$ and
$g=3r+v+1+a<5r-v+1-1.3c$.
For $e\le0$ and $c\le r$ we have $g<4.7r+v+1\le5.7r$.
For $c>r$ we get $g<19r/3+1-11v/3$. Thus

$$
 \boxed{g<19r/3,\qquad 1\le v<r,\qquad 1\le c<4r.} \tag{9}
$$

In particular the **regular wall is empty for $r\le7$**. Here is a
finite square test using only (8)–(9). In the displayed loops use
inclusive integer ranges and exact rational endpoints.

```text
for v = 1,...,r-1 and c = 1,...,4r-1:
  for l in the table at c (keep 1 also):
    for w = 1,...,ceil(534*10^r/1000)-1:
      A = gcd(w,10^(4r))
      for a >= 0 with g = 3r+v+1+a and 3g < 19r:
        B = (10^(2g-r)-w)/A
        for integer I strictly between the endpoints in (8):
          test whether W^2 + 4*t*B*I is a square
```

Indeed $A=\gcd(w,10^{4r})$ since $2^{4r}>10^r$.
The tested integer would be $(2tj+W)^2$. The loops allow extra
values of $c$ without imposing positive $d_2,d_5$.

| $r$ | Integers tested | Exact squares |
|---:|---:|---:|
| 1, 2 | 0 | 0 |
| 3 | 581 | 0 |
| 4 | 129,399 | 0 |
| 5 | 20,430,362 | 0 |
| 6 | 2,921,949,802 | 0 |
| 7 | 386,167,151,367 | 0 |

One can skip the exact integer square root whenever the test
fails modulo any of

$$
 64\cdot3\cdot5\cdot7\cdot11,\quad 13\cdot17\cdot19\cdot23,\quad
 29\cdot31\cdot37,\quad41\cdot43\cdot47,\quad
 53\cdot59\cdot61,\quad67\cdot71\cdot73.
$$

For $r=5,6,7$ this leaves $23$, $`5\,039`$ and $`653\,855`$ square
roots, respectively. To avoid forming $B$, compute it modulo each
modulus as $2^{h-i}5^{h-f}-w/A$.

<a id="near"></a>

### The 2-adic near-beta case

Let $i<\nu$ and $d_2=m-1$. First suppose $d_5\le g$. Then
$n\le2g$ and $m-d_5\le g+n/2\le2g$. Consequently
$X^2\le4\cdot5^{4g}<4\cdot10^{2.8g}$. By (7),

$$
 \boxed{g<10r.} \tag{10}
$$

Moreover $j<X/10^\nu<2^{n-1}$, since

$$
 \frac{X}{2^{n-1}10^\nu}
 \le\frac{4\cdot5^g}{10^{g+1}}\left(\frac{\sqrt5}{2}\right)^{2g}
 =0.4(5/8)^g .
$$

Thus (5) fixes $j$ outright. **There is no such tail for $r\le18$.**

Here are complete loop bounds and intermediate counts. For each
$3r+2\le g<10r$, $1\le v\le g-3r-1$, $1\le d_5\le g$,
take $v+2\le n\le2g$, requiring $n=2d_5$ when $d_5<g$.
Compute $a=g-3r-v-1$, $\nu=g+v$, $h=2g-r$, $F=5^{g+n-d_5}$,
$X=2F$, $M=2^{n-1}$. Keep (7), using the first lower bound
$X^2>10^{3g-2r+v}$. For $1\le w<0.534\cdot10^r$ set

$$
 b=10^h-w,\quad P=10b+1,\quad j=[-PF]_M ,
$$

where the representative belongs to $[0,M)$. Retain in order (6)
with $u=10^\nu j/X$, then $(j,10)=1$ and $2M\nmid PF+j$,
then $b/\gcd(w,10^{4r})\mid j(X+j)$. The loops need no test
of $i<\nu$ and count all $w$ even when $r\ge13$.

| $r$ | $(g,v,d_5,n)$ | After (6), including $w$ | Unit and exact depth | Divisibility |
|---:|---:|---:|---:|---:|
| 1 | 3 | 0 | 0 | 0 |
| 2 | 20 | 0 | 0 | 0 |
| 3 | 67 | 0 | 0 | 0 |
| 4 | 160 | 4 | 2 | 0 |
| 5 | 316 | 10 | 1 | 0 |
| 6 | 548 | 33 | 16 | 0 |
| 7 | 872 | 85 | 34 | 0 |
| 8 | 1302 | 245 | 93 | 0 |
| 9 | 1854 | 590 | 239 | 0 |
| 10 | 2546 | 1483 | 594 | 0 |
| 11 | 3389 | 3736 | 1499 | 0 |
| 12 | 4400 | 9173 | 3670 | 0 |
| 13 | 5600 | 22695 | 9129 | 0 |
| 14 | 7002 | 56042 | 22413 | 0 |
| 15 | 8624 | 137986 | 55240 | 0 |
| 16 | 10478 | 339199 | 135531 | 0 |
| 17 | 12580 | 832409 | 332860 | 0 |
| 18 | 14945 | 2040300 | 816150 | 0 |

For efficient reproduction, convert (6) to the integer interval
$L\le j<U$ by rounding the two strict bounds inward.
List $w$ such that $[p w+q]_M<C$, with
$p=10F$, $q=-(10^{h+1}+1)F-L$, $C=U-L$.
Skip $C\le0$. Reduce $p,q$ modulo $M$. When $p>M/2$ replace
$(p,q)$ by $(-p,C-1-q)$ modulo $M$, preserving the test.
At $p=0$ test once. Otherwise write
$My\le pw+q<My+C$ and restrict $y$ to the floor quotients at
the two endpoints of the $w$ range. If $C\ge p$, list the
integer intervals for $w$ directly. If $C<p$, recurse on
$[q-My]_p<C$ in that $y$ range, then take
$w=\lceil(My-q)/p\rceil$ and check the original range.
This is exhaustive because the latter interval has length $C/p<1$.
The modulus drops by at least half at each recursion.

For $d_5>g$, $m=3d_5$ and $X=2\cdot25^{d_5}$.
Here (2) and (6) give

$$
 25^{d_5}<10^\nu j\le10^\nu BP<10^{\nu+2h+1}
 \le10^{6g-5r}.
$$

Thus $m<\tfrac94(6g-5r)$ by $25^3>10^4$. This is a
relative bound only. The explicit bound (10) was proved for
$d_5\le g$. For $d_5>g$ the [Subspace Theorem argument](a1-boundary-depth.md#applications)
gives $g\ll r$ without an explicit constant.

<a id="wall-crt"></a>

### A unique residue in the high near-beta case

Let $d=d_5>g$, $M=2^{3d-g-1}$ and $D_0=\gcd(j,B)$. The
coprimality in (2) and $j\mid BP$ show that $D_0$ is a unitary
divisor of $B$, i.e. $(D_0,B/D_0)=1$. By (2) and (5),

$$
 j\equiv0\pmod {D_0},\qquad j\equiv-X\pmod {B/D_0},\qquad
 j\equiv-P25^d\pmod M. \tag{10a}
$$

These congruences determine $j$ **as an integer**. In fact
$B>10^{h-r}$, $2^3<10$ and $(25/8)^8<25^3$ give

$$
 \frac{j}{BM}
 <\frac{2^{g+2}(25/8)^d}{B10^\nu}
 <10^{(g+2)/3+3(\nu+2h+1)/8-h+r-\nu}
 \le 10^{-19g/24+5r/4+5/12}<1.
$$

The last two steps use $h=2g-r$, $\nu\ge g+1$ and $g\ge3r+2$.
So only the least nonnegative residue modulo $BM$ can work, and
one need not factor $P$ to test it.

<a id="high-band"></a>

### An excluded band above $d=g$

There are two further restrictions with **no size cutoff**.
Write $D=D_0$, $E=B/D$, $j=DJ$, $P=JR$, so $E\mid X+j$.
Then

$$
 \boxed{28d>34g-7r-7f+20v-3,\qquad
        8D^2\,2^\nu>10^{g-4r-v}.} \tag{10b}
$$

In particular the first bound separates $d$ from $g$ even on
the shortest allowed wall. Since $f<3r/2$ and $3r\le g-2$, it
gives $168d>169g+120v+52$.

To see this, use $2d>h$ and $E\mid X+j$. Multiplying by
$2^{h-1-i}$ and replacing $10^h$ by $w$ after removing $2^i$
gives the **positive** multiple

$$
 E\mid 2^{h-1-i}j+(w/2^i)5^{2d-h}
 =2^{h-1-i}j(1+w10^{\nu-h}/u).
$$

Consequently

$$
 2\cdot5^{h-f}\le
 \frac{Dj(1+w10^{\nu-h}/u)}{1-w10^{-h}}
 \le\frac{X^2}{10^{2\nu}}\,
       \frac{u(u+w10^{\nu-h})}{1-w10^{-h}}
 <\frac{X^2}{10^{2\nu}},
$$

using $D\le j$ and the strict comparison in (8), which only
uses (6) for its upper bound. Substitution yields
$2^{2\nu-1}<5^{4d+f-h-2\nu}$. Cube and use $5^3<2^7$ to obtain
the first inequality in (10b).

For the second, the integer

$$
 K=R\frac{X+j}{E}-10 A D^2(1+10^\nu)
$$

satisfies the two exact identities

$$
 EK=R X+D-10 A D^2 E\,10^\nu
    =D\big(1+10^\nu+P10^\nu(1/u-1)\big).
$$

In particular $K>0$ and $EK\equiv D\bmod5^{\nu+1}$ because
$2d>\nu$. As $h-f\ge\nu+1$ and $B=DE=10^h/A-w/A$, we obtain

$$
 5^{\nu+1}\mid (w/A)K+D^2.
$$

Now use the sharpened wall estimate [below](#shells), namely
$u>0.624$ and $`1-u<0.376\,10^{-a}`$. Thus

$$
 \frac{(w/A)K+D^2}{D^2}
 =1+\frac wb\big(1+10^\nu+P10^\nu(1/u-1)\big)
 <4\cdot10^{r+\nu-a}.
$$

Indeed $w(1+10^\nu)/b<0.02$, $P/b<10.01$,
$`1/u-1<0.603\,10^{-a}`$, and $r+\nu-a=4r+2v+1$.
This proves (10b). For example, if $B$ has no prime divisor
$1\bmod4$, then $D=1$ by [the prime filter](#finite) and the
second bound gives $2g<12r+4v+3$ using $2^3<10$.

<a id="reciprocity"></a>

### A square obstruction in the high near-beta case

The following test holds under (1) whenever $i<\nu$,
$d_2=m-1$ and $d=d_5>g$. It applies on the wall and on the
two shells below. Retain $B=DE$, $j=DJ$ with $D=\gcd(B,j)$.
Then $D$ is a unitary divisor of $B$ supported on primes
$1\bmod4$ by [the common divisor argument](#finite).
In particular $D\equiv1\bmod4$. Using Jacobi symbols we have

$$
 \boxed{j\equiv\pm1\bmod5,\qquad
 \left(\frac2B\right)=-\left(\frac{5AEJ}{D}\right).} \tag{10c}
$$

Consequently if $D$ is a square, then $B\equiv3,5\bmod8$.
In particular **$B$ itself cannot be a square** at any depth
in this case, since every unitary divisor of a square is a square.

For the first assertion take (3) modulo 5 after division by
$5^{2d}$. In that formula $PX/j=2P5^{2d}/j$ and $n=3d-g>2d$.
The first coordinate contributes zero since $f<\nu$.
The result is

$$
 -4P/j\equiv (2^{m-1}j a_2/a_3)^2 \pmod5 .
$$

As $P\equiv1\bmod5$ this proves the first assertion. At 2,
(5) gives $j\equiv-P\bmod8$ since $n\ge5$.

For the second assertion $E\mid2\cdot25^d+DJ$, so
$(-2/E)=(DJ/E)$. Also $J\mid P=10ADE+1$ implies
$(E/J)=(-10AD/J)$. All symbols have coprime arguments.
Using $D\equiv1\bmod4$ twice in quadratic reciprocity now gives

$$
 1=\left(\frac{-2}{B}\right)
   (-1)^{(B-1)(j-1)/4}
   \left(\frac{-10A}{j}\right)
   \left(\frac{5AEJ}{D}\right).
$$

Indeed $(2/D)(-10A/D)=(5A/D)$. The first three factors
multiply to $-(2/B)$. For $i\ge1$, $j\equiv3\bmod4$ and
$(2/j)^{i+1}=1$ because $i=1$ or $j\equiv7\bmod8$.
For $i=0$, $j\equiv-1-2B\bmod8$, so $j\equiv1\bmod4$
and $(2/j)=-(-1/B)$. In both cases $(5/j)=1$ by the
first assertion. This proves (10c).

<a id="shells"></a>

## 3. First curvature and radius shells

Use the other two JS conditions $k+s\ge2g+2$, $k+r\ge g+1$
with $g,k,r,s\ge1$. Consider either

$$
 \begin{array}{ll}
 \text{curvature:}&N=2k+1\le4g,\\
 \text{radius:}&N=4g+1,\quad k\ge2g+2.
 \end{array}
$$

The only possible $k=1$ corner has $s\ge2g+1$, $r+g+1\le3$,
hence $g=r=1$, $s=3$. We exclude it separately below.

### A sharper bound on the error

For $k\ge2$, write $p,q,W,Y,t,\varepsilon,H,\delta$ as in
[A1-04](a1.md#a1-04). On both shells and on the first wall,

$$
 \boxed{\quad \frac18<E_{\ast}:=\frac{\mathcal E}{10^{N-2k}}<\frac38 .\quad}
 \tag{11}
$$

Indeed $r+1\le2k$ in all three regions, so $\varepsilon\le t$.
JS14 and the elementary contact and radius bounds first give
$\mathcal K\le4$ on curvature and $\mathcal K\le5$ on radius.
On the wall $\mathcal K=1$. Thus by JS5

$$
 W\le A+B=\tfrac12+t(1-H^{-1})+\mathcal K\,10^{-N}
 \le\tfrac12+1.4t .
$$

Since $W$ is a multiple of $10t$ and $r\ge1$, **$W\le1/2$**.
Put $b_0=1/2+1.686t$. JS3 and $Y\le q(1+\varepsilon Y)$ give

$$
 p+q=A+B+\varepsilon(Wp-Yq)<b_0,\qquad
 W+Y<p+q+0.286\varepsilon<0.535 .
$$

We need a signed estimate on the first term of JS10. Since
$W\ge10t$, the formula for $\Lambda$ gives
$0<\Lambda-1<0.536\varepsilon$. Also $\Lambda\mathcal B<1.02$
by JS9 and $F>1-0.534\varepsilon$. Therefore
$\widehat R=1+\varepsilon p-t\varepsilon\Lambda\mathcal B>1$,
so $F>1$. By JS7,

$$
 \mathcal B-B_0>\varepsilon(p+q/H)-\delta\zeta
 >\varepsilon\max(0,p-0.01).
$$

Indeed $p+q/H>1/(2H)$ and $\delta\zeta<\varepsilon/(10H)$.
Telescoping as in JS9 with $0.536$ in place
of $1.1$ gives

$$
 0<(\Lambda\mathcal B F-B_0)/\varepsilon<2.
$$

For $p\le1/2$, the remaining terms in $`E_{\ast}`$ are strictly above
$p-3p^2/2+(1/2-p)^2/2=1/8+p/2-p^2\ge1/8$.
For $p>1/2$, use $W\le1/2$ and the contact lower bound to get

$$
 E_{\ast}>\tfrac18-\tfrac12(p-1/2)^2+0.49t>\tfrac18 ,
$$

since $p-1/2<1.686t$ and $t\le1/100$.

For the other direction use
$Yq-q^2+\varepsilon p^2/2<0.30\varepsilon$, from
$Y\le q/(1-\varepsilon q)$ and $p,q<0.534$. Thus

$$
 E_{\ast}<2.30t+(1-W)p-\tfrac12p^2+\tfrac32(b_0-p)^2.
$$

This is convex on $W\le p\le b_0$. The value at $W$ exceeds
the value at $b_0$ by $(2b_0-1)(b_0-W)$. It follows that

$$
 E_{\ast}<2.30t+\tfrac32 b_0^2+(1-3b_0)W
 \le 2.30t+\tfrac32 b_0^2+(1-3b_0)10t<\tfrac38 ,
$$

since the linear and quadratic coefficients in $t$ are both negative.
This proves (11).

On curvature, $N$ is odd so $N\le4g-1$. Thus
$1.25<\mathcal K<3.75+0.1+0.05<4$.
On radius the exponent of the contact term is at most $-2$.
We obtain

$$
 \boxed{\begin{aligned}
 \text{curvature:}\qquad &\mathcal K\in\lbrace 2,3\rbrace,\\
 \text{radius:}\qquad &0<\mathcal K-5\psi^2
 <u/100+\tfrac38\cdot10^{4g+1-2k}.
 \end{aligned}} \tag{12}
$$

If $s>r+g+1$ and $b_2$ is a power of 10, then
$\mathcal K\equiv z\pmod{10}$ by JS5, a unit. Only $3$ remains
on curvature and only $1,3$ on radius. In particular the
$\mathcal K=5$ radius slot requires $r=3g$ whenever $b_2$ is pure.

### Consequences for the three boundary regions

* On the wall (11) sharpens (6) to

  $$
    \tfrac18\,10^{-a}<1-u<0.376\,10^{-a},\qquad u>0.624 .
  $$

  The earlier finite tests deliberately retain the wider interval (6).
* On curvature the two slots obey

  $$
    \begin{array}{c|cc}
    \mathcal K & W & Y\\ \hline
    2 & W\le 0.4 & Y<0.19\\
    3 & W\le 0.2 & Y<0.39 .
    \end{array}
  $$

  Indeed the upper bound before substituting $W\ge10t$ gives
  $`E_{\ast}<3/8-W/2+4.872t`$. Hence
  $\mathcal K<3.90-5W+48.72t$, which gives the stated $W$
  bounds for $r\ge2$ and also for $r=1$ by the step $1/10$.
  Conversely put $c=p+q$. The expression in JS10 gives

  $$
    E_{\ast}>\tfrac12c^2+Yc+(1-c-W-Y)p>\tfrac18+Y/2-1.96t,
  $$

  since $1-c-W-Y> -3.658t$ and $p<0.534$. Use $`\mathcal K>10E_{\ast}`$.
* On radius with $\mathcal K=5$, put $\mu=k-2g-2$. Then

  $$
    \boxed{u<0.100014,\qquad n\ge\mu+5=k-2g+3.}
  $$

  Indeed $u/100+0.000375+1/(20u^2)$ is below 5 at both
  endpoints of $[0.100014,1]$ and is convex. Next
  $\psi\le a_3/10^n\le 1-10^{-n}$, while the exponent in the
  contact bound is $\max(-\mu-s-1,-\mu-g-r-2)$. Thus

  $$
    9.5\,10^{-n}\le 5(1-\psi^2)
     < 0.100014\,10^{-\mu-\min(s+1,g+r+2)}
       +\tfrac38\,10^{-2\mu-3}.
  $$

  This gives $n\ge\mu+4$, and $n\ge\mu+5$ when $s\ge2$.
  We rule out the endpoint for $s=1$ next.

<a id="fifth"></a>

### The fifth radius slot

Suppose $\mathcal K=5$ and $b_2=10^\nu$, so $r=3g$,
$\nu=g+\mu+s+1$ and $h=7g+2\mu+4$. This includes $s=1$.
Write $l=n-\mu$ and $e_p=v_p(b_3)$. We show

$$
 \begin{array}{c|l}
 e_5>\nu & m\ge\nu+2,\qquad s<N\ \Longrightarrow\ 2m\ge 2k+\nu+4\\
 e_5\le\nu & 14l>2g+46,\qquad l\ne4\ \text{if }s=1.
 \end{array} \tag{12a}
$$

In particular the second row also grows with $g$.
The estimate just proved yields $`5(1-\psi^2)<0.001376\,10^{-\mu}`$,
so $\psi>0.999$. Since $\psi\le10^{m-1}/b_3$ and $u<0.101$,

$$
 0\le b_3-10^{m-1}
   \le b_3(1-\psi)<0.000014\,10^{g+l}. \tag{12b}
$$

If $e_2\le\nu$, then $\beta$ has depth $e_2$, below the unique
dyadic maximum. Thus $e_2>\nu$. If $e_5>\nu$ this already gives
$m\ge\nu+2$. If $e_5\le\nu$ then $f=\nu$. For $f<\nu$ this
follows from the 5-adic argument for (1), while $f>\nu$ would
give a unique prefix maximum above $v_5(\beta)=e_5$. Hence
$e_5\le\nu$ requires $s<N$, since $s=N$ gives $\nu\ge5g+2$
and $5^\nu>w$.

It remains to consider $s<N$. By JS5, $x\equiv4\bmod10$.
Thus $b$ is odd by reduction, and $e_2\ge\nu+2$ by C05 modulo 8.
Since $5^h>w$, we have $5^f\mid w$. Put $B=b/5^f$.
By C04, with $j$ the part of $b_3$ prime to 10,

$$
 B\ \mid\ j\frac{10^{\nu+m}+b_3}
                  {2^{\min(e_2,\nu+m)}5^{\min(e_5,\nu+m)}} . \tag{12c}
$$

If $e_5>\nu$,
(12c) gives

$$
 1.8\cdot10^{2k}<B<0.102\cdot10^{2m-\nu-2},
$$

which gives the first row of (12a).

If $e_5\le\nu$ use $B=b/5^\nu$ and
$j<0.101\cdot10^m/2^{\nu+2}$ in (12c) to get

$$
 \frac{0.99\cdot10^h}{5^\nu}
   <\frac{0.102\cdot10^{\nu+2m}}{2^{2\nu+4}},\qquad
 10^{5g+4-2l}<0.0065\,(25/2)^\nu . \tag{12d}
$$

Now $(25/2)^7<5^{11}$ and $5^\nu\le w\le10^{3g}/2$.
Taking seventh powers gives $14l>2g+46$, since
$0.0065^7/2^{11}<10^{-18}$.

At $s=1,l=4$ we have $m=\nu+2$. The difference in (12b) is
a **positive** multiple of $2^{\nu+1}$ since $e_2\ge\nu+2$.
Hence $2^\nu<0.07\cdot10^g$. Substituting
$(25/2)^\nu<2^{4\nu}$ in (12d) gives
$10^g<65\cdot0.07^4<1$, impossible. This proves the claimed
exclusion of $n=\mu+4$.

<a id="shallow"></a>

### A single remaining depth pattern for shallow first denominators

Assume $b_2=10^\nu$ and $i,f<\nu$.
On the radius shell, and on the part $s=2k+1$, $k\ge g$
of the curvature shell, the **only possible depths** are

$$
 \boxed{d_2=m-1,\quad d_5>g,\quad m=3d_5,\quad
 X=2\cdot25^{d_5}.} \tag{13}
$$

In particular both statements apply with no restriction on $u$.
For instance $s\le k+g+1$ forces $b_2$ pure by JS4 for $k\ge2$.

Indeed (2) gives $X^2>10^h$ since $A\le10^{\nu-1}$ and
$b>0.99\cdot10^h$. We also have $X^2>10^{2\nu}$.
If $d_5=m$, then $d_2\le g$ is impossible as on the wall
since $\nu\ge g+1$. Otherwise $X\le2^{2m/3}$. Using
$2^{500}<10^{151}$ in (4) yields

$$
 745m<1500(h+1+0.698g),\qquad
 X^2<10^{(604/745)(h+1+0.698g)} .
$$

On radius, $h\ge4g+5$ makes this less than $10^h$.
On the specified curvature portion,
$\nu=3k-g$ and $h\le4k-g$ give
$604(h+1+0.698g)<1490\nu$, also impossible.

For $d_5<m$, two regular depths force $d_2,d_5\le g$ by
the same incompatible high equations as on the wall.
Then $n\le2g$ and $d_2,d_5\ge n/2$, so $X\le10^{2g}$.
At $d_2=m-1$, $d_5\le g$ the same bound holds since
$m-d_5\le g+n/2$. Both contradict $h>4g$ on radius or
$\nu\ge2g$ on the specified curvature portion. This proves (13).

For (13), put $`D_{\ast}=2^{3d_5-g-1}`$. The two complementary divisors
of $BP$ satisfy

$$
 j\equiv-P25^{d_5}\pmod{D_{\ast}},\qquad
 BP/j\equiv-B\,25^{-d_5}\pmod{D_{\ast}}. \tag{14}
$$

The first congruence is (5). Multiply by $BP/j$ and cancel
the odd $P$ for the second. If $`BP<D_{\ast}^2`$, one of these divisors
is its least positive representative, leaving at most two trials.

### The $k=1$ curvature corner

Here $10^{k+g+1-s}=1$. The inequality
$Y\le q(1+0.01Y)$ from JS3 forces $Y=y=0$.
Thus $b_2=100$, $b=1000-w$, $1\le w\le5$, $\nu=2$,
$f<2$ and $i\le2$, with equality only for $w=4$.
The 5-adic beta exclusion just proved uses only $i\le\nu$
on this curvature portion (use $X^2>10^{2\nu}$).
The low range $n\le2g$ is impossible by (1). Hence $m=3d_5$,
$d_5\ge2$. Either $X=2\cdot25^{d_5}$ or $w=4$ and
$d_2=d_5$, $X=100^{d_5}$ by (3).

In testing (2) we can discard any $j$ for which $(B,j)$
has a prime divisor $p\equiv3\bmod4$. Such a prime divides
$b$ and $b_3$ but not $\beta$ since $PX+j$ is a unit there.
The sphere would have $`p\mid H_{\rm sph}`$ and at most two
unit coordinates, impossible for such a prime.
Now $X\le1000j\le1000BP<10^{10}$ gives $2\le d_5\le7$.
For each of the five $w$ and each indicated $X$, list the
divisors $j$ of $BP$ with $100j<X\le1000j$, $B\mid j(X+j)$
and the preceding prime filter. The complete list has $w=3$,
$X=2\cdot25^{d_5}$, with

$$
 \begin{array}{c|rrrr}
 d_5&4&5&5&6\\
 j&997&58823&168493&764699\\
 v_2(P25^{d_5}+j)&3&1&3&1
 \end{array}
$$

None has the required depth $3d_5-2$ in (5).

<a id="finite"></a>

## 4. Two complete finite windows

We prove that the **whole first contact wall for $g\le16$** is empty,
as is the **whole first radius shell for $g=1$, $4\le k\le13$**.
All tests below use integer comparisons.

### The common divisor list

For a given $b=10^h-w$, form $i,f,B,P$ as in Section 1.
By (2), each full prime power of $B$ divides exactly one of
$j$ and $X+j$. Thus $D_0=(B,j)$ is a unitary divisor of $B$.
By the prime filter in the $k=1$ argument, the list to use is

$$
  D_0\mid B,\qquad (D_0,B/D_0)=1,\qquad
  p\mid D_0\ \Longrightarrow\ p\equiv1\bmod4,\qquad
  j=D_0 J,\quad J\mid P. \tag{15}
$$

In particular the remaining complement test is $B/D_0\mid X+j$.
Even without (1), (15) holds with $j$ the part of $b_3$ prime
to 10. Indeed for $p\mid B$, $p\mid b_3$ makes
$10^{\nu+m}+b_3$ a unit, so C04 requires the **full** power
of $p$ in $B$ to divide $b_3$ and conversely. When $p\nmid b_3$,
that power divides $10^{\nu+m}+b_3$.

For a high depth $m=3d_5$, set $d=d_5$ locally. For any proposed
sequence $X(d)$ below, take the first positive $d$ with
$X(d)>Z_0:=10^\nu j$ and keep it only if

$$
  d>g,\qquad X(d)\le10 Z_0,\qquad B/D_0\mid X(d)+j .
  \tag{16}
$$

This is exhaustive since the successive ratios are 25 or 100.

### The wall through $g=16$

In fact $i<\nu$ holds through $r=12$, since
$2^\nu\ge2^{3r+3}>0.534\cdot10^r$ there.
Thus for $g\le16$ we have $r\le4$, so the regular and the
low near-beta cases have already been excluded in Section 2.
For the high near-beta case use the following loops.

```text
for g = 5,...,16 and r = 1,...,floor((g-2)/3):
  for nu = g+1,...,2g-3r-1 and 1 <= w < 534*10^r/1000:
    form (15) for b = 10^(2g-r)-w
    for each j take (16) with X(d) = 2*25^d
    require 1000*Z0 > 529*X and v2(P*25^d+j) = 3*d-g-1
```

The final tests are (6) weakened to $u>0.529$, and (5).
For $g=5,\ldots,16$ the respective numbers of entries in (15),
counting each $r,\nu,w$ separately, are

$$
 \begin{array}{c|rrrrrr}
 g&5&6&7&8&9&10\\
 \#j&184&432&414&4000&10952&85440\\
 g&11&12&13&14&15&16\\
 \#j&54856&94076&210588&774664&1536186&2344152
 \end{array}
$$

No entry passes all the tests.

### The radius shell at $g=1$

Here $N=5$, $1\le r\le3$, $1\le s\le5$, and $s=5$ when
$r<3$. By JS4, $y=0$ and $\nu=k-2+s\ge3$. For
$1\le w<0.534\cdot10^r$ we have $i=v_2(w)\le9$,
$f=v_5(w)\le3$, $A\mid w$. We have $u<28/125$ since
for $u\ge28/125$ the bound (12) would give

$$
  1\le\mathcal K< u/100+0.000375+1/(20u^2)<1
$$

by convexity and the endpoint values on $[28/125,1]$.

First take $f<\nu$. The 5-adic proof of (1) is independent of $i$.
If $i\ge\nu+m$, then $v_2(b_3)\ge i$ by the word and sphere,
as a smaller depth would give $v_2(\beta)<i$. Consequently
$10^m>b_3\ge2^{\nu+m}5^{\nu+1}$ gives $5^m>5\cdot10^\nu$,
so $m\ge6$. This leaves only $i=\nu+m=9$. Equal tail depth
contradicts uniqueness, and greater depth gives
$v_2(\beta)=\nu+m$ below the new maximum. Thus (1) applies.
Since $A\le w$ and $\nu\ge r$, (2) again gives $X^2>10^h$.
To exclude $d_5=m$ as in the radius proof, for $d_2\le g$
use $n\le 2d_2$ and for $d_2>g$ use $m\le3d_2$ in (3).
Since $n\ge3$, the only possibility is $d_5>g$, $m=3d_5$.

Write $t=i-\nu$. The complete list from (3) is as follows.
Apply (16) to each applicable row, requiring
$\max(0,t)<d_2<m$, and $d_2\le m-2$ for the regular rows.

| Condition | $d_2$ | $X(d)$ |
|---|---|---|
| Always | $3d-1$ | $2\cdot25^d$ |
| $t=0$ | $d$ | $100^d$ |
| $t>0$, $t\equiv1\bmod3$ | $d+(2t+1)/3$ | $100^d/2^{(2t+1)/3}$ |

For the first row put $v=1+v_2(P25^d+j)$ and $a=s_2'-1$.
The depth of $2+L+D$ in (3) must be $a$, whereas those of $L$
and $2+D$ are $n$ and $v$. If $a\ne n$ require
$v=\min(a,n)$, otherwise require $v\ge n$. This finishes the
depth tests. Next require $125 Z_0<28X$.

All survivors have $r=3$. For each take $\mathcal K=1,\ldots,5$,
$1\le z<0.534\cdot10^s$. Put

$$
 x=\mathcal K+50009-100w-10^{5-s}z,\qquad
 a_1=10^{h+2}+x,\qquad a_2=10^{2k+s}-z
$$

by JS5. Retain $x\ge0$, $(z,10)=(a_1,b)=1$. Set
$b_3=10^{\nu+m}j/X$, $q=\operatorname{lcm}(b,10^\nu,b_3)$,
$\beta=10^{\nu+m}P+b_3$, $C=(10^{2k+s}a_1+a_2)10^n$.
By [C02](common.md#c02), $a_3$ satisfies

$$
  \big(\beta^2(q/b_3)^2-q^2\big)a_3^2-2q^2 C a_3
  +\beta^2\big((qa_1/b)^2+(qa_2/10^\nu)^2\big)-q^2 C^2=0.
$$

Test its discriminant for a nonnegative square.

| $k$ | List (15) | Depth tests | $u<28/125$ | Discriminants | Squares |
|---:|---:|---:|---:|---:|---:|
| 4 | 87,876 | 87 | 38 | 38,259 | 0 |
| 5 | 117,532 | 49 | 18 | 86 | 0 |
| 6 | 133,994 | 4 | 4 | 96 | 0 |
| 7 | 172,222 | 5 | 2 | 4 | 0 |
| 8 | 213,144 | 11 | 2 | 2 | 0 |
| 9 | 183,566 | 3 | 2 | 2 | 0 |
| 10 | 222,364 | 0 | 0 | 0 | 0 |
| 11 | 293,618 | 0 | 0 | 0 | 0 |
| 12 | 320,808 | 0 | 0 | 0 | 0 |
| 13 | 369,790 | 0 | 0 | 0 | 0 |

Finally $f\ge\nu$ requires $k=4,r=3,s=1,\nu=3$ and
$w=125,250,375,500$. The last forces $x<0$ by JS5.
For the other three $i<\nu$ and the **dyadic** part of (1)
still holds. We have $d_2\ge2$ by the sphere modulo 8, since
$d_2=1$ would put just the second denominator one level below
the unique maximum. Thus $m\ge3$, $n\ge2$ and (3) forces
$d_2=m-1$ or $3d_2=m+1$. By [C03](common.md#c03), $m\le94$.

For $j$ in (15), $3\le m\le94$ and these $d_2$, list

$$
 b_3=2^{3+d_2}5^a j,\qquad a\ge0,\qquad
 10^{m-1}\le b_3<28\cdot10^m/125 .
$$

The counts for $w=125,250,375$ are respectively $802,1516,301$.
None satisfies $B/D_0\mid10^{\nu+m}+b_3$. This completes the
two windows.

<a id="deep"></a>

## 5. Non-$(2S)$ entries on the wall

For $i\ge\nu$, $w$ is a multiple of $2^\nu$. There is no such
entry for $r\le12$. We now exclude **all** these entries through
$r=18$, including both regular and near-beta dyadic depths.

Use $g\ge3r+2$, $g+1\le\nu\le2g-3r-1$ and
$0<w<0.534\cdot10^r$, stopping as soon as $2^{g+1}$ reaches the
upper bound for $w$. In this range $\nu=g+1$ throughout.
The complete list of $(g,w/2^\nu)$ at each $r$ is

$$
 \begin{array}{c|l}
 r & (g,w/2^\nu)\\ \hline
 13,14,15 & (3r+2,1)\\
 16,17 & (3r+2,1),(3r+2,2),(3r+3,1)\\
 18 & (56,1),(56,2),(56,3),(57,1).
 \end{array}
$$

For each use (15) at $h=2g-r$. Here are the loops after (15).
The range for $m$ follows from (1) and [C03](common.md#c03).

```text
for m = nu+2,...,g+6*(h+nu+1)+3:
  n = m-g
  take d5 = n/2 if n is even and n < 2g
  also take d5 = g if n <= 2g
  also take d5 = m/3 if m is divisible by 3 and m > 3g
  for d2 = i-nu+1,...,m-1:
    if d2 < m-1:
      a = 2*(d2-i+nu) + [i=nu] - 1
      require a >= n if d2 = g, else a = min(n,m-d2)
    for each d5 taken:
      X = 2^(m-d2)*5^(m-d5)
      keep j from (15) with 529*X < 1000*10^nu*j < 1000*X
      require B/D0 divides X+j
```

The bracket is 1 when its condition holds and 0 otherwise. Section 2
excludes $d_5=m$ without $(2S)$, and (3) gives every other depth test.

| $r$ | List (15) | Rows after the strict interval | After divisibility |
|---:|---:|---:|---:|
| 13 | 2,048 | 1,649 | 0 |
| 14 | 32 | 31 | 0 |
| 15 | 64 | 57 | 0 |
| 16 | 2,336 | 1,300 | 0 |
| 17 | 416 | 303 | 3 |
| 18 | 896 | 577 | 0 |

In the three remaining rows $g=54$, $\nu=55$, $w=2^{55}$,
$B/D_0=11$, $a=1$. The triples $(m,d_2,d_5)$ are
$(291,290,97)$, $(330,110,110)$ and $(459,458,153)$.
All fail (6). To reproduce the divisor list at $(r,g)=(17,54)$ use

$$
 \begin{aligned}
 P={}&3^5\cdot247529\\
 &{}\cdot724250815636265063212460504343450388361\\
 &{}\cdot2295507130324053380406132822614419368770254763 .
 \end{aligned}
$$

<a id="curvature"></a>

## 6. First curvature shell through $k=3$

The **entire first curvature shell** in Section 3 is empty for
$k\le3$, including impure second denominators. This includes every
point of this shell with $g\le2$.
The $k=1$ corner was treated in Section 3. Since
$2k+1\le4g$ and $2g+2\le k+s\le3k+1$, the remaining pairs
$(g,k)$ are $(2,2),(2,3),(3,3),(4,3)$.

We give the enumeration in some detail so that the checks do not
require guessing a cutoff for $a_3$ or treating $b_2$ as pure.

### Prefix and third-denominator lists

Use $N=2k+1$. Take $1\le r\le2k-g$, $1\le s\le N$,
$\max(r+g+1,s)=N$, $k+r\ge g+1$, $k+s\ge2g+2$. Write
$\nu=k-g+s-1$, $b=10^{2k+r}-w$, $b_2=10^\nu+y$. Use

$$
  0<w<0.534\cdot10^r,\quad y\ge0,\qquad
  w10^{-r}+10^{k+g+1-s}y<0.535 .
$$

Indeed JS3 gives $W<p$, $Y\le q+\varepsilon Yq$ and
$p+q<0.534$, so $W+Y<0.535$. Put $Q=b10^{\nu+1}+b_2$,
$S=2k+r+\nu+1$, and write $x^\circ$ for the part of an integer
prime to 10.

For $p\nmid10$ set $u_p=v_p(b)$, $v_p'=v_p(b_2)$ and define

$$
  c=\prod_{u_p\ne v_p'}p^{\min(u_p,v_p')},\qquad
  U=\prod_{u_p\ne v_p'}p^{|u_p-v_p'|},\qquad P=Q/c .
$$

Then $(U,P)=1$. For $j=b_3^\circ$ the extension of (15) is

$$
  D\mid U,\quad (D,U/D)=1,\quad
  p\mid D\Longrightarrow p\equiv1\bmod4,\qquad
  j=cDJ,\quad J\mid P^\circ,\qquad U/D\mid\beta/c. \tag{17}
$$

In fact at unequal depths let $l<e$ be the two depths, so
$v_p(Q)=l$. A tail above $e$ violates C04. A tail below $e$
leaves a unique maximum and requires $v_p(\beta)\ge e$,
forcing tail depth $l$. At depth $e$, $v_p(\beta)=l$ makes
the sphere radius vanish modulo $p$ with just two unit coordinates,
hence $p\equiv1\bmod4$. At equal depths the tail exponent is
at most $v_p(Q)$ by C04. These statements give (17).

Set $A_p=m-v_p(b_3)$ for $p=2,5$, $X=2^{A_2}5^{A_5}$, allowing
negative exponents.
By C05 and the word $A_2\ge-v_2(Q)$ since an even tail of depth
above $m+v_2(Q)$ would give $v_2(\beta)$ below that depth.
By C04, $A_5\ge-\max(v_5(Q),v_5(b),v_5(b_2))$. Use

```text
for every D,J in (17):
  list all A2,A5 above the indicated lower bounds (inclusive)
      with j < X = 2^A2 * 5^A5 <= 10*j
  keep P*X + D*J = 0 modulo U/D
  take max(g+1,A2,A5) <= m <= g+6*S+3
  set n = m-g, b3 = 2^(m-A2) * 5^(m-A5) * j
```

The interval on $X$ is exactly the digit test, the congruence
is the last part of (17), and C03 gives the upper bound for $m$.
For example, to enumerate $X$ multiply by the powers clearing the
two lower bounds and list the resulting integral $2^i5^j$ in the
scaled interval. Only $2,5$ occur in the denominators, so all
modular tests here are well-defined.

### Depth tests for this list

Put $\mathcal D=QX/j=10^m Q/b_3$. For each $p=2,5$ let

$$
 \begin{gathered}
 u=v_p(b),\quad v=v_p(b_2),\quad e=v_p(b_3),\quad
 E=\max(u,v),\quad M=\max(E,e),\\
 d=v_p(\mathcal D),\quad z=v_p(1+\mathcal D),\quad
 f=v_p(2+\mathcal D).
 \end{gathered}
$$

All are independent of $m$ except $e$ and $M$.
Use the following necessary tests.

1. At a unique maximum require $e+z\ge M$ by C04.
   At $p=2$ and $M>0$ require uniqueness, and at $M\ge2$
   reject a single occurrence of $M-1$ by C05.
2. If $e=0$ proceed to the next prime. Otherwise $p\nmid a_3$,
   so $p\nmid\alpha$ and $e+z\le M$ by the word.
3. Put

   $$
     \sigma=\min(n,d)+\min(n,f)-2z,\qquad
     R=2(e-E)+[p=2,\ u=v>0].
   $$

   If $u\ne v$ or $p=2,\ u=v>0$, require $\sigma\le R$.
   If $n\notin\lbrace d,f\rbrace$ and either $v>0$ or $n>\max(d,f)$,
   require $\sigma\ge R$.

Indeed (3) applies with $D=\mathcal D$ and
$L=10^n(10^{2k+s}a_1+a_2)/a_3$ regardless of purity. Its left
side has depth at least $\sigma$ with equality under the second
condition in step 3. Its right side has depth at least $R$ with
equality under the first condition there.

For a faster loop one may first cap $m$ at $A_p+E$ for $d<0$,
and otherwise at

$$
  \max\lbrace g+d,\ g+f,\ A_p+E+\lfloor(d+f)/2\rfloor\rbrace.
$$

Indeed for $e>0,d<0$ the left side of (3) is a unit, and for
$d\ge0,n>\max(d,f)$ it has depth at most $d+f$.
The caps hold automatically for $e=0$.

Finally reject $(bb_2+bb_3+b_2b_3)/\gcd(b,b_2,b_3)^2$
equal to $3$ or $6$ modulo 9 by C05. Keep

$$
  \Delta_{\rm dec}
   =(b10^{n+2k+s})^2+(b_2 10^n)^2+b_3^2-\beta^2
$$

positive with odd part $1\bmod4$. Positivity follows directly
from $b10^{n+2k+s}>\beta$ in these ranges, and C05 gives the
odd-part test.

### Last quadratic

For each $\mathcal K=2,3$, JS5 gives $L_1 x+L_2 z=C$ where

$$
 \begin{aligned}
 L_1&=10^{N-r-g-1},\quad L_2=10^{N-s},\\
 C&=\mathcal K+10^N/2+10^{N-r-1}
      -L_1(1+10^{g+1}w)-L_2 10^{k+g+1}y .
 \end{aligned}
$$

Skip $C<L_2$. If $L_2=1$ take $(x,z)=(t,C-L_1t)$,
$T=1+\lfloor C/L_1\rfloor$. Otherwise $L_1=1$, so take
$(x,z)=(C-L_2t,t)$, $T=1+\lfloor C/L_2\rfloor$.
With $a_1=10^{2k+r+g+1}+x$, $a_2=10^{2k+s}-z$ homogenize the
constant terms by a variable $l$ and use the
[finite quadratic test](window-arithmetic.md#quadratic) on
$(l,t,a_3)$ with forms $l,t/T,a_3/10^n$. The congruence and
quadratic are exactly

$$
  \beta\mid q\alpha,\qquad
  (q\alpha)^2=\beta^2\sum_i(qa_i/b_i)^2 ,
  \qquad q=\operatorname{lcm}(b,b_2,b_3).
$$

Require $l=1$, $x\ge0$, $z>0$, positive $a_2$,
$10^{n-1}\le a_3<10^n$ and the three coprimalities.
For speed one may use the [DD sign refinements](dd-odd-windows.md#short)
at all primes of $q$. At a unique dyadic maximum use modulus
$2^{2(e-e')-1}$ in the notation of that refinement, since one of
$H\pm y_i$ has valuation one. At tied maxima with
$v_p(\beta)$ below the maximum, use the two tied coordinates
in either order. The third has denominator depth at most
$v_p(\beta)$ since each summand of $\beta$ has at least the
minimum depth. An inert prime in such a tie rejects the row.

| $(g,k)$ | Prefixes | $(D,J)$ | After interval on $X$ | After (17) | Depth tests | Mod 9 | Odd part | Quadratics | Lifts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $(2,2)$ | 111 | 1,778 | 83,084 | 17,708 | 18 | 15 | 7 | 14 | 0 |
| $(2,3)$ | 40,326 | 1,691,350 | 116,575,209 | 5,770,269 | 4,425 | 3,818 | 1,829 | 3,388 | 0 |
| $(3,3)$ | 1,657 | 42,346 | 2,737,840 | 276,719 | 67 | 57 | 26 | 52 | 0 |
| $(4,3)$ | 53 | 1,202 | 75,168 | 12,723 | 0 | 0 | 0 | 0 | 0 |

The column after (17) counts exponent pairs before appending $m$.
The final quadratic count includes both integer slots after the
$C\ge L_2$ test.
