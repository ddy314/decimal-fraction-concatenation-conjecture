# Two split fibres and the decimal parameter

This argument uses integer polynomials and the different sizes of
$2^E$ and $5^E$. It applies to a **single** candidate. It gives explicit
power bounds when a fibre splits, and a second test on the normalization
which can detect splitting hidden by a plane model. No spectral height
estimate is used.

## A uniform estimate on a plane curve

Let $H(K,Z)\in\mathbb Z[K,Z]$ be irreducible over $\mathbb Q$ with
total degree and $K$-degree both $d$. Put $B\ge\max(256,2^d\|H\|_1)$,
where the norm is the sum of absolute coefficients. Suppose
$$
 H(k,z)=0,\qquad z=10^E,\qquad k\in\mathbb Z,\qquad |k|\le 6z.
$$
Use either $H$ itself (the zero chart) or
$\widehat H(K,Z)=Z^d H(K/Z,1/Z)$ (the infinity chart).
Call the chosen polynomial $P$, with leading coefficient $a$ in $K$.
It is a nonzero integer, and $P$ is irreducible since the chart change
is invertible after localizing away from $Z$ and neither polynomial
has a factor $Z$.

Suppose $P(K,0)=fg$ for coprime, nonconstant integral polynomials.
Multiplicities stay in their respective groups. The method selects
one group, called $f$ after interchanging the two if necessary.
Put $i=\deg f$. On the zero chart we will obtain a number
$\alpha\in\{\log_{10}2,\log_{10}5,1\}$ with $\alpha>i/d$.
On the infinity chart use $\alpha=1$.

For integers $N\ge d-1$ and $r\ge1$ set
$$
 M=d(N+1)-d(d-1)/2,\qquad M>ir,\qquad \alpha r>N.
$$
Such choices exist since $\alpha>i/d$. Define
$$
 b=\log_B(2M+1),\qquad
 q=b+(b+r(d-i+1))\frac{ir}{M-ir}.
$$
The resulting bound is $\log_B z\le\max(C_1,C_2)$ with
$$
 \begin{aligned}
 C_1&=\log_B((2d)!)+d-1+dq,\\
 C_2&=
 \begin{cases}
 (N+q+r(2d-i))/(\alpha r-N) &\text{at zero},\\
 (N+q+r(d+5+2(d-i)))/(r-N)&\text{at infinity}.
 \end{cases}
 \end{aligned}                                                     \tag{1}
$$
Take the worst bound over the possible selected groups. This is
uniform in the coefficients once $d,B$ are given.

### Selecting a group

The factor bound $\|f\|_1,\|g\|_1\le 2^d\|P(K,0)\|_1\le B$
follows by multiplying the bounds $1+|\rho|\le2\max(1,|\rho|)$
over roots and using the multiplicativity of Mahler measure.
Let $R=\operatorname{Res}(f,g)$. Then $0<|R|\le B^d$ by the
Sylvester determinant and the row norm bound.

At zero, $z\mid f(k)g(k)$. At $p=2,5$ the smaller valuation is
at most $v_p(R)$ by the integral resultant identity. Assign $p$
to a group with the larger valuation, breaking ties arbitrarily.
The two shares of $\log z$ are sums of $\log_{10}p$ for their
assigned primes. They cannot both be the degree shares. Indeed
$\log_{10}2$ is irrational by unique factorization. Select a group
whose share $\alpha$ exceeds its degree share. Then
$v_p(g(k))\le v_p(R)$ for every prime assigned to $f$.

At infinity put $u=k/z$. The integral Bézout identity
$A f+D g=R$ has coefficients of $A,D$ bounded by $B^{d-1}$
by cofactors and degrees less than $d$. Hence
$$
 \max(|f(u)|,|g(u)|)\ge (2d\,6^d B^{d-1})^{-1}\ge B^{-d-4}.
$$
Indeed $B\ge 2^d$ and $B\ge256$ imply $2d\,6^d\le B^5$.
Choose this larger group as $g$. Only this lower bound is needed.

### Constructing the auxiliary polynomial

Use the $M$ monomials of total degree at most $N$ and $K$-degree
less than $d$ for a polynomial $Q$. Impose the linear condition
$$
             g^r Q=0\quad\text{in }\mathbb Q[K,Z]/(P,Z^r).       \tag{2}
$$
Its rank is at most $ir$, even with multiple roots. In the indicated
algebra $f^rg^r=0$ since $fg$ is a multiple of $Z$. The Chinese
remainder decomposition with $f^r,g^r$ has one summand killed by
$g^r$. The other, reduced modulo $Z$, is $\mathbb Q[K]/(f)$.
Successive quotients by powers of $Z$ are images of this space,
so its total dimension is at most $ir$.

Use $j=r(d-i)$ steps of integral division in $K$, multiplying
by $a$ at every step, including zero leading terms. For each column
the remainder of $a^j g^r$ times the monomial has coefficient sum
at most $B^{r+j}$. Each step costs at most $2\|P\|_1\le B$ and does
not increase total degree. Retain only powers of $Z$ below $r$.
This gives an integral matrix for (2).

