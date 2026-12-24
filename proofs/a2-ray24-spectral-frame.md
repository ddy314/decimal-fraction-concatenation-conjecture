# A stability and contact test for the six forms

This note checks a proposed application of Wenxuan Chen,
[*Spectral height inequalities in arbitrary rank*, v1, §§2–3](https://hexagonmath.org/pdf/2612.02852v1#page=3).
The [posting](https://hexagonmath.org/2612.02852v1) records that the
work has not had human verification. The computations below compare
the two sides of its proposed inequality. They do not require its
truth. An inference *from* that inequality would be conditional.
The local contact convention also appears in
[OpenAI, *Absolute spectral height inequalities*, §6](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf).

Here are two obstacles to using the order surplus $19-18$ directly.

* With just the test line and the two finite flags, the required
  semistability is impossible for **every** mass on the line.
* A coordinate filtration restores semistability and cancels the
  quadratic part of the metric cost. For the explicit intervals
  below, adding the candidate still makes the spectral comparison
  weaker. This holds even with the actual extra local volumes from
  overlapping frequencies.

## Flags and masses

Use $K=\mathbb Q(s)$, $s^2=-31$, and the
[fixed coordinates](a2-ray24.md#a-fixed-list-with-height-zero-and-the-remaining-threshold)
$w$ of a hypothetical solution. Write $L=\log z>4600000$,
$\lambda=K w^t$ in row notation. Take
$$
 a=(1,2,3,3,4,5),\quad b=(0,4,2,3,6,4),\quad
 \beta=(0,2,3,4,4,6),\quad B=19/6.
$$
At each place over $p=2,5$ use the matching
[finite frame](a2-ray24-gap.md#1-three-matrices-and-a-precision-parameter)
$F_\pm$. The local flag has rows of $F_\pm^{-t}$ in order of
increasing $b_i$, with weights $(B-b_i)E\log p$. Thus the
coefficient of $w^t$ at that row is $(F_\pm w)_i$. At the two places
over each prime the signs are opposite, with local weights $1/2$.
The matrices and their inverses are unimodular.

We use Chen's mass (2.1). A slot at label $g$ is tested for stability
before applying $g$, with measure $du/(2u^2)$ per label. A layer of
subspace $H$ contributes $\dim(Z\cap H)$ against this measure on a
subspace $Z$. Finite flags use the sum of weights at the jumps of
$\dim(Z\cap H_i)$. Stability means that each mass is at most
$\dim Z$ times the mean mass per dimension of the whole space.

First add only layers of $\lambda$, of total mass $R$. The plane
spanned by the first two coordinates has finite mass $(2B-4)L$,
and does not contain $\lambda$. The line $\lambda$ has finite mass
$(B-6)L$, since the fifth component of each $F_\pm w$ is nonzero.
Thus
$$
        (2B-4)L\le R/3,\qquad R+(B-6)L\le R/6 .
$$
These require $R\ge7L$ and $R\le17L/5$ simultaneously.

## A stable completion

At both labels on $[1/(2L),1/L)$ put the coordinate filtration
with orders $\beta_i$ on $e_i$, so layer $j$ is spanned by the
$e_i$ with $\beta_i\ge j$. In addition put $q$ copies of $\lambda$
at the identity label on an interval $I\subset[1/2,2]$ of endpoint
ratio at most two. We allow $1\le q\le L/20$, and write
$R=q\int_I du/(2u^2)$. Endpoints are immaterial.

For a rank $d$ subspace let $m$ be the minimum $\beta$-weight of
a nonzero Plücker coordinate. Let $M_\pm$ be the maximum $b$-weight
of a nonzero coordinate in the two finite bases. The coordinate
filtration contributes $Lm$, by taking the pivots from the lower
weights first. With just the low intervals, the mass minus the
allowed mass equals
$$
                 L\big(m-(M_++M_-)/2\big).                   \tag{1}
$$
In fact the low intervals each have reciprocal length $L$.

For either sign the following upper triangular rows, in order,
give the finite flag at all strict weight jumps:
$$
 T_+=\begin{pmatrix}
 1&-1&0&0&0&0\\
 0&1&1&0&-1&0\\
 0&0&1&-1&-1&0\\
 0&0&0&1&0&0\\
 0&0&0&0&1&1\\
 0&0&0&0&0&1
 \end{pmatrix}.
$$
Obtain $T_-$ by negating columns 2 and 5 and then rows 2 and 5.
These bases preserve the descending coordinate filtration. Hence
$M_\pm\ge m$. Equality means that the subspace is a direct sum
of its parts in the distinct weight blocks of the corresponding
$T_\pm$. Indeed its wedge has only one weight, so its line is
invariant under scaling the blocks by $t^{\beta_i}$. The subspace
itself is then invariant, and interpolation gives each block
projection.

If the subspace contains $\lambda$ and equality holds for both
signs, it contains the first row of each $T_\pm$, since $w_1\ne0$.
Thus it contains $e_1,e_2$. The block projections of $e_2$ in
$T_+$ give $e_2+e_3-e_5$, $-e_3+e_4+e_5$, and $-e_4$.
Using $T_-$ as well gives $e_2-e_3-e_5$. These vectors give
$e_3,e_4,e_5$. Projecting $e_5$ in $T_+$ gives $e_6$ as well.
Consequently (1) is at most $-L/2$ on any proper subspace containing
$\lambda$. The extra line layers cost at most $5R/6<L/2$.
On other subspaces they only increase the allowance. Both the
baseline and the augmented system are semistable.

For the metric $\|e_i\|=z^{-a_i}$ with orthogonal coordinates,
the finite part of Chen's $\Phi$ is $14L^2+O(L)$.
In an initial wedge of $T_\pm$ the least $a$-weight is attained
on the initial columns, with coefficient one. Thus its height is
minus that sum of weights times $L$, up to a bounded term.
Now $\sum_i(\beta_i-B)a_i=14$. The low slots contribute exactly
$-14L^2$. The extra high slots contribute at least $3LR$, since
$$
 H(\lambda)-H(K^6)/6\ge3L .
$$
Indeed the last coordinate of $w$ exceeds $2639\cdot14880z^5$
in modulus, the common coordinate ideal costs at most
$\log(248\cdot14880)$ and $H(K^6)=-18L$.

## Extra gain at high frequencies

Use Chen's normalization $\sum n_v G_v\le\Phi+A^*/2$.
Compute the low layers first and normalize each added line by a
locally primitive representative. This accounts for the subtraction
$U_v$ in §3.1. Distinct high frequencies do not interact at the
same prime. Below, a contribution per layer is integrated against
$du/(2u^2)$ on $I$.

For clarity, on a component containing a high frequency $u$,
use this high frequency as index zero. A low frequency can occur
only at $u/p^l$ for a positive integer $l$, with
$$
                        Lu<p^l\le2Lu.                         \tag{2}
$$
There is at most one such power per prime. The local rules used below
are as follows. A pivot is the *minimum* valuation on the preceding
kernel, so any admissible column gives an upper bound. At layer
$h$ of the added line, multiply the chosen column by the $h$th
power of its own kernel generator. This kills the earlier high
layers and disappears in the division at layer $h$. At an unramified
prime only one of the two low labels can meet the high component,
and it does meet when (2) holds, since both labels are active.
Multiplication by its kernel generator costs $\log p$ at index
zero. These are the evaluation and contact rules of §3.1, or
(12.3) after passing to the unramified component. Other unramified
components are independent by the idempotent decomposition. At 31
the first coordinate alone kills every low layer.

* At 2 and 5 use the input column at row 1 of the finite flag.
  Its direction is $e_1^t$, which kills all low layers. The local
  shift gives $u B E\log p$ and the first coefficient costs at
  most $v_p(248^2)\log p$. Alternatively use row 5. Its direction
  is row 5 of $F_\pm$ transposed. A sixth power of the low kernel
  generator suffices, at cost at most $6\log p$.
  The coefficient before primitive normalization has order at
  most $6E$. Indeed
  $g_sg_{-s}=z^4(U^2-1984(744/5)^2)$ with $U=2639k+14880z$.
  The parenthesis has order zero at 2 and $-2$ at 5. The matched
  $g_s$ already has order at least $4E-4,4E-2$ respectively,
  so its opposite has orders 4 and 0 by subtraction.
  The fifth shift is $u(B-6)E\log p$.
  Use the better of the two bounds.
* At 31 use the first coordinate at cost at most $2\log31$.
  At all other primes outside 10 where (2) fails, an entry of
  the primitive row is a unit and the pivot is at most zero.
* At any remaining prime satisfying (2), use the first coordinate
  if $p\nmid k$. If $p\mid k$ the second coordinate is a unit
  by primitivity of $(k,X)$. It occurs in just two low layers.
  Thus the extra volume is at most $2\log p$. The extra scalar
  subtraction $6 C_v(\mu)$ is $B\log p$ per high layer here.
  This uses the mean low order $B$, irrespective of which entry
  is a unit.

Discard all other scalar and different subtractions, which can
only lower the gain. It follows that the extra gain per layer,
summed over the finite places, is at most
$$
 \min(Bu,6+(B-6)u)L+40
      -(B-2)\sum_{\substack{Lu<p^l\le2Lu\\p\notin\{2,5,31\}}}\log p .
                                                                    \tag{3}
$$

### An elementary prime estimate

For $x\ge2300000$ the sum in (3) with $Lu=x$ exceeds $.4x$.
Indeed let $n=\lfloor x\rfloor$ and
$\psi(t)=\sum_{p^l\le t}\log p$. In the central binomial
coefficient each prime power contributes at most once, and none
in $(2n/3,n]$ contributes. Hence the full sum over $(x,2x]$
is at least $n\log4-\log(2n+1)-\psi(2n/3)$.
For integers $m\ge2$,
$\psi(m)\le m\log2+\psi(\lceil m/2\rceil)$ by the middle
binomial coefficient. Iteration gives
$\psi(m)\le (2m+\lceil\log_2 m\rceil)\log2$.
The three excluded primes cost at most $\log310$. These estimates
give the claim, with the linear coefficient before the logarithmic
errors equal to $2\log2/3$.

Substituting this in (3) gives at most $2.7L+40$, since the two
affine bounds meet at $u=1$. In the archimedean form (2.5) take
one separate class for the high interval, leaving the baseline
unchanged, and the orders as envelopes. The cross terms with the
low intervals are nonnegative. The diagonal coefficient of the
high interval is at least $-2$ times its reciprocal length, since
$F(h)-F(l)-F(h-l)\ge0$ for $F(t)=t\log t$. Its centered squared
norm is $5q^2/6$. Thus the change of $A^*/2$ is at least $-2qR$.
In total the **right side minus the left side** increases by at least
$$
               (.3 L-40-2q) R>0 .
$$
The overlap loss is therefore material even when the two terms
of size $14L^2$ have cancelled. This test cannot give a contradiction
if the baseline inequality holds. This comparison concerns the
specified coordinate completion and interval family. Other filtrations
and coefficient spaces remain possible.

The [exact checks](../checks/ray24/spectral_frame.py) verify the
flags, projections, norm identity and numerical margins.
