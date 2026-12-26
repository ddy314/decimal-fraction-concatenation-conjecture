# DD. Descent by reflection in the odd one-digit problem

<a id="result"></a>

## 1. A necessary reversal of the prefix sizes

Use the [odd one-digit notation](dd-power-test.md#result),
with $t=m_2$, $n=n_3\ge2$, $Z=10^n$, $T=10^{t+1}$,
$L=10^k$, $D=\gcd(b_1,b_2)$ and $U=D(10b_2+c)/b_1$.
Throughout this note the depth is **high**, meaning
$w=2n-2$ or $w\ge2n$.

* **Unconditionally**, with $D,U$ bounded, each strip
  $|q_0 k-p_0(t+1)|\le A$ for fixed positive integers
  $p_0,q_0$ and fixed $A$ contains only finitely many lifts
  satisfying $U\le ZD/2$. In particular this holds for
  bounded $D$ and $b_1\ge b_2$. Any infinite sequence in
  a strip with $D,U$ bounded requires the reduced fraction
  $p_0/q_0$ to have even numerator and odd denominator.
* **Under [(V)](window-torus.md#scope)**, if $\log(DU)=o(t)$,
  then eventually
  $$
    \boxed{U>ZD/2,\qquad b_1<2(10b_2+c)/Z.} \tag{1}
  $$
  In particular **$t\ll\log(2D)$ when $b_1\ge b_2$**.
  Also $`U\ll_\epsilon D^{3+\epsilon}`$ for each $\epsilon>0$
  along such a sequence. These conclusions apply to $c=5$
  with $5\nmid D$ and $5\mid b_1 b_2$ assuming only
  $\log D=o(t)$. The reduced fraction of each limiting slope
  $k/(t+1)$ in this setting has even numerator and odd denominator.

The proof of the obstruction (1) for polynomial identities
is independent of (V). It uses the two prefix signs together.
Whichever sign is chosen at a root, an inner product loses
its pole if the sign at the reflected root agrees. This
permits descent to odd degree in the case needed for the stronger
[dyadic displacement estimate](dd-power-test.md#shift).
The [odd-prime argument](#inert) also forces every prime
of $DU/\gcd(D,c)^2$ to be $1\bmod4$ in these identities.
The [two-weight argument](dd-two-weights.md#result)
uses the reflection step here and rules out the reversed
order as well when $\log(DU)=o(t)$ under (V).

<a id="square"></a>

## 2. Neither shifted binomial has square constant ratio

We first prove an arithmetic fact for the actual denominators.
For $t\ge2$ and $w\ge2$, write
$$
 \begin{gathered}
 b_1=DX,\qquad b_2=DY,\quad (X,Y)=1,\qquad
 RY=DT+U,\qquad UX=10DY+c,\\
 C_Y=U/D,\qquad C_X=(10DU+cR)/D^2 .
 \end{gathered} \tag{2}
$$
Let $a$ have the parity of $t+1$. We claim that
$$
 \boxed{C_Y/10^a,\qquad C_X/10^{a+1}
              \ \text{are both nonsquares in }\mathbb Q.} \tag{3}
$$

### Removing the common part of the tail

Put
$$
 H=\gcd(D,c),\qquad D'=D/H,\quad C=c/H,\quad
 U'=U/H,\quad R'=R/H .
$$
These are integers. In fact for a prime $p\mid H$ let
$i=v_p(D)$ and $j=v_p(c)$. When $i<j$, $p\ne5$
and $p^{j-i}\mid TX+10Y$ by [C08](common.md#c08),
so both $X,Y$ are units there and $p^j\mid R$.
When $i\ge j$ and one of $X,Y$ has positive depth,
that prefix denominator is uniquely deepest, so
[C04](common.md#c04) gives $v_p(RXY)\ge i+v_p(XY)$.
If both are units, $p^j\mid R$ directly.
This proves $H\mid R$, hence $H\mid U$ by (2).

We have
$$
 R'Y=D'T+U',\qquad U'X=10D'Y+C,\qquad
 R'XY=D'(TX+10Y)+C.
$$
In particular $D'$ is coprime to $R'U'$,
and $\gcd(R',U')$ divides a power of 5 by oddness.
Every prime of $C$ other than 5 divides $R'$,
again by C08 and $(X,Y)=1$. Also
$$
 5D'U'+CR'\equiv0\bmod4 \tag{4}
$$
by [the simultaneous congruences](dd-odd-depth.md#two)
since $H$ is odd.

### The two residue tests

If the first number in (3) is a square, $a$ is even by
the valuation at 2, so $T$ is a square and $U'/D'$ is a
square. For every $p\mid R'$ other than 5 the congruence
$U'/D'\equiv-T\bmod p$ gives $p\equiv1\bmod4$.
Thus both $C,R'$ are $1\bmod4$. Since $D'U'$ is a square
as well, this contradicts (4).

If the second number is a square, $a+1$ is even,
$10T$ is a square, and
$$
 N=10D'U'+CR'
$$
is an odd integral square. For each $p\mid R'$ other than
5 we have $N\equiv-10(D')^2 T\bmod p$, so again
$C,R'\equiv1\bmod4$. But $N\equiv3\bmod4$. This proves (3).

<a id="even"></a>

## 3. When every irreducible factor is even

Here is the extra fact needed to pass from reducibility of
the two binomials to a common symmetry. Suppose $A>0$ is
a rational nonsquare with $2^{-v_2(A)}A\equiv1\bmod4$.
If $d$ is even then **every monic irreducible factor
of $s^d+A$ over $\mathbb Q$ is even**.

Write $d=2^h j$ with $j$ odd. For any root $\alpha$ put
$b=\alpha^{2^h}$ and $K=\mathbb Q(\zeta_j,b)$, so
$b^j=-A$. The degree over $\mathbb Q(\zeta_j)$ divides
$j$ since the Galois group embeds in the $j$-th roots of
unity. We show that $s^{2^h}-b$ is irreducible over $K$.

First $b$ cannot be a square there. Otherwise $-A$ is
a square already in $\mathbb Q(\zeta_j)$ by the odd degree.
At 2 this cyclotomic field is unramified since $j$ is odd
(the reduction of $s^j-1$ is separable). An odd valuation
is impossible for a square. In the even case, after removing
that power of 2 a square root would reduce to 1 in the residue
field, so would be $1\bmod 2$ and its square $1\bmod4$,
whereas the unit part of $-A$ is $3\bmod4$.

If a later quadratic step fails, $\sqrt b$ must be a
square in $K(\sqrt b)$. Indeed at the first failure a
root of $s^{2^l}-b$ with $l\ge1$ is a square in the field
it generates. For $l>1$ take the norm to $K(\sqrt b)$,
which gives $-\sqrt b$ up to the choice of the root, and
use conjugation there. Writing $(u+v\sqrt b)^2=\sqrt b$
gives $b=-4u^4$ with $u\in K$. Thus $4^j A$ is a fourth
power in $K$ and already in $\mathbb Q(\zeta_j)$, by taking
the norm through the odd degree and using Bézout.
The positive real fourth root then belongs to the abelian
extension $\mathbb Q(\zeta_j,i)$. This contradicts the fact that
$4^j A$ is a positive rational nonsquare with irreducible fourth-root
polynomial by the
[binomial criterion](https://arxiv.org/pdf/2006.03787).
Its positive root generates a real field missing the two
imaginary roots, whereas every subfield of an abelian
extension is Galois. This finishes the irreducibility assertion.
In particular $\alpha$ and $-\alpha$ are conjugate over
$\mathbb Q$, proving the claim.

<a id="reflection"></a>

## 4. Reflection of the sphere

Use now the polynomial identities in the
[two settings of the power test](dd-power-test.md#test).
For the conditional setting specialize to rational coefficients
on a set in the ultrafilter. In particular we have
$$
 T=10^a s^d,\qquad L=10^b s^m,\qquad d,m>0,
 \qquad X,Y,x=a_1,y=a_2\in\mathbb Q[s],\qquad z=a_3>0
$$
where $z,D,U,R,c,Z$ are constants in $s$. The degrees of
$X,Y,x,y$ are $d,d,d,d+m$ by (2) and
[the size estimates](dd-first-factor.md#result).
The polynomials $x,X$ are coprime, as are $y,Y$, by
[the common factor argument](dd-slope-directions.md#rays).
The polynomials $X,Y$ are relatively prime and squarefree
by (2). Put
$$
 \alpha=TLx+Zy+z,\quad
 v=(\mathcal R,r_1,r_2,r_3)
   =\left(\frac{\alpha}{RXY},\frac{x}{DX},
                   \frac{y}{DY},\frac zc\right).
$$
The sphere says $\langle v,v\rangle=0$ for the symmetric form
with diagonal $1,-1,-1,-1$. The polynomial $\alpha$ has no
real zero. Indeed
$$
 D^2\alpha^2=R^2\big(Y^2 x^2+X^2 y^2+(DXYz/c)^2\big)
$$
and at a zero of $X$ or $Y$ one of the first two terms
is nonzero. Thus $2d+m=\deg\alpha$ is even, so $m$ is even.

<a id="inert"></a>

### The odd primes in the common parameters

First, every prime of $D'$ is $1\bmod4$. At such a prime
the two prefix denominators have equal depth strictly
greater than that of $c$, since $X,Y$ are units. The
valuation of $\beta$ is that of $c$, so on clearing that
common prefix depth the sphere equates the sum of two
nonzero squares to zero modulo the prime.

We use the [rational function norm](dd-power-test.md#shift)
$$
 \begin{aligned}
 r&=DT/U,\qquad Q=cR/(DU)=CR'/(D'U'),\\
 \Phi&=(10(1+r)+Q)^2\big(r^2L^2-(1+r)^2\big)
          +Z^2(1+r)^2+Q^2 .
 \end{aligned} \tag{6}
$$
For a prime $p\equiv3\bmod4$ and an irrational real
weight on $s$, the unique term of least weight in $\Phi$,
including coefficient valuations at $p$, has even exponent
and even coefficient valuation. Indeed the prime stays
prime in $\mathbb Z[i]$. In the product $f\bar f$ of
rational functions the leading terms are conjugate for
this valuation, with integral coefficient valuations.

If $p\mid U'$, put $h=v_p(U')>0$. Then $v_p(Q)=-h$
by Section 2. The constant term of $\Phi$ is
$Z^2-100-20Q$, of valuation $-h$. Give $s$ sufficiently
large positive weight. The constant term leads and hence
$h$ is even. Thus $U/D=U'/D'\equiv1\bmod4$.

### The reflection

We need the stronger displacement inequality
[(9) in the power test](dd-power-test.md#shift).
For odd $d$ it applies directly. Suppose $d$ is even.
At the original argument, $t+1\equiv a\bmod2$ since it
differs from $a$ by a multiple of $d$. Also
$$
 C_X/C_Y=10+cR/(DU)\equiv1\bmod4
$$
by (4). Thus both binomials
$$
 s^d+C_Y/10^a,\qquad s^d+C_X/10^{a+1},
$$
proportional respectively to $Y,X$, satisfy the hypotheses
of Section 3 by (3). **Every irreducible factor is even.**

Consider $I(s)=\langle v(s),v(-s)\rangle$. Its only possible
finite poles are the roots of $X,Y$. At a root of $X$,
$r_1$ and $\mathcal R$ have simple poles, the other two
coordinates being regular. For one choice of sign
$\sigma=\pm1$ the function $\mathcal R-\sigma r_1$
vanishes there to order at least one, since the product
of the two signs is regular. The same choice works at
the reflected root by conjugacy. Pairing this vanishing
factor with the opposite sign at the reflected argument
shows that
$$
 \mathcal R(s)\mathcal R(-s)-r_1(s)r_1(-s)
$$
is regular there, by the half-sum of the two cross products.
The identical reasoning with $r_2$ works over $Y$.

At infinity $r_1$ is bounded, and $\mathcal R,r_2$ have
the same leading term of degree $m$ by the sphere and
positivity on the original sequence. Thus
$\mathcal R-r_2=O(s^{-m})$. The cross products with
$\mathcal R+r_2$ are bounded, so $I$ is constant.
At zero $I(0)=0$. For real $s$ two nonzero null vectors
orthogonal for this form are proportional, by equality
in Cauchy–Schwarz. Their common last coordinate is nonzero,
so $v(s)=v(-s)$ identically. Hence $x,y$ are even as well.

Replace $s$ by the parameter $s^2$, halving $d,m$.
The same proof applies again if $d$ is still even, since
the new argument remains a power of 10. Thus we reach
odd $d$ and still have even $m$. In particular the slope
in lowest terms has even numerator and odd denominator.

### A second use of the odd primes

In fact no prime $p\equiv3\bmod4$ divides $U'$. Otherwise,
with $h$ as above, give $s$ weight $(h+\theta)/d$ for
irrational $0<\theta<h$. Then $r$ has weight $\theta$
and $L$ has positive weight. The term linear in $r$ in
the part of (6) independent of $L$ is
$$
  2\big(Z^2-(10+Q)(20+Q)\big) r .
$$
It has weight $-2h+\theta<-h$. Every other nonconstant
term has weight at least $-2h+2\theta$. This gives a
unique leading term of odd exponent $d$, impossible.

Similarly **no prime $p\equiv3\bmod4$ divides both $CR'$
and $Z^2-100$**. Such a prime is coprime to $D'U'$.
In (6) the constant term vanishes modulo $p$ and the linear
coefficient just displayed is $-200\bmod p$. Giving $s$
a sufficiently small positive irrational weight again
selects the odd exponent $d$. In particular $3\nmid CR'$
since $Z=10^n$.

### The displacement

In the notation of [that inequality](dd-power-test.md#shift),
$\lambda=v_2(Z^2-100-20cR/(DU))\ge2n$ since $w\ge2n-2$
and $t\ge2n-2$ eventually. Here $n$ is bounded in the
unconditional strip setting and $n=o(t)$ in the conditional
one. A zero argument of the valuation is already impossible
by the same inequality. With $\kappa=m/d$, (7) and (9)
there give
$$
 \kappa\log_{10}\!\left(\frac{ZU}{5D}\right)
  >\log_{10}(4/5)-1+\lambda/2+\kappa(\lambda-1)
  >\kappa(2n-1).
$$
The last strict inequality uses $n\ge2$. This proves (1).

<a id="deductions"></a>

## 5. Deductions and an upper exponent

At bounded $D,U$ the [simultaneous depth bound](dd-odd-depth.md#two)
bounds $n$. In a fixed strip an infinite sequence would
give polynomial identities by the
[unconditional argument on rays](dd-slope-directions.md#rays).
The bounded-$t$ cases give only finitely many lifts as in
[the ordered case](dd-power-test.md#ordered).
Thus (1) and the asserted parity restriction follow from
Section 4. When $b_1\ge b_2$ we have $U\le(10+c/b_2)D<ZD/2$,
so bounding $D$ alone suffices here.

Under (V), if $\log(DU)=o(t)$ the
[torus argument](dd-odd-torus.md#algebraic) gives the same
identities over the field of small sequences. All degrees,
nonzero leading coefficients, coprimalities and signs used
in Section 4 persist at rational specializations on a set
in the ultrafilter. Positive leading signs follow by dominance
at the original large argument. Applying Section 4 to a
sequence violating (1) gives a contradiction. If
$t/\log(2D)$ were unbounded with $b_1\ge b_2$, then $U<19D$
would give such a sequence. For $c=5$ with $5\nmid D$
and $5\mid b_1 b_2$ the [preliminary bound](dd-power-test.md#radical)
gives $\log U=O(\log(2D))$ as asserted.

### Distinct odd powers

In either polynomial setting apply the
[binomial tests](dd-power-test.md#test) to (2).
The exceptional fourth-power case would have $4\mid d$,
so $a$ has the parity of $t+1$, and the corresponding ratio
in (3) would be a square. Therefore the two tests supply
**distinct odd primes** $p,q$ such that
$$
 \boxed{D'\ \text{is a }pq\text{-th power},\qquad
        U'\ \text{is a }p\text{-th power},\qquad
        N=10D'U'+CR'\ \text{is a }q\text{-th power}.} \tag{5}
$$
Indeed $C_Y=U'/D'$ and $C_X=N/(D')^2$ are in lowest terms.
The primes divide $t+1$ and $t+2$ respectively because
$p\mid\gcd(d,a)$ and $q\mid\gcd(d,a+1)$.
The parity conclusion for limiting slopes follows from
Section 4, since the slope of the polynomial powers is
the limiting ratio in the torus reduction.

Assume (V) and $\log(DU)=o(t)$. For sequences with $D$
bounded, $U$ stays bounded by
[(6) of the power test](dd-power-test.md#radical).
We may take $D$ tending to infinity. As $R<111D^2$
and $U>ZD/2$, we have $N\asymp D'U'$. The common divisor
of $10D'U'$ and $N$ is bounded since $(D',R'U')=1$,
$(R',U')$ is a power of 5 and $(C,U')$ is bounded.
At 5, if either prefix shares 5 with the tail the
[three patterns](dd-odd-windows.md#five) give
$5\nmid R'U'$. If the tail alone contains 5, $U$ has
valuation one, which is already excluded by (5).
For $c\ne5$ the expression $U'X=10D'Y+C$ is a unit at 5.

Apply the rational $abc$ consequence of (V) to $10D'U'/N$.
Using (5), the radical of $10D'U' N C R'$ is at most
a constant times
$$
 (D')^{1/(pq)}(U')^{1/p}N^{1/q}(D')^2 .
$$
It follows that
$$
 (1-1/p-1/q)\log U'
 \le (1+1/q+1/(pq))\log D'+o(\log D'U') .
$$
For distinct odd primes the ratio of the two coefficients
on the right and left is at most three, with equality
only for $p=5,q=3$. This follows by monotonicity and
comparison of $(3,5)$ and $(5,3)$. The left coefficient
is at least $7/15$, giving $U\le D^{3+o(1)}$ as claimed.
All subsequence conclusions here follow by applying the
argument to a sequence violating the stated bound.