Choose at most $ir$ independent rows. On the integer box $[0,L]^M$
each such row has at most $(2M+1) B^{r+j} L$ possible outputs.
Take $L$ the least integer strictly above
$((2M+1) B^{r+j})^{ir/(M-ir)}$. Two inputs have identical outputs.
Their difference gives $Q\ne0$ with $\|Q\|_1\le B^q$, and
$$
 a^j g^r Q=P D_1+Z^r D_2,\qquad
 \|D_2\|_1\le B^{r+j+q},\qquad \deg D_2\le N+j                 \tag{3}
$$
for integral polynomials $D_1,D_2$.

### Evaluation

If $Q$ vanishes at the point in the chosen chart, the nonzero
integer polynomial $\operatorname{Res}_K(P,Q)$ vanishes at $z$
or $1/z$. It is nonzero by irreducibility and $\deg_K Q<d$.
Its coefficient sum is at most $(2d)!\|P\|_1^{d-1}\|Q\|_1^d$.
After removing any power of $Z$, the rational root test gives $C_1$.

Otherwise at zero, (3) gives $z^r\mid a^j g(k)^r Q(k,z)$.
Using only the assigned primes,
$$
 z^{\alpha r}\le |a|^j |R|^r |Q(k,z)|
       \le B^{j+dr+q+N}z^N .
$$
At infinity $z^N Q(u,1/z)$ is a nonzero integer. Use (3) and
the lower bound on $|g(u)|$ to obtain
$$
 z^{r-N}\le B^{(d+4)r}\,6^{N+j} B^{r+j+q}.
$$
These are the two estimates $C_2$ in (1).

## Consequences for the quartic relation

