# A limit for all fixed cyclotomic degrees

Consider the [quadratic-factor comparison](a2-ray24-spectra-mixed.md)
for $J_0$. Can a different covering degree, a different rational
function on the cover, or a different metric eliminate the remaining
case of many simple prime divisors? There is a uniform obstruction in
the leading term. It uses the local definitions of the spectral
comparison, with no conjectural global inequality.

Use $L=\log z$ and $D_1$ of that comparison. Fix $n\ge3$, and put
$$
 U=2\cdot65975k+372000z,\quad V=119040\sqrt{51}\,z,\qquad
 x^n=t=(U+V)/(U-V).
$$
Fix a Galois field $K$ containing $\sqrt{51}$ and $\mu_n$,
and work over $E=K(x)$. Write $G=\operatorname{Gal}(E/\mathbb Q)$.
For $v\mid10$ take the nearest $\zeta_v\in\mu_n$ to $x$ and give
the flag $T[\zeta_v:1]$ weight $w_v=\nu_v(x-\zeta_v)+O(1)$.
All other weights vanish. The single matrix $T\in\mathrm{GL}_2(K)$
may vary without a height bound. Allow arbitrary compatible
determinant-one metrics at infinity.

Use the deficit of (10.5) of
[*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
in the convention
$$
 \mathcal D=\sum_v n_v w_v h_{\rm met}(\alpha_v)
    +\frac1{|G|}\sum_g\int q_g h_{\rm met}(\Lambda_g)\,dR
    +\frac{A^{*,b}}{2|G|}-\sum_v n_v G_v^E .
$$
Here $dR=du/u^2$. In the first two assertions the orders $q_g$
and evaluated marks $g\Lambda_g$
depend only on $\sigma=g|_K$ and frequency $u$. Their step partitions
may vary arbitrarily inside a fixed compact subinterval of
$(0,\infty)$. Allow all admissible envelopes and classes.

**Theorem.** For profiles supported in $(0,2]$, if $D_1\ge .29L$,
then
$$
                     \mathcal D\ge L/1500-o(L) .              \tag{1}
$$
Here the evaluated marks are $\sigma(T)R_{\sigma,u}(x)$, with
rational functions to the projective line over $K$ of bounded degree.
Constants are allowed. For maximum order $N\ge1$ and maximum
projective coefficient height $H$ of reduced maps, assume
$N^2+NH=o(L)$. In particular all fixed rational maps and bounded
orders are covered. The estimate is asymptotic for each fixed $n,K$.

On an arbitrary fixed compact frequency interval $I$, if
$D_1\ge (n-2)L/(2n-2)$, then
$\mathcal D\ge c(n,I)L-o(L)$ with $c(n,I)>0$ given below.
In this version the margin tends to zero as the available frequencies
exhaust the positive axis. The reason is an exact product formula
for the contributions from all odd orders of contact.

**Independent labels and arbitrary marks.** Put
$$
  r_*=\max_{1\le j<n/2,\ (j,n)=1}j/n,\qquad
  d_n=\max(1,2r_* /(1-r_*))<2.
$$
If $D_1\ge d_nL$, the bound $c(n,I)L-o(L)$ still holds on each
fixed compact interval when **every label chooses its orders and
evaluated marks independently**, with $N^2=o(L)$. The marks
$g(T)y_{g,u}$ can use arbitrary $y_{g,u}\in\mathbb P^1(E)$ without
a degree or height condition. This includes squarefree $J_0$ for
large $L$. Here $d_n=1$ for $n=3,4,6$ and $d_{12}=10/7$.
The proof uses even contacts as comparison points and works over
the full local coefficient field at the simple primes.

These assertions concern the comparison itself. In particular (1)
cannot give a contradiction to the proposed inequality when $L$ is
large. It does not address additional positive weights at the
primes of $k$ or $J_0$.

## Uniform flags and the metric cost

Outside a fixed finite set of primes, $p\parallel J_0$ implies
$|\nu_v(t)|=\log p$. For large $L$ there is such a prime unramified
in $K$, so the local denominator of the order of $x$ gives
$[E:K]=n$. Write $\tau(x)=\omega x$ for a generator over $K$,
where $\omega$ is a primitive $n$-th root. The places over each
of 2 and 5 distribute the nearest roots uniformly by this action.
Indeed
$$
 \nu_v(x-\zeta_v)=E_{10}\log p+O(1),\quad
 z=10^{E_{10}},\qquad h(x)=L/n+O(1).
$$
The local assertion follows from $t-1=2V/(U-V)$ and the
differences of roots. The upper height bound uses $U\pm V$, and
the lower follows from the product formula for $t-1$. Thus each
of the $n$ flags has weight $L/n+O(1)$.

Let $P_n$ be $p$ if $n$ is a power of a prime $p$, and 1 otherwise.
Put $\phi=\varphi(n)$ and
$$
 f_n=\tfrac12\log2-\frac{\log P_n}{2\phi}.
$$
We first show that the mean metric height of the flags, with equal
masses, is at least $f_n$. Use the norm of $T$ at finite places and
the composite of $T$ with the metric at infinity. Call the resulting
maps $B_v$. Subtract $\tfrac12\log|\det B_v|_v$ from each local
log norm, a change summing to zero. At infinity the mean is at
least $\log\sqrt2$. Indeed the normalized squared lengths on unit
vectors have eigenvalues $a,a^{-1}$, and concavity of log bounds
each log squared length below by the weighted average of the two
log eigenvalues. The unit vectors $(\zeta,1)/\sqrt2$ have mean
orthogonal projection $I/2$.

At a finite place, pair each $\zeta$ with $\omega\zeta$ in the
determinant bound for the two sup norms. Averaging gives the lower
bound $\frac12\log|1-\omega|_v$. This sums over finite places to
$-\log P_n/(2\phi)$ by the cyclotomic polynomial at one.
The normalizing change in the [positive comparison](a2-ray24-spectra-mixed.md#field-and-heights)
attains this bound.

To control large coordinate changes put
$$
 b_v=\log\|B_v\|_{\rm op}-\tfrac12\log|\det B_v|_v\ge0,
 \qquad B=\sum_v n_v b_v .
$$
Use the sup operator norm at finite places. Each normalized log
length of $(\zeta,1)$ is at least $-b_v$, and all but at most one
are at least $b_v-c_v$, with $\sum n_v c_v=O_n(1)$. Indeed take a
row with an entry of maximal modulus. Its outputs on any two roots
recover the row by a determinant $\zeta-\zeta'$, so one output
has the asserted size. Only primes dividing $n$ need a finite
correction. The mean height is consequently also at least
$(1-2/n)B-O_n(1)$. Each individual height is bounded in absolute
value by $B+1$.

It follows that the flag cost is bounded below by
$$
       L\max(f_n,(1-2/n)B-O_n(1))-O(1+B).                    \tag{2}
$$
Mark heights can fall by at most $B$ each from their ordinary
pre-transformation heights, since in dimension two the least
normalized expansion is $\exp(-b_v)$. Here the stability mark
uses $T$ on $g^{-1}y_{\sigma,u}$, whose ordinary height equals that
of $y_{\sigma,u}$. All subsequent errors involving $B$ are
$O(N(1+B))$. By (2) they can be absorbed while retaining
$Lf_n-O(N+1)$, using the first bound at bounded $B$ and the second
above a sufficiently large fixed threshold.

## Local upper bounds

We give the estimates for any one slot before the order and label
averages. Write $y$ for its evaluated point before $\sigma(T)$.
Let $a$ be the representative of $\sigma$ on $\mu_n$ with
$j=|a|<n/2$, and put $r=j/n$. At $v\mid10$ use the projective
contact $c_v(y)$ of $y$ with $[\zeta_v^a:1]$, i.e. the valuation
of the determinant of primitive representatives. Coincidence has
infinite contact. Before charging the mark height the upper bound
per layer at 2 and 5 together is
$$
        S(y,u)-uL/2+O(1+B),\qquad
 S(y,u)=\sum_{v\mid10} n_v\min(c_v(y),u E_{10}\log p).         \tag{3}
$$
Indeed the two columns in the evaluated flag basis have isolated
minimum $\min(c,uw_v)-uw_v/2$, with $c$ the transformed contact.
For an upper bound at any later layer multiply a minimizing column
by the corresponding power of the slot parameter. Transforming
the primitive determinant changes its contact by at most twice
the local distortion of $\sigma(T)$, whose finite sum is bounded
by $2B$ after including the factor two.

For clarity about other slots, work over the full field at primes
up to a fixed cutoff containing 2 and 5, all primes ramified in
$K$, all primes dividing $2n$ and all primes up to the support
ratio. Process the slots one at a time, multiplying each test column
by the parameters of preceding slots to their requested orders.
This adds at most the unordered scalar contacts with order products.
The contact formula (6.3) bounds their total by $O(N^2)$ after
integration. There are boundedly many frequency ratios and labels,
and the local different is bounded since $[E:\mathbb Q]$ is bounded.
At zero weights the isolated test costs at most zero by the unit
entry. The subtractions in (10.2) can be dropped in this upper bound.

For the first two assertions, above the cutoff use Lemma 10.3 over $K$. The flag at weight zero
can be chosen rational. There is no overlap, no different and no
scalar subtraction. All isolated pivots are at most zero, again
by a primitive entry times a power of the parameter. For a given
slot we can ignore
primes where $T$ fails to be projectively unimodular somewhere
over $p$. They have total log radical $O_K(B)$ since at such a
place the difference of the two elementary-divisor valuations is
at least $(\log p)/e_v(K)$ and equals $2b_v$.

For $y=x^a$ and a remaining prime $p\parallel J_0$, interchange
coordinates to use a positive valuation $r\log p$. After removing
an unramified unit the lifted entry is
$$
        w=\rho^j(1-\xi/p)^{-r},\qquad \rho^n=p-\xi .
$$
This is the [tame lift](a2-ray24-layers.md#a-local-estimate).
Unramified column operations are invertible and $\sigma(T)$ may
be removed here. The row $(1,w)$ admits the following integral
input combinations, displayed by their outputs:
$$
 \begin{array}{c|l|l}
 \text{layer index}&\text{output}&
             \text{valuation after division, in units of }\log p\\ \hline
 1&w-\rho^j&r-1\\
 2&\rho^{n-j}w-p-(r-1)\xi&-1\\
 3&(p-(r+1)\xi/2)w-\rho^j(p+(r-1)\xi/2)&r-2 .
 \end{array}                                                   \tag{4}
$$
The leading coefficients are respectively $r\rho^j/p$,
$r(r-1)/(2p)$ and $r(r+1)(1-r)\rho^j/(12p^2)$.
Enlarge the fixed cutoff to remove all prime divisors of the
rational constants. Higher indices use the last row multiplied
by powers of $\xi$. Thus (4) gives upper bounds even if more than
four layers are taken.

The archimedean form has a lower bound $-O(N^2)$ independent of
subdivision. Use the negative kernel for every pair, which only
lowers the form by (10.4). Reflected pairs have bounded kernel on
the compact support. For same-label pairs the
[square-difference identity](a2-ray24-spectra-pivots.md#the-large-order-estimate)
on a fixed reciprocal interval $[b,c]\subset(0,\infty)$ has a
nonnegative difference term and diagonal potential
$(-\Gamma_0+\log(t/\sqrt{(t-b)(c-t)}))/2$, bounded below.
These estimates justify (3) and (4) with total errors
$O(N^2+N(1+B))$.

## Which maps can gain?

For $y=R(x)$ of degree $d$, the ordinary height is at least
$dL/n-O(1+H)$. This follows by the homogeneous resultant identities
for the two defining forms, whose minors have bounded degrees in
their coefficients. At each root $\zeta$ let $m_\zeta$ be the order
of contact of $R(Y)$ with the constant $\zeta^a$ at $Y=\zeta$.
For a nonconstant map the clipped contact in (3) is at most
$\min(m_\zeta,u)E_{10}\log p+O(1+H)$ there. Indeed expand the
cross difference at $\zeta$ using forms scaled to have one
coefficient one. Every nonzero Taylor coefficient has valuation
$O_K(1+H)$ in absolute value at 2 and 5. The leading term therefore
dominates, and primitive normalization costs at most $O_K(1+H)$
in the upper bound.

In fact for **every** $y\in E^*$, unless $\tau(y)=\omega^a y$,
$$
                          S(y,u)\le uL/2+h(y)+O(1).            \tag{5}
$$
Compare $\tau(y)$ with $\omega^a y$ at each place. The nearest
root at $\tau^{-1}v$ is $\omega\zeta_v$ since
$\nu_v(\tau x-\omega\zeta_v)=\nu_v(x-\zeta_v)$.
Their projective contact is at least the smaller of the clipped
contacts at $v,\tau^{-1}v$, hence at least their sum minus
$u E_{10}\log p$. Summing gives $2S-uL$. The product formula for
the nonzero determinant bounds the sum by $2h(y)+\log2$.
The points zero and infinity have zero contact with the unit flags.

For a rational function of degree $d$ the identity
$\tau(y)=\omega^a y$ at $x$ implies
$R(\omega Y)=\omega^a R(Y)$ identically for sufficiently large $L$.
Otherwise $x$ would be a root of a nonzero polynomial of bounded
degree and height $O(1+H)$, contradicting $h(x)=L/n+O(1)$.
Consequently $R(Y)=Y^a S_0(Y^n)$ with $S_0$ rational. All matching
roots then have the same order $m$ against their constant values.
If $m=0$ there is no gain. Otherwise, invert the function and
the target values simultaneously when $a<0$, so the exponent is
$j$. Write
$$
 R(Y)=Y^f P(Y^n)/Q(Y^n),\quad P(0)Q(0)\ne0,\quad
 f\equiv j\pmod n,\qquad g=f+n(p-q),
$$
where $P,Q$ are coprime of degrees $p,q$. The orders at zero and
infinity are $f,-g$. Counting zeros and poles gives
$$
                  2d=n(p+q)+|f|+|g|.                         \tag{6}
$$
The logarithmic derivative $Y R'/R$ has numerator
$fPQ+nY^n(P'Q-PQ')$ with polynomial arguments $Y^n$. At $Y=1$
it vanishes to order $m-1$, so $p+q\ge m-1$.

Positive gain per layer to leading order requires $2d<nm$ by
(3). This forces $p+q=m-1$ and $|f|+|g|<n$, hence $f=g=j$.
Consequently **only odd contacts** $m=2s+1$ can help, and then
$p=q=s$ and $d=ns+j$. The case $m=1$ forces $R(Y)=Y^j$.
For general $s$ the normalized gain per layer before the losses
at simple primes is at most
$$
        B_m(u,r)=\min(u,m)-u/2-s-r .
$$
Its positive part is supported on $(m-1+2r,m+1-2r)$, disjoint for
successive odd $m$.

At the useful maps (4) remains valid outside additional primes of
total log radical $O_K(1+H)$ at each slot. Indeed, after scaling
the coefficients to make one of them one, discard primes where
another nonzero coefficient fails to be a unit. At the remaining
simple primes both ends have local order $j$ up to sign, so the
positive-valuation entry is $\rho^j$ times an unramified unit
in the tame field, times a factor $P(t)/Q(t)$ or its inverse.
Here $t\in K$ is unramified locally, and the equal degrees make
the ratio a unit at the negative order as well. This proves the
claim by the same Witt expansion. The discarded cost after
integration is $O(N(1+H+B))$, already allowed in (2).

## Summing the odd contacts

If $D_1/L\ge(n-2)/(2n-2)$, then
$(1-r)D_1/L\ge1/2-r$ for every $r$. Thus (4) pays for all layers
after the first. For $m=2s+1$ direct integration gives
$$
 G_m(r)=\int_0^\infty B_m(u,r)_+\,dR
       =-\tfrac12\log\left(1-\frac{(1-2r)^2}{m^2}\right).
$$
Euler's product for the cosine gives
$$
 \sum_{m\ge1\text{ odd}} G_m(r)=-\tfrac12\log\sin(\pi r).
$$
Averaging over $j$ gives **exactly** $f_n$, since the product of
$|1-\omega^a|$ over all units $a$ modulo $n$ is $P_n$.
Consequently one can take
$$
       c(n,I)=\left\langle\sum_{m>1+\sup I,\ m\text{ odd}}
                               G_m(j/n)\right\rangle>0.       \tag{7}
$$
The brackets average over $1\le j<n/2$ coprime to $n$.
The extra contacts are attained by the rational maps in the next section.
The [Padé construction](a2-ray24-spectra-mixed-pade.md) uses them
in the other direction.

## Independent labels and arbitrary algebraic marks

Assume $D_1\ge d_nL$ and $N^2=o(L)$. We retain (2), (3) and
the archimedean bound, which were proved over the full field.
The descent in (4) will be replaced below. For the moment consider
one slot at a time. Invert both the target and $y$ if needed so
$a=j>0$.

We give the comparison points for all remaining frequencies.
For $m\ge1$ take
$$
 (p,q)=(s,s)\text{ if }m=2s+1,\qquad
 (p,q)=(s-1,s)\text{ if }m=2s .
$$
There are rational polynomials $P,Q$ of degrees at most $p,q$
with
$$
              Z^rP(Z)-Q(Z)=O((Z-1)^m)\quad(Z\to1).
$$
Indeed these are $m$ homogeneous conditions on $m+1$ coefficients,
and neither polynomial can vanish identically in a nonzero solution.
For completeness the degrees are exact, the polynomials are
coprime and both are nonzero at 0 and 1. To see this consider
$rPQ+Z(P'Q-PQ')$, which is nonzero by the nonintegral $r$,
has degree at most $m-1$, and vanishes at 1 to order at least
$m-1$ by differentiating the displayed identity. If $Q(1)=0$,
the order would be at least $m$, impossible. The polynomial is
therefore a nonzero multiple of $(Z-1)^{m-1}$, proving all these
assertions and exact order $m$.

Put $A_m(Y)=Y^j P(Y^n)/Q(Y^n)$. It has contact $m$ with each
constant $\zeta^j$ at $Y=\zeta$. Its degree divided by $n$ is
$s+r$ for odd $m$ and $s$ for even $m$. Thus $h(A_m(x))$
is this multiple of $L$ up to $O(1)$, and its contacts at
$v\mid10$ are $m E_{10}\log p+O(1)$. The same holds for
$A_m^*(Y)=1/A_m(1/Y)$. Only finitely many $m$ depending on $I$
are used.

Let $C$ be one of these comparison points at $x$, distinct
from $y$. Write $J(y,C)$ for the total projective contact at
the simple primes outside a fixed finite set. The product formula
for the determinant gives
$$
 S(y,u)-uL/2-h(y)
   \le h(C)+\big((u-m)_+-u/2\big)L-J(y,C)+O(1).               \tag{8}
$$
Indeed the contact with $C$ at $v\mid10$ is at least the clipped
contact of $y$ minus $(u-m)_+ E_{10}\log p+O(1)$.

### The gaps between odd contacts

On a positive interval $|u-m|<1-2r$ around an odd $m$, use
$C=A_m(x)$. For every other point the right side of (8) is at most
$-B_m(u,r)L+O(1)$. For $C$ itself the normalized gain before the
large primes is $B_m(u,r)$ up to $O(1/L)$.

In the gaps outside those intervals we can apply (5) first.
It suffices to consider $y=b x^j$ with $b\in K^*$. At each
simple prime unramified in $K$ the order of $b$ is integral.
Split the simple places by whether the order of $y$ has the same
sign as that of $x$ or the opposite sign. Denote their masses
in units of $n_v\log p$ by $D_+,D_-$, with
$D_++D_-=D_1-O(1)$ after excluding finitely many fixed primes.
The absolute order of $y$ is at least $r$ on the first set and
at least $1-r$ on the second.

Put $v_0=|u-2s|/2\le r$ for the even centre $2s$ of the gap,
allowing $s=0$. Compare first with the nearest odd centre
via (8). If $y$ equals this comparison point there is no positive
leading gain. Otherwise the right side is at most
$$
                (r-v_0)L-rD_++O(1),
$$
since the odd point has order $r$ in absolute value with the
same sign as $x$. Next use both even points $A_{2s}(x)$ and
$A_{2s}^*(x)$ when $s>0$. If $y$ equals one of them it again has
gain at most $O(1)$. Otherwise average (8) for them. At a simple
prime their respective orders are $r,-(1-r)$ when $x$ has positive
order, and $1-r,-r$ when $x$ has negative order. Thus the average
bound is at most
$$
                v_0 L-\tfrac12(rD_++(1-r)D_-)+O(1).
$$
For $s=0$ this follows from $S(y,u)\le uL$ and the lower bound
on $2h(y)$ from absolute log orders. The two bounds sum to
at most
$$
       rL-\min(3r/2,(1-r)/2)D_1+O(1)\le O(1)
$$
by the choice of $d_n$. Thus gaps give no positive leading gain
for any mark.

### A common input at all useful first layers

It remains to treat the repeated orders in a positive interval.
At every prime above the cutoff, even if ramified, use the full
field. At fixed frequency there is only one shift on each component.
Multiplication by earlier parameters gives volume at most the
scalar contact $C$ by the unit-entry argument. For unequal orders
the scalar and different subtractions together cost at least $C$:
apply $2q_iq_j\le q_i^2+q_j^2$ and the different formula for
the sum of contacts at a given label. Thus the local gains there
are nonpositive without any descent.

At a good simple prime of $J_0$ the ramification index is $n$.
Each component has $n$ labels, all with the same restriction to
$K$ because $K$ is unramified at the prime. The following
computations suppress the common frequency factor and use units
of $\log p$. At a fixed component, before averaging its labels,
the scalar contact is $C=\sum_{i<j}q_i q_j/n$. The different is
$(n-1)/n$. Consequently the upper bound from the scalar test
after the subtractions in (10.2) is
$$
           C/2-\frac{n-1}{4n}\sum_i q_i^2
                        =-\frac n4\operatorname{Var}(q).     \tag{9}
$$
Here the variance is for the uniform distribution on this component.
The [arithmetic checks](../checks/ray24/spectra_agent_mixed_limit.py)
also verify the scalar normalization and the two mean-order cases
of the estimate below.

Call an active label useful if its evaluated point before the common
transformation, after the sign adjustment, equals $A_m(x)$ for
the positive interval. Write $f$ for the fraction of useful labels
among the $n$ labels. Remove the common unramified transformation
at the primes where it is projectively unimodular, losing at most
$O_K(B)$ in the available log radical. Swap coordinates on the
whole component when needed to give the useful row positive
second-entry valuation $r$ relative to the first.

In the ring of §6.2 of the manuscript, write $\pi$ for the
uniformizer in the second factor, chosen as $x$ or its inverse
at the source place. Its $n$-th power is unramified. The $n$
images are $\omega_i\pi_0$ for a common uniformizer $\pi_0$
and distinct $n$-th roots $\omega_i$. Choose a common bracket
$\rho$ evaluating to $\pi_0$ at the given shift. Lift the
$\omega_i$ as unramified constants, so the parameters can be
taken as $\pi-\omega_i\rho$. At useful labels the row in this
component is
$$
                 (1,c\,\omega_i^{-j}\pi^j)
$$
with the **same** unramified unit $c$ in the first factor.
Choose $\pi_0$ to be $x$ or $x^{-1}$ of positive order at the
target place. Indeed the evaluated entry is then $\pi_0^j$ times an unramified
unit from $P(t)/Q(t)$ or its inverse, since the two degrees
are equal. The source coefficients of this unit identify with
the same unramified constant on the component. Only a fixed
finite set of primes is excluded for these coefficients and for
the prime divisors of the possible $j$.

Process all initial layers first. For every subsequent request
at a useful label use the common input $(-c\rho^j,1)^t$.
At every useful label this kills the first layer. After division
by its parameter the leading coefficient has valuation
$(j-1)/n$, by the difference of $j$-th powers and $p\nmid j$.
Multiply by the remaining required powers of all earlier parameters,
reducing each useful-label exponent by one, including at the
current label. Compared with the scalar test this saves
$$
                  (nf-1)/n-(j-1)/n=f-r
$$
on that request. Use the scalar test when this would be negative.
Neither the ordering nor the common input requires the orders or
the other marks to be equal.

Write $a_0$ for the mean order among useful labels and $b_0$
for the mean among the others, taking a missing mean to be zero.
By (9) the loss per label is at least
$$
       \tfrac14\operatorname{Var}(q)+(f-r)_+ f(a_0-1).
$$
This is at least
$$
          (\tfrac12-r)\big(fa_0-(1-f)b_0-1\big)_+.            \tag{10}
$$
For $f\ge1/2$ the second term suffices. For $f<1/2$ put
$w=fa_0-(1-f)b_0$. If $w>1$, then $0<w\le f(a_0-b_0)$, so
$\operatorname{Var}(q)\ge f(1-f)(a_0-b_0)^2\ge w^2$, and
$w^2/4\ge w-1$.

On multiplying (10) by the available log radical at least
$L-O(1+B)$, the coefficient $1/2-r$ dominates $B_m(u,r)$.
The negative gain $-B_m(u,r)$ on non-useful labels from (8)
is included in the signed mean in (10). More precisely (10)
can be weakened by omitting the positive part and replacing its
coefficient by $B_m(u,r)$. Its right side then averages over
all labels independently of how the components at different
primes group them, because $r,m$ and $B_m$ are constant within
each component. The resulting bound allows at most one copy
of $B_m(u,r)L$ per label on average. The loss from the discarded
primes is $O(N(1+B))$ by the signed mean. Using (2) and summing
the odd intervals now gives (7) for all independent marks and
orders as claimed.

## The first frequency range in every degree

With $u\le2$ only $m=1$ can help. Put $t_0=29/100$ and
$G(r)=G_1(r)$ for $0<r<1/2$, zero for $r\ge1/2$.
The first three layers of (4) including the initial layer give a
total normalized gain at most
$$
       G(r)+F(r),\qquad
       F(r)=G(t_0+(1-t_0)r)+G(t_0+r).
$$
Every later layer has cost at least $t_0(2-r)>1/2-r$.
We show for all $n\ge3$ that
$$
            f_n-\langle G+F\rangle>1/1500.                   \tag{11}
$$

For the first term use symmetry and Möbius inversion:
$$
 \langle G\rangle=-\log2-\frac1\phi\sum_{d\mid n}\mu(n/d)
                               \log(d!/d^d).
$$
In Stirling's formula write the remainder as $0<r_d<1/(12d)$.
Then
$$
 f_n-\langle G\rangle=\tfrac32\log2-1+
          \frac1\phi\sum_{d\mid n}\mu(n/d)r_d ,
$$
since $\sum_{d\mid n}\mu(n/d)\log d=\log P_n$.
For the second term, $F$ is convex, vanishes from $1/2$ onward
and $-F'(0)<7/4$. The trapezoidal rule gives
$$
 0\le\sum_{a=1}^d F(a/d)-d\int_0^1 F(s)\,ds+F(0)/2
          \le 7/(32d).
$$
Indeed on each cell $[b,c]$ the error before multiplication by $d$
integrates $F''(s)$ against $(s-b)(c-s)/2\le1/(8d^2)$.
The derivative is continuous at the two cutoffs. Apply Möbius
inversion and double for the half set of units. The endpoint
constant cancels. Using $\sum_{d\mid n}1/d\le n/\phi$ gives
$$
 f_n-\langle G+F\rangle\ge
 \tfrac32\log2-1-2\int_0^1 F(s)\,ds
       -\left(\tfrac1{12}+\tfrac7{16}\right)n/\phi^2.
$$
The first three terms together exceed $.0082$. In fact the integral
is $(1+1/(1-t_0))\int_{t_0}^{1/2}G(s)\,ds$ and twice the latter
integral is
$$
 (1-2t_0)(1-\log2)+t_0\log t_0-(1-t_0)\log(1-t_0).
$$
This proves (11) for $\phi^2\ge80n$. For $2048\le n<30030$,
$\phi/n\ge16/77$ by the product over at most five distinct primes.
For $n\ge30030$, $\phi\ge2(n/6)^{4/5}$ since
$p-1\ge p^{4/5}$ for $p\ge5$. Both ranges satisfy the criterion.

For the remaining 352 indices the [verifier](../checks/ray24/spectra_agent_mixed_limit.py)
multiplies $4v(1-v)$ at all three arguments $v<1/2$ for every
$j$. If the product is $P$, then $2\phi$ times the left side
of (11) is $\log(2^\phi P^2/P_n)$. The integer checks use
$\exp(1/750)<750/749$. This proves (11) and completes the comparison.
