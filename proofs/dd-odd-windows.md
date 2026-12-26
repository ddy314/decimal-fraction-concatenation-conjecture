# DD. Odd one-digit tails

Let $B=b_1$, $b=b_2$, $c=b_3\in\lbrace 1,3,5,7,9\rbrace$, $t=m_2$,
$\ell=n_2$, $n=n_3\ge2$. In DD, $\ell+n\ge t+2$.
All denominators are odd by [C05](common.md#c05), and
$c\mid 5Q$, $Q=B10^t+b$, by [C08](common.md#c08). Write

$$
 F=\beta/c,\qquad w=v_2(5Q+c),\qquad
 W=\min(w,2n),\qquad J=\frac{5Q+c}{c\,2^W}.
$$

Thus $w\ge1$, $J$ is a positive integer, and $F=2^{W+1}J-1$.
The truncation in $W$ is relevant only for $w>2n$.

We prove three restrictions.

* The dyadic depth of the prefix is determined for $w\le2n-2$.
  For $w\ge2n$ both prefix numerators are divisible by $2^n$
  even after removing common dyadic content.
* Every such DD lift with $t\ge2$ satisfies
  $9^n<10^{125}J^{33}$.
* The finite tests in [Sections 4](#small-cofactor) and [5](#short)
  exclude $J\le10000$ or $t\le4$, including the complementary
  classes in DD-02. At $t=5$ they also exclude $c=5$ at every
  depth and all other tails for $w\ge2n-2$.

The [two prefix divisibilities](dd-odd-depth.md#two) give separate
restrictions at arbitrary $t$ and $J$. In particular, the
[second denominator bound](dd-odd-depth.md#second) is independent
of the surplus in the digit lengths.

<a id="depth"></a>

## 1. The two dyadic factors

In [C02](common.md#c02), divide the sphere coordinates and $H$
by the largest power $2^z$ common to the three coordinates.
Denote the results by $Y_i,H'$, and set $x_i=a_i/2^z$, which
are integers since $q=\operatorname{lcm}(B,b,c)$ is odd. The
primitive sphere modulo 4 has one odd coordinate and $H'$ odd.
The word modulo 2 makes that coordinate $Y_3$, so $z=v_2(a_3)$.
Set

$$
 d=\min(v_2(x_1),v_2(x_2)),\quad
 \sigma=\begin{cases}1&v_2(x_1)=v_2(x_2),\\0&\text{otherwise},\end{cases}
 \quad C=10^\ell x_1+x_2 .
$$

We have $d\ge1$. The two exact word identities are

$$
 \beta(H'-Y_3)=q10^n C-10QY_3,\qquad
 \beta(H'+Y_3)=q10^n C+2(5Q+c)Y_3.
$$

The first factor has depth one. On the sphere their product has
depth $2d+\sigma$, by reduction of the two squares modulo 4.
Consequently

$$
 2d+\sigma-1=v_2(q10^n C+2(5Q+c)Y_3)
 \ \ge\ \min(n+d,w+1). \tag{1}
$$

If $d<n$, then $n+d>2d$, so $w+1=2d+\sigma-1$.
If $w\le2n-3$, the alternative $d\ge n$ is impossible because
$w+1\le2n-2<n+d$ and $2d+\sigma-1\ge2n-1$.
At $w=2n-2$, (1) forces $d=n$ and $\sigma=0$.
Thus

$$
 \boxed{\begin{array}{ll}
 w\le2n-2:& d=1+\lfloor w/2\rfloor,\quad \sigma=w\bmod 2,\\
 w\ge2n:&d\ge n,\quad d=n\ \Longrightarrow\ \sigma=1 .
 \end{array}} \tag{2}
$$

Indeed for $w\ge2n$, $d=n$ gives depth at least $2n$ on
the right of (1). The missing value $w=2n-1$ is excluded
by [DD-02](dd.md#dd-02), recalled in Section 5.

There is a sign test at the old endpoint. If $w=2n-2$, write
$C_0=(5Q+c)/2^w$ and $X_i=x_i/2^n$ for $i=1,2$.
Reduce the product of the two word identities divided by
$2^{2n}$ modulo 4. Its left side is $1$ since exactly one $X_i$
is odd. Its right side is $-QC_0-2X_2$ since odd squares
are $1$ modulo 4. Thus $QC_0\equiv1\bmod4$ requires $X_2$
odd and $QC_0\equiv3\bmod4$ requires $X_1$ odd.
In particular, throughout the odd one-digit problem

$$
 M=2^{\min(n,\,1+\lfloor w/2\rfloor)}\mid\gcd(a_1,a_2),
 \qquad M^2\ge 2^W. \tag{3}
$$

<a id="five"></a>

## 2. The tail 5

For $c=5$, put $i=v_5(B)$ and $j=v_5(b)$. The only possibilities are

$$
 \begin{array}{c|l}
 (i,j)&\text{additional condition}\\ \hline
 (0,0)&25\mid Q+1\\
 (i,0),\ i\ge2&i=1+v_5(2Q+1)\\
 (a,a),\ a\ge1&
 v_5\big((a_1 b/5^a)^2+(a_2 B/5^a)^2\big)
 \ge 2a-2+\min(a,n)
 \end{array} \tag{4}
$$

In the last row equality holds if $a\ne n$.

To see this, $\alpha$ is a 5-unit, $\beta=5(2Q+1)$.
When $j>0$, $2Q+1$ is a unit. A unique depth above one in
the prefix contradicts C04. If only one prefix denominator
has depth one and the other depth zero, the sphere has two
unit coordinates and the word makes $H$ a unit, impossible
modulo 5. The same argument excludes $(1,0)$, since then
$v_5(\beta)$ is forced to equal one. If $i>1$ and $j=0$,
the first coordinate is uniquely maximal, hence $H$ is a
unit and $v_5(\beta)=i$.

For the first and last rows use

$$
 (\alpha-Fa_3)(\alpha+Fa_3)=25F^2(r_1^2+r_2^2),\qquad F=2Q+1 .
$$

When $i=j=0$, $F$ is a unit and $\alpha\equiv a_3\bmod25$.
Thus $F^2\equiv1\bmod25$. Since $5\nmid Q$, $F\equiv-1\bmod25$.
When $i=j=a>0$, $v_5(Q)=a$, $`5\nmid C_{12}=10^\ell a_1+a_2`$,
and $`\alpha-Fa_3=10^n C_{12}-2Qa_3`$, while the plus factor
is a unit. This proves (4). In particular for $t\ge2$ the
first row requires $b\equiv-1\bmod25$.

<a id="growth"></a>

## 3. An effective lower bound on the remaining factor

Let $t\ge2$, $D=\gcd(B,b)$ and $T=D\min(B,b)$.
A useful denominator for **both** $\mathcal R$ and $r_3$ is
$cBb/D^2$. Indeed the denominator of $\mathcal R$ divides
$\gcd(q,\beta)$. At a prime where $v_p(D)>v_p(c)$, $\beta$
has depth $v_p(c)$. Elsewhere
$\max(v_p(B),v_p(b),v_p(c))\le v_p(c)+|v_p(B)-v_p(b)|$.
This proves the assertion prime by prime. In particular,

$$
 \mathcal R-r_3\ge\frac{D^2}{cBb}. \tag{5}
$$

The DD word gives $r_1/\mathcal R<\beta/(B10^{\ell+n})<1/5$,
since $\beta<20B10^t$. Therefore

$$
 a_1 10^\ell<\frac54 F\left(1+\frac{c10^\ell}{b10^n}\right).
$$

If $4cF\ge M b10^n$, then $5^n\le10^n/2^{W/2}<8J$
by (3), $F<2^{W+1}J$ and $b>c$. Otherwise the second term on
the right is less than $5a_1 10^\ell/16$, so $a_1a_2<2F$.
By (3), $\max(a_1,a_2)<2F/M$. Multiply (5) by
$\mathcal R+r_3>2\cdot10^{n-1}/c$, and bound $r_1^2+r_2^2$
above with this maximum. Since $10Bb<cF$, the result is

$$
 T^2 < \frac{4c^3 F^3}{10^n M^2}
 <\frac{32c^3\,2^{2W}J^3}{10^n}. \tag{6}
$$

For the opposite inequality, $F<111Bb/c$.
If $b\le B$, [C04](common.md#c04) gives
$B\le cD(10b+c)<11cDb$, so $F<1221T^2$.
If $B<b$, set $d_0=\gcd(b,\operatorname{lcm}(B,c))\le cD$.
Again by C04,

$$
 U=\frac{(10^{t+1}B+c)d_0}{b}\in\mathbb Z,\qquad
 U(5Q+c)\equiv c(U+5d_0)\pmod{2^t}.
$$

Hence $2^{\min(w,t)}\le U+5d_0<106cT$.
When $w\ge t$, $b^3<10^{3t}<2^{10t}<(106cT)^{10}$, giving
$`F^3<111^3\,106^{10}c^7T^{13}<10^{34}T^{13}`$.
The case $b\le B$ already satisfies this last bound. We have proved

$$
 2^W<1000T\quad\text{or}\quad F^3<10^{34}T^{13}. \tag{7}
$$

The first alternative with (6) gives $10^n<10^{11}J^3$.
For the second, use $F\ge2^WJ$, square (7) and use (6) to the
thirteenth power. This gives

$$
 10^{13n}<10^{68}(32c^3)^{13}2^{20W}J^{33}
 <10^{125}2^{40n}J^{33}.
$$

Since $9\cdot2^{40}<10^{13}$, including the earlier case
$5^n<8J$ we conclude

$$
 \boxed{9^n<10^{125}J^{33}.} \tag{8}
$$

<a id="small-cofactor"></a>

## 4. Eliminating $J\le10000$ for arbitrarily long prefixes

First assume $t\ge5$. By (8), $9^n<10^{257}<9^{270}$, hence
$W\le538$. All the remaining work here is on **denominators**.
For clarity, form the set of distinct products

$$
 \mathcal L=\lbrace 2^i j:1\le i\le538,\ 1\le j\le10000\rbrace.
$$

Each such product $L$ gives at most one prefix word
$Q=c(L-1)/5$ for each $c$. The following is a complete integer
test. Division with remainder is denoted by `divmod`.

```text
for L in the set of distinct products:
  for c in {1,3,5,7,9}:
    skip unless c*(L-1) is divisible by 5
    Q = c*(L-1)/5
    skip if Q < 110000
    for t = 5,...,digits(Q)-1:
      B,b = divmod(Q,10^t)
      skip if b < 10^(t-1) or B is even
      skip if B > 11*c*b^2
      skip unless B divides b*c*(10*b+c)
      skip unless b divides B*c*(10^(t+1)*B+c)
      record B,b,c
```

The size cut follows from C04 as in Section 3, and the two
product tests weaken exactly the corresponding lcm divisibilities.
The counts are $`4\,809\,769`$ pairs $(L,c)$ after the $Q$ cut,
$`175\,627\,803`$ valid odd splits, $`2\,411\,419`$ after the size
and first product tests, and the following three after the second.

| $B$ | $b$ | $c$ | Common prime $p$ |
|---:|---:|---:|---:|
| 1317 | 10975 | 5 | 439 |
| 3795 | 18975 | 5 | 3 |
| 98163 | 490815 | 5 | 3 |

In every row $p\nmid\beta$ and $p\mid q$, forcing $p\mid H$.
At least one of the first two sphere coordinates is a unit and
the last vanishes modulo $p$. This contradicts $p\equiv3\bmod4$.

<a id="short"></a>

## 5. Short middle denominators

The case $t=1$ is [C09](common.md#c09).
For $2\le t\le5$ the following calculation makes no restriction
on $J$. At $t=5$ we only take $c=5$ or $w\ge2n-2$. Use [the finite quadratic test](window-arithmetic.md#quadratic)
with the inputs below. We give the bounds in detail since
a cutoff on the last numerator alone would not suffice.

For odd $b$ of length $t$ and $c\in\lbrace 1,3,5,7,9\rbrace$, list
$B\mid\operatorname{lcm}(b,c,10b+c)$. Keep
$b\mid\operatorname{lcm}(B,c,10^{t+1}B+c)$ and $c\mid10Q$.
Use these additional filters.

1. Set $z=\gcd(B,b,c)$. Reject $(Bb+Bc+bc)/z^2\equiv3,6\bmod9$
   by [D9-general](common.md#c05). Removing a further unit square
   preserves the rejected set.
2. For each $p^e\parallel q$ with $p\equiv3\bmod4$ require
   $p^e\mid\beta$. Otherwise $p\mid H$ and at most two
   coordinates attain maximal depth, as in Section 4.
3. Use the three depth patterns in (4), including the first two
   additional conditions. The last row's numerator condition
   is unnecessary.

Loop over $1\le\ell\le6\max(m_1,t)+4$ and
$2\le n\le6\max(m_1,t)+4$ by [C11](common.md#c11).
Require $\ell+n\ge t+2$ and $10^\ell>M$.
With $C_0=(5Q+c)/2^w$, reject

$$
 \begin{gathered}
 w\le2n-4,\ QC_0\equiv1\bmod4,\qquad
 w=2n-3,\ QC_0\equiv3\bmod4,\qquad
 w=2n-1 .
 \end{gathered}
$$

Indeed $`\Delta_{\rm dec}=10^{2n}(B^2 10^{2\ell}+b^2)-20Q(5Q+c)`$.
The odd parts in these ranges are respectively $-QC_0$,
$2-QC_0$ and $1-2QC_0$ modulo 4, which must be 1 by C05.

Let $P=10^\ell$, $Z=10^n$. By the first bound in Section 3
and $F=\beta/c$, a strict upper bound for $a_1$ is
$5\beta(cP+bZ)/(4bcPZ)$. Write $X$ for its ceiling minus one.
The positive integer gaps $H-y_2,H-y_3$ have upper bounds

$$
 V_2=\left\lfloor\frac{qb}{2\cdot10^{\ell-1}}
 \left(\frac{X^2}{B^2}+\frac{Z^2}{c^2}\right)\right\rfloor,\qquad
 V_3=\left\lfloor\frac{qc}{2\cdot10^{n-1}}
 \left(\frac{X^2}{B^2}+\frac{P^2}{b^2}\right)\right\rfloor .
$$

This follows by dividing $H^2-y_i^2$ by $H+y_i>2y_i$.
Discard $X<M$ or $\min(V_2,V_3)<1$.

For each remaining row set $\mathbf x=(a_1,a_2,a_3)$,
$\alpha=PZ a_1+Z a_2+a_3$, $H=q\alpha/\beta$.
Use the lattice $M\mid a_1,a_2$ and $\beta\mid q\alpha$.
The quadratic to test is

$$
 (q\alpha)^2-\beta^2\sum_i(q a_i/b_i)^2=0. \tag{9}
$$

Take the three bounded linear forms $a_1/(X+1)$,
$a_2/P$, $a_3/Z$, replacing either of the last two by
$(H-y_i)/V_i$ when its gap upper bound is smaller than the
numerator scale. Keep at most one such replacement, choosing
the smaller relative bound. If the three forms are dependent
use the original three. Each has absolute value at most one.
Check the original positive digit intervals and coprimalities
on any zeros.

For a shorter calculation one may split the lattice as follows,
with all choices independent. Let $p^e\parallel q$.

* If $b_i$ is uniquely deepest and the second depth is $e'<e$,
  then $H\equiv\pm y_i\bmod p^{2(e-e')}$ because $p$ is odd,
  $y_i$ is a unit, and $(H-y_i)(H+y_i)$ is divisible by
  this modulus. Test both signs.
* Otherwise if $a=v_p(\beta)<e$, the tie must be between
  $B,b$ and $v_p(c)\le a$. Indeed a tie with $c$ would
  make $\beta$ divisible by $p^e$. Thus $p^{e-a}\mid H,y_3$
  and $y_1,y_2$ are units. Use both square roots of $-1$ modulo
  $p^{2(e-a)}$ in $`y_1\equiv\sqrt{-1}\,y_2`$. There are two
  since the inert case has been discarded and each root lifts
  uniquely by its nonzero derivative.

| $t$ | Denominator triples | Rows $(B,b,c,\ell,n)$ | Lifts |
|---:|---:|---:|---:|
| 2 | 183 | 4,177 | 0 |
| 3 | 1,659 | 80,342 | 0 |
| 4 | 16,640 | 1,392,726 | 0 |

The row counts precede the optional sign splits. At $t=5$ use
one additional test after counting the rows. For each prime
$p\equiv3\bmod4$ up to $199$, require $`v_p(\Delta_{\rm dec})`$
even by C05. Here $`\Delta_{\rm dec}>0`$ since
$B10^{\ell+n}>\beta$, and $`\Delta_{\rm dec}`$ is the squared
length of the word vector minus $\beta^2$.

| Range at $t=5$ | Triples | Rows | After the prime tests | Lifts |
|---|---:|---:|---:|---:|
| $c=5$, all $w$ | 26,749 | 3,252,436 | 1,961,220 | 0 |
| $c\ne5$, $w\ge2n-2$ | 148,259 | 590,990 | 372,881 | 0 |

In the second row count the denominator triples before imposing
$n\le1+\lfloor w/2\rfloor$. No conclusion for the lower depths
with $c\ne5$ at $t=5$ is needed for Section 4.

<a id="canonical"></a>

## 6. An effective finite check in the canonical region

This section is independent of the one-digit assumption. In the
[canonical chart](dd.md#dd-06) we prove

$$
 \boxed{S=m_1+m_2\le8,\quad 5n_3\ge29S
 \quad\Longrightarrow\quad\varnothing .} \tag{10}
$$

This covers $\delta\le1/2$ at these $S$ since $`c_{\ast}-1/2>5.8`$.
There is no assertion that $8$ is a cutoff for the Subspace Theorem.

Write $a=b_1$, $b=b_2$, $m=m_3$, $n=n_3$, $N=\lceil29S/5\rceil$.
For a positive integer $x$ write $x^\circ$ for its part coprime to
10. Use the canonical parameters

$$
 Q=a10^{m_2}+b,\quad U\mid Q^\circ,\quad V\mid a^\circ b^\circ,
 \quad (U,V)=1,\quad F=5^T,\quad
 \eta=VQ/U,\quad b_3=10^m\eta/(2F),\quad 2^H Z=FU+V ,
$$

where $Z$ is odd and $T\ge1$. Set $\gamma_0=a^\circ b^\circ/V$.
Every prime of $V$ is $1\bmod4$. Indeed if $p\mid V$ then $p\nmid U$,
$v_p(\beta)=v_p(Q)$ and $v_p(b_3)>v_p(Q)$. Thus $p$ divides
the sphere radius, while at least one of the first two coordinates
vanishes modulo $p$ and at least one of the three is a unit.
This is impossible at an inert prime.

The digit constraint is $\eta<2F\le10\eta$. In particular
$F<5\cdot10^{2S}$, so $T\le3S$ by $5^3>10^2$, $n>T$, and
$4F10^{-n}<1/100$. For $p=2,5$ put $q_p=v_p(Q)$ and
$e_p=\max(v_p(a),v_p(b))$. The actual depths of $b_3$ are
$m-1+q_2$ and $m-T+q_5$. The tail is uniquely dyadically maximal
and divisible by 5. Thus

$$
 m\ge m_-=\max(2,e_2-q_2+2,T-q_5+1).
$$

### A denominator-only upper bound

Put $C=10^{n_2}a_1+a_2$, $D=2FU/V$, $L=10^n C/a_3$.
The quotient $\mathcal R/r_3=(1+L)/(1+D)$ gives (3) of
[the contact calculation](a1-contact-windows.md#complement).
The depth of $(r_1^2+r_2^2)/r_3^2$ at $p$ is at least
$2(v_p(b_3)-e_p)$. At 5 the word gives depth $T$ since
$n>T$. At 2 it gives depth $H+2$ when $H+1<N$ since
$v_2(D)=1$, $v_2(2+D)=H+1$. Hence $m\le m_+$, where

$$
 m_5=\lfloor3T/2\rfloor+e_5-q_5,\qquad
 m_2'=\lfloor H/2\rfloor+2+e_2-q_2,\qquad
 m_+=\begin{cases}
 \min(m_5,m_2')&H+1<N,\\
 m_5&H+1\ge N .
 \end{cases} \tag{11}
$$

The second line allows all possible cancellation at the upper endpoint.

Next, $\gamma_0 b_3(\mathcal R-r_3)$ is a positive integer divisible
by $2F$. Away from 2 and 5 this follows from
$q\mid (ab/V)b_3$, since $V\mid\gcd(ab,b_3)$.
At 2 and 5 use

$$
 b_3(\mathcal R-r_3)=\frac{V10^n C-2F U a_3}{V+2F U}.
$$

The denominator is a unit at both primes. Put $u=b_3/10^m$ and
$\xi=1/(100a^2)+1/(4b^2)$. As $a_1<C/10$ and $a_2<C/2$,
$r_1^2+r_2^2<\xi C^2$. The gap bound and $\mathcal R+r_3>2r_3$
therefore give $4F a_3<\gamma_0 b_3^2\xi C^2$.
Using $\mathcal R>C10^{n-m}/(Q+u)$ we find

$$
 \frac{10^{2(n-m)}}{(Q+u)^2}
 <\xi+\frac{a_3^2}{b_3^2 C^2}
 <\xi\left(1+\frac{\gamma_0\,10^n}{4F}\right).
$$

Consequently every surviving row satisfies the strict test

$$
 \boxed{40000\,a^2b^2F\,10^N
 <101\gamma_0 (Q+1)^2(b^2+25a^2)\,10^{2m_+}.} \tag{12}
$$

### Integer evaluation

For $S=2,\ldots,8$ take every $S$-digit $Q$ and each of its splits
into two nonempty decimal blocks $a,b$ without a leading zero.
Loop over the divisors $U,V$ specified above, including the prime
restriction on $V$, then $1\le T\le3S$ with
$\eta<2\cdot5^T\le10\eta$. Compute $H=v_2(FU+V)$ and (11).
After $m_-\le m_+$ use the quick necessary test

$$
 400F\min(a,b)^2\,10^N
 <26(\gamma_0+1)\,10^{2S+2m_+}.
$$

This follows directly from the penultimate display with
$4F10^{-n}<1$, $Q+u<10^S$ and
$100\xi\le26/\min(a,b)^2$.

| $S$ | Prefix splits | $(a,b,U,V,T)$ | $m_-\le m_+$ | Quick test |
|---:|---:|---:|---:|---:|
| 2 | 81 | 263 | 65 | 0 |
| 3 | 1,620 | 9,828 | 2,240 | 0 |
| 4 | 24,300 | 222,011 | 40,031 | 0 |
| 5 | 324,000 | 4,246,394 | 580,180 | 0 |
| 6 | 4,050,000 | 71,515,769 | 7,541,929 | 0 |
| 7 | 48,600,000 | 1,101,470,692 | 93,197,727 | 0 |
| 8 | 567,000,000 | 16,295,811,237 | 1,107,754,603 | 2 |

The two remaining $(a,b,U,V,T,H,m_+)$ are
$(5513216,1,7,673,14,12,21)$ and
$(8912896,1,1,17,14,1,21)$. Both have $\gamma_0=1$,
$N=47$ and fail (12). This proves (10) without enumerating any
numerators. For larger $S$, (11)–(12) remain necessary tests.