For the [eleven coefficients](a2-ray24.md#quartic-sieve) put
$A=C_4+C_2+C_0$, $L=C_1$, $C=\|c\|_\infty$. Eliminate $X$ to get
$$
 H_* = 100 A^2 -
 \big((816Z^2-31)100 K^2-(1488Z^2-125ZK)^2\big)L^2.             \tag{4}
$$
Choose **any irreducible factor through the point** as $H$. Every
factor has equal total and $K$-degree because $H_*$ has both degrees
eight. The following are necessary for any solution, including when
$H_*$ is reducible.

| Fibre of $H$ with at least two distinct rational irreducible factors | Bound on $\log_B z$ | Required $C$ | Required $C$ if $H_*$ irreducible |
|---|---:|---:|---:|
| $H(K,0)$ | $78266$ | $>10^7$ | $>10^{15}$ |
| $\widehat H(K,0)$ | $4157$ | $>10^{283}$ | $>10^{285}$ |

For the last column the zero bound is $58471$. These numerical
thresholds use the [finite certificate](a2-ray24-gap.md#window-certificate).
The power estimates (1) apply independently of that certificate.

Here are details justifying the degree choices. For small real
$0<|Z|<\sqrt{31/816}$ the expression in parentheses in (4) is
strictly negative for every real $K$. Also $A,L$ have no common
zero on these fibres for sufficiently small $|Z|$, since $L$ is
linear homogeneous nonzero and $C_0\ne0$. Thus every factor $H$
has even degree. Any real root of $H(K,0)$ has even multiplicity,
by persistence of a sign change. Every rational irreducible of
odd degree has a real root. Hence any coprime grouping at zero
has even degrees. At infinity the full leading polynomial is
$100 C_4(K,1)^2$. Thus a degree-eight component has even group
degrees at infinity as well. A proper component can have odd
groups there.

The following choices in (1) suffice. Use $b\le2$,
$\log_B((2d)!)\le6$ and the least applicable lower share
among $.30102,.69896,1$ strictly greater than $i/d$ at zero.

| $(d,i)$ | $(N,r)$ at zero | $(N,r)$ at infinity |
|---|---|---|
| $(4,2)$ | $(8,12)$ | $(5,6)$ |
| $(6,2)$ | $(8,12)$ | $(7,8)$ |
| $(6,4)$ | $(76,109)$ | $(14,15)$ |
| $(8,2)$ | $(32,107)$ | $(8,9)$ |
| $(8,4)$ | $(20,29)$ | $(13,14)$ |
| $(8,6)$ | $(27,28)$ | $(27,28)$ |

At infinity for $(2,1),(4,1),(4,3),(6,1),(6,3),(6,5)$ use
$N=1,3,11,5,9,29$ respectively and $r=N+1$.

Take $B=256\|H\|_1$ with $H$ primitive integral.
The direct coefficient estimate in (4) gives
$\|H_*\|_1\le(100\cdot9^2+4\cdot2655219)C^2$.
A factor has norm at most $2^{16}\|H_*\|_1$. Indeed for each
variable the coefficients are bounded by the corresponding
binomial coefficients times the univariate Mahler measure.
Apply this first in $K$, integrate logarithms on the $Z$ circle,
then apply it to each coefficient in $Z$. The two-variable
measure is multiplicative, at least one for nonzero integral
polynomials, and bounded by the coefficient sum. Thus one may
use $B=10^{15} C^2$ in general and $B=10^{10} C^2$ when (4)
is irreducible. The [integer checks](../checks/ray24/fibre_bounds.py)
verify the exponents, all rounding margins and examples of (2).

These tests do not require the two fibres to split simultaneously.
They do require splitting on the component under consideration.
In particular a single irreducible zero factor and a single
irreducible leading factor, both taken with any multiplicity,
give no exclusion by (1).

## A test on the normalization in every degree

Let $C$ be a smooth projective geometrically integral curve over
$\mathbb Q$ and $T$ a nonconstant rational function. If the zeros
of $T$ include at least two **closed** points, there is an effective
bound on rational points with $T=10^n$, $n\ge1$. This includes
ramified zeros. The constants in this version depend on the specified
curve and function.

Write $\operatorname{div}(T)=D_1+D_2-D_\infty$ with nonempty,
disjoint zero groups and all multiplicities retained. Set
$d=\deg D_\infty$, $d_i=\deg D_i$. For each $i$ let $\alpha_i$
be the least of $\log_{10}2,\log_{10}5,1$ strictly greater than
$d_i/d$. Choose positive integers $N_i,r_i$ with
$$
        dN_i-d_i r_i\ge g(C),\qquad N_i<\alpha_i r_i .
$$
Riemann–Roch gives a nonzero rational function $Q_i$ in
$L(N_iD_\infty-r_iD_i)$ over $\mathbb Q$.
The functions $Q_i$ are integral over $\mathbb Q[T]$ and
$Q_i/T^{N_i}$ are integral over $\mathbb Q[1/T]$. Thus at a
candidate, the denominators of $Q_i$ divide fixed integers and
$|Q_i|\ll T^{N_i}$. Monic equations give computable constants.

The two functions $Q_i/T^{r_i}$ have no common pole. Their image
in $\mathbb P^1\times\mathbb P^1$ misses $(\infty,\infty)$.
Hence at each $p=2,5$ the smaller of their two $p$-adic absolute
values is bounded effectively. Indeed a bihomogeneous equation of
the image has nonzero coefficient at simultaneous top degrees.
That term cannot strictly dominate all the others. Assign $p$ to
an index attaining the smaller absolute value. As before one index
receives at least the share $\alpha_i$ of $\log T$. For this index,
if $Q_i$ is nonzero at the point, clearing the fixed denominator gives
$$
             T^{\alpha_i r_i}\ll |Q_i|\ll T^{N_i}.
$$
This bounds $T$. The zero sets of the two functions $Q_i$ are
finite and computable too.

### A second polynomial over the imaginary quadratic field

Apply this to the [remaining bidegrees](a2-ray24.md#joint-count),
after the earlier tests on the normalization. Write
$s^2=-31$, $K=\mathbb Q(s)$, $j=y^2p(y)$, $W_0=T/y^2$. In the
notation of (6) there, form
$$
       D_s(U)=\sum_{i=0}^m U^i(A_i(0)+s B_i(0))\in K[U].
$$
The leading coefficient is nonzero and so is the constant term.
A necessary condition to escape the effective test is
$$
         D_s\text{ is a scalar times a power of one irreducible
         polynomial over }K.                                    \tag{5}
$$
Indeed put $U=W_0/100$. The graph near $y=0$ satisfies
$$
 x^2+31=U j(y),\qquad \sum_{i=0}^m U^i(A_i(y)+x B_i(y))=0.
$$
Above $y=0$ its points with $x=s$ give exactly the roots of $D_s$.
Every such point lies on the closure of the graph away from $j=0$.
Two equations in three variables have no isolated component and
the fibre over zero is finite. Away from $j=0$ this is just the
given curve. Normalization is surjective onto the closure. A single
closed zero of $T$ would give only one orbit of roots over $K$,
because fixing $x=s$ restricts the Galois group to that of $K$.

There is a further test if $T$ is not a square in $\mathbb Q(C)$.
For a root $\omega$ of $D_s$, if $\omega$ is a square in
$K(\omega)$, the normalization in $\mathbb Q(C)(\sqrt T)$ has
two distinct closed zeros above a zero giving $\omega$. Locally
one adjoins $\sqrt T/(10y)$ with square $U$, a unit with two
distinct residue roots. Every candidate lifts rationally since
$T=z^2$ and $y\ne0$. The preceding argument now applies to the
cover, or there are no rational lifts if the constant field grows.
When $D_s$ is irreducible of degree $m$, the residue field is
exactly $K(\omega)$ since the $2m$ geometric values from the two
signs already use the whole degree of $y$.

For (7) in the main proof, write the coefficients of $k^4,k^2,Xk,1$
as $a,b,c,d$. The polynomial for $W_0$ is simply
$$
                 a W_0^2+(b+sc)W_0+d.
$$
In particular a nonzero square discriminant in $K$ suffices on
a specified curve, regardless of the leading quartic at infinity.
The cover test can still apply for nonsquare discriminant.
Neither test asserts a uniform height bound on all nonsplit curves.
