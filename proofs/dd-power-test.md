# DD. Two perfect-power obstructions and the displacement of a ray

<a id="result"></a>

## 1. Scope of the test

Keep the notation of the [odd one-digit problem](dd-odd-depth.md#two).
In particular write
$$
 \begin{gathered}
 t=m_2,\quad n=n_3\ge2,\quad k=n_2+n-t-1>0,\quad
 T=10^{t+1},\quad L=10^k,\quad Z=10^n,\\
 b_1=DX,\quad b_2=DY,\quad \gcd(X,Y)=1,\quad b_3=c,\\
 RY=DT+U,\qquad UX=10DY+c,\qquad V=RX-10D,\\
 UV=10D^2 T+cR,\qquad R<111D^2 .
 \end{gathered} \tag{1}
$$
All six integers $D,X,Y,U,V,R$ are positive and odd.
High depth means $w=2n-2$ or $w\ge2n$ with
$w=v_2(5(10^t b_1+b_2)+c)$.

Here are consequences for actual lifts.

* **Unconditionally**, if $D=1$, $b_1\ge b_2$ and the
  depth is high, every fixed strip $|qk-p(t+1)|\le A$
  for $`p,q\in\mathbb Z_{>0}`$ contains only finitely many lifts.
  This applies to all five odd digits $c$.
* **Under [the height inequality (V)](window-torus.md#scope)**,
  for $D=1$ and $b_1\ge b_2$ there are only finitely many
  lifts at high depth, with no restriction on the surplus.
  At arbitrary depth in this range, outside a finite set
  the only remaining triples $(c,U,R)$ are
  $$
  (1,1,17),\qquad (5,1,23). \tag{2}
  $$
* **Under (V)** the unique-five pattern with $D=1$ is finite
  even when $b_1<b_2$. For the other tail-5 pattern with
  $D=1$, the parameters $U,R$ are bounded over all lifts.
  For arbitrary $D$ that pattern with $5\nmid D$ satisfies
  $U\ll (2D)^C$ for an absolute $C$ under (V).
* **Under (V)** we have [the length bound](#second-scale)
  $`n\ll 1+\log_{10}(DU)`$ at every depth. With $D,U$ bounded,
  the set of length pairs $(t+1,k)$ is a
  [finite union of arithmetic progressions up to a finite set](#progressions).

A further [descent by reflection](dd-odd-descent.md#result)
extends the high-depth strip theorem to arbitrary bounded $D$
and gives $t\ll\log(2D)$ there under (V) when $b_1\ge b_2$.
The finiteness statements have no explicit cutoff. In particular
they do not prove emptiness. The two arithmetic tests below are
independent of (V) once a polynomial identity is given.

<a id="test"></a>

## 2. The two binomials

We need the following necessary condition on a positive odd
rational $C$, meaning $v_2(C)=0$. If
$$
 10^a s^d+C,\qquad d>0,\quad a\in\mathbb Z
$$
is reducible over $\mathbb Q$, then
$$
 \begin{aligned}
 &C=b^p\quad\text{for an odd prime }p\mid\gcd(a,d),
       \quad\text{or}\\
 &C=25 b^4,\quad 4\mid d,\quad a\equiv2\bmod4 ,
 \end{aligned} \tag{3}
$$
where $b$ is a positive rational, an integer if $C$ is an
integer. Indeed apply the [Vahlen–Capelli binomial criterion,
Theorem 1](https://arxiv.org/pdf/2006.03787) to
$-C/10^a$. In the odd-power case use the valuation at 2
to get $p\mid a$. In the exceptional case $C/10^a=4u^4$,
the same valuation gives $a=4j+2$, so
$C=25(2\cdot10^j u)^4$. For integral $C$ integrality of the
fourth root follows prime by prime, also at 5.

Consider now a sequence on which (1) and the sphere have become
polynomial identities with $T=10^a s^d$, $L=l s^m$, $d,m>0$,
and $D,U,R,Z$ constant as functions of $s$. We use either
of two settings.

1. In a fixed strip with bounded $D,U,n$ these are the
   [unconditional polynomial identities](dd-slope-directions.md#rays)
   on a hypothetical infinite subsequence.
2. If $\log(DU)=o(t)$ under (V), use the
   [one-variable reduction](dd-odd-torus.md#algebraic).
   Here $n=o(t)$ as well. The coefficients are in the
   field $F$ of small rational sequences. The primitive
   character $s$ is evaluated at decimal powers, so the
   coefficient $10^a$ of $T$ is a decimal power of small
   height. A factorization over $F$ specializes to rational
   factorizations of the same degrees on a set in the
   ultrafilter. We apply (3) at these indices.

In both cases $X,Y$ must **both** be reducible by
[the two signs of the sphere](dd-odd-torus.md#five).
By (1),
$$
 RY/D=T+U/D,\qquad
 RU X/D^2=10T+(10DU+cR)/D^2 .
$$
Thus (3) applies simultaneously to
$$
 C_Y=U/D,\qquad C_X=(10DU+cR)/D^2 \tag{4}
$$
with respective exponents $a$ and $a+1$. In particular the
two odd primes in (3), when both used, must be different.
The exceptional fourth powers cannot occur on both sides.

There is a preliminary version for varying $U$. Under (V)
with $\log D=o(t)$, the reduction gives $U,V$ as polynomials
of product $10D^2 T+cR$. Since $X=(V+10D)/R$ has positive
degree by [the short-denominator exclusion](dd-odd-torus.md#short-first),
a nonconstant $U$ requires (3) for
$$
 C_0=cR/D^2 \tag{5}
$$
with exponent $a+1$. Otherwise $\log U=o(t)$ and (4) applies.

<a id="ordered"></a>

## 3. Coprime prefixes with $b_1\ge b_2$

In this case $U$ is odd and $U\le9$ for large $t$ by
$U=(10b_2+c)/b_1$. The first test in (4) now forces $U=1$.
Consequently $R=(T+1)/b_2$ is prime to 10,
$10<R<101$ for large $t$, and $3\nmid R$ since
$T+1\equiv2\bmod3$. Also $3\nmid c$. In fact if $3\mid c$,
then $X=10Y+c$ and $\gcd(X,Y)=1$ give $3\nmid XY$, while
[C08](common.md#c08) gives $3\mid RXY$.

Thus $c\in\lbrace1,5,7\rbrace$. The second number in (4)
satisfies $20<10+cR\le703$. The fourth-power option
would give $10+cR=25$, impossible since $R>10$ is prime to 5.
The odd prime powers with odd base in that interval are
$$
 27,\quad125,\quad243,\quad343 .
$$
None is $3\bmod7$, ruling out $c=7$. For $c=1$ only 27 is
in range, and for $c=5$ only 125 is divisible by 5. These
are exactly (2).

For large $t$ the respective depths are $1$ and $3$, since
$R(5(10^t b_1+b_2)+c)\equiv5+cR\bmod 2^t$.
Neither belongs to the high ranges for $n\ge2$.
This proves the first two assertions of Section 1. In the
unconditional strip argument $n$ is bounded at high depth
by [the simultaneous test](dd-odd-depth.md#two).
Bounded $t$ gives bounded denominators by (1) and a finite
numerator box by [C11](common.md#c11) and the positive gap
$D\alpha-RX a_2$ as in [the length estimates](dd-odd-torus.md#results).

<a id="radical"></a>

## 4. A height bound for the two simultaneous powers

Assume (V). There are absolute constants $C_1,C_2>0$ for
which every lift satisfies
$$
 \boxed{ U\le (2D)^{C_1}\quad\text{or}\quad
            10^t\le(2DU)^{C_2}.} \tag{6}
$$
Otherwise taking $C_1=C_2$ tending to infinity produces
a sequence with $\log D=o(\log U)$, $U\to\infty$ and
$\log(DU)=o(t)$. Take the polynomial reduction of Section 2.
By (3) and (4), outside the primes dividing $10D$, every
positive prime valuation of $U$ or $N=10DU+cR$ is at least
three. Thus
$$
 \operatorname{rad}(10DU\cdot cR\cdot N)
 \le 10D\cdot cR\cdot(UN)^{1/3}
 =U^{2/3+o(1)} .
$$
On the other hand the height of $10DU/N$ is
$(1+o(1))\log U$, because the common divisor divides
$cR=U^{o(1)}$. Applying (V) on the projective line with
$0,1,\infty$ removed gives the rational $abc$ inequality
here. Explicitly the log canonical degree is one and the
truncated primes outside $S$ divide the displayed product,
so the logarithm of its radical is at least
$(1-o(1))\log U$. This is a contradiction.

### The two patterns at $c=5$

If $5\nmid D$ and $5\mid b_1 b_2$, then
[the tail-5 alternatives](dd-odd-windows.md#five) give
$5\nmid b_2$ and $v_5(\beta)=v_5(b_1)$, so $5\nmid R$.
Thus $v_5(C_0)=1$ in (5). Along any sequence with
$\log D=o(t)$ this forces $\log U=o(t)$. If $\log U$ were
unbounded compared with $\log(2D)$, we could choose a sequence
with $\log D=o(\log U)$. Since $U\le10b_2+c$, this would
give $\log D=o(t)$ and hence $\log U=o(t)$, contradicting
(6). This proves the stated bound.

If $D=1$ and $5\nmid b_1 b_2$, then $R=5r$ with $5\nmid r$
by [the first pattern](dd-odd-depth.md#five). Moreover
$10<R<111$ by (1). Now $C_0=25r$ has valuation two at 5,
and $2<r<23$ is not a fourth power of an odd integer.
Hence (5) fails the test. But the resulting constant $U$
has valuation one at 5 by $U X=10Y+5$, $5\nmid XY$ and
$Y\equiv-1\bmod25$ for $t\ge2$. This contradicts (4) and
proves the claimed finiteness in the unique-five case.

<a id="shift"></a>

## 5. How far can the powers move off their limiting ray?

The following result concerns the polynomial identities of
Section 2 and uses no height conjecture in its proof. Write
$$
 T=10^a s^d,\qquad L=10^b s^m,\qquad
 \kappa=m/d,\qquad u=b-\kappa a=k-\kappa(t+1).
$$
Here the letter $b$ is an exponent and $u$ is a displacement.
We can take the coefficients to be decimal powers by the choice
of the parameter in both constructions. In the sequence field
specialize first to rational coefficient identities. We claim
$$
 \boxed{\log_{10}(4/5)-\kappa\log_{10}\!\big(ZU/(5D)\big)
             < u\le-\kappa.} \tag{7}
$$
In particular for fixed $D,U,n$, the displacement in a
one-variable identity is bounded, even if sublinear movement
was allowed in constructing the identity.

### A norm over a rational function field

Set $r=DT/U$, $Q=cR/(DU)$, $A=10(1+r)+Q$. Then the
determinant expression of
[the DD conic](dd-slope-directions.md#conic) satisfies
$$
 \Phi=\frac{\Delta}{(DU/R)^2}
   = A^2\big(r^2 L^2-(1+r)^2\big)+Z^2(1+r)^2+Q^2 .
 \tag{8}
$$
This is a sum of two squares in $\mathbb Q(s)$.
Indeed the vector of the three ratios divided by their norm
$\mathcal R$ is a rational unit vector by the sphere.
A rational orthogonal reflection carries it to $(1,0,0)$.
Use the identity if already there, and otherwise reflect in
the hyperplane perpendicular to the difference of the two
unit vectors. The scalar product with $(b_1TL,b_2 Z,c)$
is $\beta$ by the word. Thus after the same reflection the
other two entries of this last vector give the squares
summing to $\Delta$.

On the positive real axis $\Phi\ge0$. At $r=Z/5$ we have
$A>2Z$, $A>Q$ and $r\ge20$, so
$$
 \frac{Z^2}{A^2}+\frac{Q^2}{A^2(1+r)^2}
    <\frac14+\frac1{441}<\frac13 .
$$
Hence $L>4/5$ there, proving the first inequality of (7).

### A dyadic obstruction

At an irrational weight on $s$ the unique term of least weight
of a sum of two rational squares has even exponent. Its exact
coefficient need not be a Gaussian norm, since products of
higher weight can still contribute to the same exponent.
The [two-sided gap lemma](window-dyadic-norm.md#gap) gives the
precise extra hypothesis used here.

We use the [two-weight calculation](dd-dyadic-gap.md#weights)
and its [first coefficient count](dd-dyadic-gap.md#gap) for
the polynomial identities of Section 2. These calculations use
only the sphere, the word, polynomial coprimality and the
two-sided gap lemma. In that notation $E=1$, $H=1+10r/Q$,
$A=10(1+r)+Q$, $B=1+r$. The quantities $f,g$ are constant
multiples of $x,y$, respectively. In particular
$\deg g=d+m$ and $(g,B)=1$ by the [polynomial reduction](#test).
The calculation first obtains $u\le0$, then
$u+v_2(f(0))=-1$ with $v_2(f(0))\ge1$, and finally
$\kappa=1/(2^j-1)$ for an integer $j\ge1$.
Thus $u\le-2\le-\kappa$, completing (7).

There is a stronger version. Put
$$
 \lambda=v_2(Z^2-100-20Q).
$$
If $d$ is odd, then
$$
 u\le 1-\lambda/2-\kappa(\lambda-1), \tag{9}
$$
with no identity possible if the argument of the valuation
vanishes. Indeed $\lambda\ge3$. Take the weight of $r$ to be
irrational $q$ with $1<q<\lambda-1$. In (8) omit $A^2 r^2 L^2$
for the moment. The constant term has valuation $\lambda$
and the linear coefficient $2(Z^2-(10+Q)(20+Q))$ has
valuation one. Higher coefficients are integral at 2.
The linear term leads among the retained terms and has odd
exponent $d$ in $s$. The even-exponent condition gives
$2q+2(u+\kappa q)\le1+q$. Taking the upper endpoint proves
(9), or gives a contradiction as $q\to\infty$.

For completeness $U/D\equiv3\bmod4$ is excluded independently
by the [first inert-prime test](dd-odd-descent.md#inert).
The removal of $H=\gcd(D,c)$ in that proof uses the prefix
divisibilities and C08. The high-depth assumption enters its
congruence (4), which is unnecessary for the inert-prime test.
In detail, $D'=D/H$ is coprime to $U'=U/H$ and $R'=R/H$.
Every prime of $D'$ is $1\bmod4$ by the sphere. At a prime
$p\equiv3\bmod4$ of $U'$ we have $p\nmid(c/H)R'$ and
$v_p(Q)=-v_p(U')$. The constant term of (8) has that same
valuation and it must be even by inertness. Thus
$U'/D'\equiv1\bmod4$.

For example at high depth with bounded $D,U,n$ one has
$\lambda\ge2n$ for large $t$ by
[the congruence for $5DU+cR$](dd-odd-depth.md#two).
If also $U\le10D$, (9) is incompatible with (7), since
$n\ge2$ and $`\log_{10}(ZU/(5D))\le n+\log_{10}2`$.
Thus one would need both $d$ even and $U/D\equiv1\bmod4$.

<a id="second-scale"></a>

## 6. A second scale for the last length

Under (V) at **arbitrary dyadic depth** we have
$$
 \boxed{n\ll 1+\log_{10}(DU).} \tag{10}
$$
In particular no large complementary modulo 4 class at fixed
$D,U$ can have $n$ unbounded. The argument is to use the norm
polynomial a second time, at a smaller height scale.

Suppose $\log(DU)=o(n)$ with $n\to\infty$. By $UX=10b_2+c$
we have $`m_1\le t+\log_{10}D+O(1)`$, so
[DD-01](dd.md) gives $n=O(t)$ and $\log(DU)=o(t)$.
Use (V) first at scale $t$. Section 2 gives a polynomial
identity for fixed $d,m>0$ over the field of coefficients of
small height at that scale. In particular $n=o(t)$.
Apply Section 5 at the individual rational specializations.
By scaling $s$ by a power of 10 we can assume $0\le a<d$.
By (7) we then have $|b|=O(n)$.

We have therefore obtained a sequence of norm polynomials (8)
of fixed degree over $\mathbb Q$. All the coefficients have
logarithmic height $O(n)$. The parameters $D,U,R,Q$ now
have logarithmic height **$o(n)$**. Write $A_*$ for the
positive rational square root of the leading coefficient
of $\Phi$. This is just the leading coefficient of $ArL$
by $m>0$. There are monic polynomials $f$ over
$\mathbb Q(i)$ such that
$$
 \Phi/A_*^2=f\bar f .
$$
Indeed $\Phi$ is a rational function norm as proved above.
In $\mathbb Q(i)[s]$ all conjugation-invariant monic irreducible
factors have even multiplicity. Take half of each such factor
and one side of each conjugate pair with its full multiplicity.
The leading coefficient condition gives the displayed equality.

Put $A_* f(0)=u_0+i v_0$. The rational numbers $u_0,v_0$
are algebraic over the parameters in the sequence sense,
of logarithmic height $O(n)$, with small denominators outside
$2,5$ at scale $n$. To check these facts, the constant term
of $f$ is a signed product of a fixed number of roots of the
given monic polynomial. It satisfies the monic equation
formed from all such products, whose coefficients are integral
polynomials in the monic coefficients by symmetry. This
also holds for its conjugate. The monic coefficients have
height $O(n)$ and total logarithmic denominator outside
$2,5$ of size $o(n)$ by (8), since the leading coefficient
is a decimal power times a small rational. The same bounds
hold on roots by the local root bounds, and taking the sum
and the difference gives the assertions for $u_0,v_0$.

Now use (V) at scale $n$ and form the decimal torus from
$10^b,Z$. Take the affine locus of the torus and $u_0,v_0$.
This is generically finite over the torus by the preceding
monic equations. The [finite-cover argument](window-torus.md#covers)
makes $u_0,v_0$ rational functions of divided torus coordinates
over the new small field. But at $s=0$ we have
$$
 u_0^2+v_0^2=Z^2-100-20Q .
$$
Here $Q$ is a positive constant in that field and $Z$ is
a nonconstant character times a positive constant. This
identity fails on a nonempty open box with $Z$ small and
positive, avoiding the poles, over a real closure.
This contradiction proves (10).

<a id="progressions"></a>

## 7. A finite union of progressions, up to a finite set

For fixed upper bounds on $D,U$, **under (V)** the set
of pairs $(t+1,k)$ from actual odd one-digit lifts is a
finite union of arithmetic progressions of pairs, up to
finitely many pairs. In each progression both components
of the step are positive. The same holds, without a bound
on $U$ or $n$, with $D$ bounded and
$5\mid b_1 b_2$, $5\nmid D$, $c=5$ by Section 4.
It also holds whenever $D$ is bounded and (5) fails
the test (3) for every exponent. Indeed along any sequence
with unbounded $U$ we could take $t\to\infty$, obtaining
$\log U=o(t)$ by Section 2, contrary to (6).
In all cases Section 6 gives a bound on $n$.

Here is the argument. The [torus reduction](dd-odd-torus.md#results)
rules out limiting slope zero. The
[unconditional direction theorem](dd-slope-directions.md#statement)
therefore gives a finite set of positive rational limiting slopes.
For each such $\kappa$, (7) allows only finitely many rational
displacements $k-\kappa(t+1)$, since the denominator divides
the denominator of $\kappa$. All but finitely many pairs are
on these lines. Otherwise take a sequence outside them and
apply the torus reduction and (7) to it. On a set in the
ultrafilter the resulting rational coefficient identities
satisfy (7), a contradiction.

The remaining argument on each line is unconditional. Fix
also $D,U,n,R,c,z=a_3$, a finite choice. Take a positive
integral direction vector of the line and parametrize as in
[the one-variable argument](dd-slope-directions.md#rays).
The monomial bases and the expansions there give **finitely
many** polynomial pairs for $x,y$ after passing to finitely
many residue classes of the parameter exponent. Indeed the
first Subspace Theorem application gives a finite list of
algebraic equations. Their one-variable expansions to the
fixed precision in [formula (8)](a1-slope-directions.md#expansion)
give finitely many lists of monomials. For each list the
second Subspace Theorem application gives finitely many
linear relations. Relations among distinct powers alone
hold only finitely often. Thus outside a finite set one of
the resulting polynomial pairs applies.

In a fixed family the denominators and numerators are rational
polynomials evaluated at $10^l$ for an integral parameter $l$.
Clear a fixed common denominator. Integrality becomes ultimately
periodic in $l$, since powers of 10 modulo a fixed integer
are ultimately periodic. For each fraction a nonconstant
polynomial gcd rules out large $l$ as in
[the factor argument](dd-slope-directions.md#rays). Otherwise
a polynomial Bézout identity bounds the numerical gcd by a
fixed integer, and reducedness is ultimately periodic as well.
All digit comparisons stabilize by comparison of leading
terms, using the next nonzero term in case of ties. In
particular any positive nonconstant polynomial evaluated
at $10^l$ has decimal length equal to its degree times $l$
plus a fixed integer eventually. The required length relations
and the DD inequalities are then comparisons of affine functions
of $l$, and the word and sphere hold identically or at most
finitely often. The parity and fixed depth tests are also
ultimately periodic. Consequently the members giving actual
lifts form a finite union of arithmetic progressions up to
finitely many exceptions. This does not decide whether any of
the progressions are present.
