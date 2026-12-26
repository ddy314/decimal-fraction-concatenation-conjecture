# Both sets of primes in a tensor test

Write $L=\log z$. We give a sharp leading-term calculation for a
rank-four comparison with positive weights at **both** $k$ and $J_0$.
It includes the case of simultaneous squarefreeness with arbitrarily
large prime factors. The [graded version in every bidegree](a2-ray24-spectra-both-powers.md)
needs only one of these two squarefreeness assumptions.
There is no coprimality assumption on
$816z^2-31$ relative to these two integers.

The main issue is the second layer. A plane through the tested point
can contain a common tangent to the two marked lines. This can
remove a loss at one transition. The next transition has the
opposite sign on one of the two derivatives. The two cancellations
are incompatible at an odd prime, unless one direction has become
small. The plane's first-layer height pays precisely for that
possibility.

We use the definitions of §§2–3 of Wenxuan Chen,
[*Spectral height inequalities in arbitrary rank*](https://hexagonmath.org/pdf/2612.02852v1#page=3),
including the arithmetic jet rules of
[*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf),
§6. This is a comparison of the terms, independent of the proposed
global inequality.

## The test and its limit

Use the [two harmonic coordinates](a2-ray24-spectra-both-harmonic.md)
$B,C$, their nearest rational targets in $\{0,\infty,1,-1\}$ and
their full contact weights $w_{B,v},w_{C,v}$. On each of two
two-dimensional row spaces use the target line with weights
$w/2,-w/2$. On the tensor product $V=U_1\otimes U_2$ take the
tensor filtration, adding weights and refining ties arbitrarily.
In particular a coordinate with zero weight needs no preferred
target. Work over any fixed totally imaginary Galois field $E$
containing $K=\mathbb Q(i,\sqrt{-31},\sqrt{51})$. Write $e=[E:\mathbb Q]$.

Use the deficit of Chen (2.6) divided by $e$,
$$
                  \mathcal D=\Phi+A^{*,b}/e-\sum_v n_v G_v .
$$
A negative value on semistable data would give a contradiction
on the proposed inequality. Let $I$ be a fixed compact interval
inside $(0,\infty)$, and put
$$
        A(u)=\max_{m\ge1\ {\rm odd}}(1-2|u-m|)_+,\qquad
        c(I)=4\left(\log 2-\int_I A(u)\frac{du}{u^2}\right)>0 .
$$

**Theorem.** Assume the [integer conditions](a2-ray24.md#joint-count)
and squarefree $k,J_0$. For arbitrary slot filtrations over $E$ of
uniformly bounded orders supported in $I$,
$$
                       \mathcal D\ge c(I)L-o(L).              \tag{1}
$$
The estimates are uniform in the number of pieces, the independent
choices at different labels, all permitted envelopes and classes,
and the compatible Hermitian metrics. For sufficiently large $L$
these data are strictly stable. There are slot filtrations with
$\mathcal D=c(I)L+O_I(1)$ in the Euclidean metric.

All asymptotic statements are along putative solutions. They do
not assert existence. In particular this construction cannot
exclude the first solution. The theorem allows arbitrary planes
and hyperplanes as well as lines. It concerns the specified tensor
filtration at the finite places. Other weights, a growing field or
a growing frequency range are outside (1).

## Finite flags and stability

Use the standard Euclidean metric first. Each target has a primitive
integer vector $t_\alpha$ chosen from
$(1,0),(0,1),(1,1),(1,-1)$. Complete it to a unimodular pair.
The tensor basis gives primitive integral wedges at every jump.
Orthogonalization in decreasing weight gives just the tensor
products of the two separate orthogonalizations. Thus the flag
cost is
$$
 \sum_v n_v S_v=
   2\sum_{T=B,C}\sum_v n_v w_{T,v}\log\|t_{\alpha_{T,v}}\|
                      =4L\log 2+O(1)                         \tag{2}
$$
by (2) of the harmonic calculation. Denote by $M_v$ the Hermitian
matrix with these weights on the orthogonalized basis. With
$Z=\operatorname{diag}(1,-1)$ and $R$ the matrix interchanging
the two coordinates,
$$
 M_v=\tfrac12(w_{B,v}D_B\otimes1+w_{C,v}1\otimes D_C),
 \qquad D_B,D_C\in\{Z,-Z,R,-R\}.
$$
The sum of $n_v M_v$ is $O(1)$, since each pair of opposite
directions has equal mass up to $O(1)$.

We check a strict margin of order $L$. In any subsequential limit
of the finite masses divided by $L$, every proper nonzero subspace
has strictly negative centered mass. Indeed its intersection
dimension with each prefix is at most the trace of its orthogonal
projection against the projection onto the prefix. Equality forces
the projections to commute, by the principal angles or by summing
squared projected lengths on an orthonormal basis. Thus equality
in the total requires invariance under every limiting weighted flag
matrix of positive mass. For varying ratios of the two weights one
can split each flag into its jumps, of which there are only finitely
many possible projectors. A jump with positive limiting mass must
commute with the subspace projection.

Here are three matrices forced by these jumps, up to common nonzero
scalars on each matrix.

* At 2 and 5 the two orders have the same sign and magnitude
  $E_{10}\log p+O(1)$ for $z=10^{E_{10}}$, by (1) of the
  harmonic calculation. We obtain $Z\otimes1+1\otimes Z$.
* At the primes of $k$ the two signs agree. Both weights are
  at least $\nu_v(k)$ up to bounded errors at fixed places.
  Sum the matrices there with signs chosen to make both terms
  positive multiples of $R$ in their factors, and divide by $L$.
  Passing to a subsequence gives $a(R\otimes1)+b(1\otimes R)$
  with $a,b>0$.
* At primes of $J_0$ where $B$ has nonzero order, it has axis
  contact of total weight $L+O(1)$. The coordinate $C$ there can
  only have large contact with a sign. The sum with the first
  direction oriented as $Z$, divided by $L$, gives after a
  subsequence $Z\otimes1+d(1\otimes R)$ up to a scalar, for
  some real $d$.

These signed sums are allowed since any jump with vanishing
normalized mass contributes zero in the limit. This stability
argument works even without squarefreeness. To see that exceptional
fixed primes do not interfere when multiplicities grow, pass to a
subsequence on which each such multiplicity is bounded or tends
to infinity. For large $\nu_v(k)$ away from 10 the formula for
$X^2$ gives $X=\pm icz^2$ up to valuation at least
$\nu_v(k)-O_v(1)$. Both denominators in $B,C$ have bounded order
and the two signs agree. For large $\nu_v(J_0)$ the orders of
$BC,B/C$ have absolute value $\nu_v(J_0)+O_v(1)$ by the harmonic
calculation. Precisely one of $B,C$ therefore has large absolute
order, and the two choices have equal mass by conjugation.
At bounded exceptional multiplicities omit the place from the
corresponding signed sum. This loses only a bounded part of
$\log k$ or $\log J_0$.

Taking the double commutator of the third matrix with the first
recovers $4d(1\otimes R)$. Subtraction gives $Z\otimes1$.
The second matrix now separates by the same calculation. We
obtain $Z,R$ on each factor, so the generated algebra is the full
matrix algebra. This excludes a common invariant subspace. Compactness
of the Grassmannians and upper semicontinuity of intersection
dimensions give a uniform negative margin $-\eta L$ for some
$\eta>0$. The bounded order mass preserves strict stability.

The Euclidean flag cost in (2) also gives a lower bound up to $O(1)$
for arbitrary metrics after including the distortion of the slot
heights. Here are details. Normalize the determinant to one and
write an embedding metric as the norm after applying $\exp(tD)$
for $D$ Hermitian traceless of operator norm one, $t\ge0$.
The flag cost as a function of $t$ is convex by expansion in exterior
eigenvectors. Its derivative at zero is $O(1)$ from the matrix sum
above. For limiting normalized masses the slope at infinity is
strictly positive. Indeed, order the eigenvalues from least to
greatest. The highest nonzero exterior weight of a prefix uses
the successive jumps of its intersection with the increasing
eigenspaces. Summing by parts gives minus the centered masses of
these eigenspaces times the consecutive eigenvalue gaps. Their
sum is bounded below by the strict margin times the spectral
range. This slope bound holds at some fixed finite $t$ with a
smaller positive constant, uniformly by compactness of the
limiting masses and of $D$, continuity at finite $t$ and monotonicity
of the derivative. The slot heights can decrease by only $O(t)$
per embedding before averaging, since the order mass is bounded.
This proves the stated lower bound and permits Euclidean metrics
in the rest of the proof.

## First layers

Fix a label and a frequency $u$, and work with the evaluated
subspaces $W_j=gV_{(g,u),j}$. Heights in the Euclidean metric
are invariant under $g$. For a single row subspace $W$ let
$\Pi(W)$ be its isolated first-layer volume after the frequency
transfer, summed over places, minus its height. In particular
one can use any global basis. Sum the minimum valuations of its
shifted maximal minors at finite places and subtract the log
exterior norm averaged at infinity. This follows by cancellation
of the primitive corrections in (2.3)–(2.4) and (3.2).
At a single frequency, higher layers have upper bound given by
the same first-layer expressions, since input columns multiplied
by the appropriate power of the parameter kill all earlier layers.

For a line on one factor the score is exactly $\mathcal L_u$ in
the [harmonic height bound](a2-ray24-spectra-both-harmonic.md#the-harmonic-height-bound)
up to the bounded metric adjustment at infinity. The dual test is
the same via the determinant form, since a determinant-one
two-dimensional shifted lattice identifies with its dual.

Outside the open odd bands, $\Pi(W)\le o(L)$ for every $W$.
In a band put $x=P_m(B)$, $y=P_m(C)$, represented by nonzero
rows, and set
$$
             \ell=x\otimes y,\qquad
             T=U_1\otimes y+x\otimes U_2 .
$$
Then $\Pi(W)\le O(1)$ unless
$$
                   \ell\subseteq W\subseteq T .              \tag{3}
$$
Here and below $\ell$ also denotes the line it spans. Under (3)
the upper bound is $2A(u)L+O(1)$.

For a line, view its vector as a $2$ by $2$ matrix. If invertible,
the product formula for its determinant gives score at most $O(1)$,
since the two local transformations have determinant one. Otherwise
the score is the sum for the two factors. In the band this sum can
be positive to leading order only if both factors are the distinguished
ones, by the opposite bound for every other point. For a hyperplane
apply the same proof to the dual, using the tensor product of the
two determinant forms. The annihilator of $\ell$ under this pairing
is $T$.

For a plane use the two components of its bivector in
$$
 (\operatorname{Sym}^2 U_1\otimes\det U_2)
       \oplus(\det U_1\otimes\operatorname{Sym}^2 U_2).
$$
Either nonzero component gives an upper bound for the score,
up to bounded constants. The decomposition commutes with the
local transformations and has fixed coefficients. A component
with nonzero discriminant gives upper bound $O(1)$ by the product
formula. A square gives twice the score of its line, since scalar
factors cancel. Thus in the band the only possible nonzero
components of a profitable plane are multiples of $x^2,y^2$.
Completing $x,y$ to determinant-one bases $x,x'$ and $y,y'$,
these are precisely the bivectors of planes
$$
        W=\langle\ell,\ \alpha x'\otimes y+\beta x\otimes y'\rangle ,
                    \qquad(\alpha,\beta)\ne(0,0).             \tag{4}
$$
In particular the positive layers occur in one consecutive block
of the nested filtration. Their only possible dimensions, in order,
are three, two and one, with one fixed plane if present.

We need the amount discarded by taking just one square component.
At a place write $h_x,h_y$ for the least entry valuations after
the shifts of $x,y$. In their separately normalized bases the
middle row of (4), modulo the first, has coefficients with valuations
$$
       a'=\nu_v(\alpha)+h_y-h_x,\qquad
       b'=\nu_v(\beta)+h_x-h_y .
$$
Indeed each companion contributes the inverse scaling, by the
determinant. Put $\rho_b=b'-\min(a',b')$ when $\beta\ne0$.
The minimum minor valuation is $h_x+h_y+\min(a',b')$. Using the
$x^2$ component at infinity and cancelling $\beta$ gives
$$
                \Pi(W)\le 2A(u)L-\sum_v n_v\rho_b+O(1).
                                                                    \tag{5}
$$
There is a symmetric version for $\alpha\ne0$.

## What the next layer costs

At a prime unramified in $E$ with no two support frequencies
in ratio $p$, the components separate and the local ring at the
slot is the Witt ring of §6.2 of the absolute spectral manuscript.
Transport the evaluation to $\theta$ and put
$\xi=p-[p]$ with $\theta([p])=p$. Work in units of $\log p$
in this section only. We use shifts in the value group first,
then continuity. Throughout, all shifted expressions before
evaluation can be computed in the thickening after inverting $p$,
while the input columns must remain integral.

For the useful block (3) use coordinate symbols
$e_{00},e_{10},e_{01},e_{11}$ with $e_{00}$ the normalized
shifted tensor row. In either factor divide by a shifted entry
of minimum valuation, and choose the other coordinate axis as
companion, giving determinant one up to sign. The normalized row
is $(1,\psi)$ up to permutation, with $\theta(\psi)$ integral.
Choose an integral lift of $\theta(\psi)$ and write
$$
          d_x=\theta\left((\psi-\widehat\psi)/\xi\right)
                       \pmod{\mathcal O_{\mathbb C_p}},
$$
and similarly $d_y$. A different lift changes the value by an
integral element. Use $\partial(d)=\max(0,-\nu_v(d)/\log p)$
for the depth of a class, including depth zero for the zero class.
In these coordinates the plane is spanned by $e_{00}$ and
$a e_{10}+b e_{01}$, with $a,b$ integral at evaluation, at least
one a unit. In particular $\nu_v(b)=\rho_b$ when $\beta\ne0$.
In formulas for $d_x,d_y$ multiplication by $a,b$ uses their
evaluations.

For each pair of consecutive subspaces, the following amounts
can be subtracted from the sum of their isolated estimates.
Charge the subtraction to the later layer.
$$
 \begin{array}{c|c}
     \text{transition}&\text{saving at least}\\ \hline
     \ell\to\ell,\quad T\to T&
                    D=\max(\partial(d_x),\partial(d_y))\\
     W\to\ell&P=\partial(bd_x-ad_y)\\
     T\to W&Q=\partial(bd_x+ad_y)\\
     W\to W&P+Q .
 \end{array}                                                     \tag{6}
$$
The subtractions for different transitions hold simultaneously.

To verify the table, process requests layer by layer. Use an
integral change of input columns whose inverse has as rows the
tensor basis with $\psi$ replaced by its integral lift in each
factor. In these coordinates at order zero the four rows are
the coordinate vectors. At the next order $e_{00}$ has components
$d_x e_{10}+d_y e_{01}$, modulo integral entries, and $e_{10}$
and $e_{01}$ have last components $d_y$ and $d_x$ respectively.
The first-order change of the coefficients $a,b$ does not enter
that last component. To justify the output normalizations,
choose a basis refining the nested spaces and use triangular
changes in the thickening, replacing a row only by combinations
of rows of at least its order, with invertible diagonal evaluation.
Earlier vanishings are unchanged, and the determinant of the
change at each layer acts identically on the isolated and actual
volumes. In particular one can add a multiple of the line to
the plane row, and complete it by either middle coordinate with
unit complementary minor. The isolated image at every normalized
layer is the entire integral lattice of its output dimension.

At index $j\ge1$ inputs divisible by $\xi^j$ already supply this
integral lattice. In addition use $\xi^{j-1}$ times integral
lifts of columns annihilated at evaluation by the preceding space.
These kill all earlier requests and supply the indicated derivative
columns modulo the integral lattice. For $W\to\ell$ take the
middle column $(b,-a)^t$, and for $T\to W$ the last column.
For $W\to W$ use both, giving a triangular matrix with these two
diagonal entries modulo integral columns. When both depths are
positive its determinant gives their sum as a saving. When just
one is positive use the corresponding column and an integral
coordinate column. This proves (6) by the joint image determinant
rule. In particular, at odd primes,
$$
       P+Q\ \ge\ \partial(bd_x)\
          \ge\ \partial(d_x)-\rho_b/\log p
                              \qquad(\beta\ne0).               \tag{7}
$$
The first inequality uses the sum of the two arguments of
$\partial$ and the fact that 2 is a unit.

### Simple-prime derivative depths

At a good prime with $w_{B,v}=e_0\log p>0$, the shifted
$x$-row uses its target and a second coordinate of relative order
$m e_0$. Here $m$ is the odd band index. For fixed $I$ the maps
have good reduction with the stated exact order off finitely many
primes. Set $\delta=|u-m|<1/2$. If $p\nmid m e_0$, then
$$
                    \partial(d_x)=(1-\delta e_0)_+.           \tag{8}
$$
Indeed, after division by the chosen pivot the remaining entry
is a bracket of evaluated order $\delta e_0$, times an integral
unit, times $(1+\xi/[p])^{\pm m e_0}$. To obtain this expression
factor the relative coordinate as $p^{m e_0}$ times an unramified
unit, and use $p=[p]+\xi$. The unramified constants are integral
Witt coefficients. Brackets with the same valuation differ by
an integral unit, so the first factor times the unit gives an
integral lift. The linear term then gives (8), also at $u=m$.

We now sum over the large primes of $k,J_0$. We may discard any
fixed finite set, in particular the primes up to the support ratio.
Since both integers are squarefree these exclusions cost $O(1)$
in log radical. The $B$-axis contacts at $J_0$ have order one
and total mass $L+O(1)$ in units of $n_v\log p$. At $k$ the total
mass in the same units is $L+O(1)$, and
$$
       \sum_{v\mid k} n_v e_0\log p
                \le \log k+\tfrac12\log(816z^2-31)+O(1)
                \le 2L+O(1)
$$
on the retained primes, by (3) of the harmonic calculation.
The mass where $p\mid e_0$ is $o(L)$. Above any fixed cutoff
$M$ it is at most $(2L+O(1))/M$, and below the cutoff it is
bounded for fixed $M$. Consequently
$$
 \sum_{\text{retained }v} n_v\,\partial(d_x)\log p
      \ge ((1-\delta)+(1-2\delta))L-o(L)
      \ge 2A(u)L-o(L).                                       \tag{9}
$$
The same bound holds for $d_y$. The proof allows all common
prime factors of $S$ with either $k$ or $J_0$.

## Summing the layers

Let $n_3,n_2,n_1$ be the counts of $T,W,\ell$ in the block (3).
For $T$ and $\ell$ separately, (6) and (9) cover all but one
copy of the $2A(u)L$ bound when the count is positive.

For the plane choose $\beta\ne0$, exchanging the two factors if
necessary. Every occurrence of $P+Q$ in the table, summed over
places, together with the height saving in (5) from **one** copy
of $W$, supplies at least $2A(u)L-o(L)$ by (7) and (9).
There are $(n_2-1)_+$ such occurrences from repetitions. If all
three spaces occur, the two transitions $T\to W$ and $W\to\ell$
give one more, using the last available copy of (5). In all cases
at most two of the first-layer bounds remain. The total gain
after slot heights is therefore at most
$$
                         4 A(u)L+o(L) .                       \tag{10}
$$
The other layers cost at most $O(1)$ in the band by the first-layer
argument. In the gaps the whole gain is at most $o(L)$. All these
errors are uniform on $I$ for bounded orders.

For precision about passing to the global form, the upper bound
by isolated layers at the finitely many excluded primes has an
additional $O(1)$ after integration. Process whole slots successively
and multiply each test column by the kernel parameters of the
preceding slots to their orders. This adds at most a bounded
multiple of the scalar contacts. At the same frequency their sum
per label is bounded by the local different, and at distinct
frequencies there are boundedly many ratios since $I$ is fixed,
by (6.3) of the absolute spectral manuscript. All subtractions
in Chen (2.4) may be omitted in this upper bound. The frequency
factor transfers the integral to $du/u^2$ at the actual slot.
The normalized archimedean form is bounded below by $-O(1)$
independently of subdivision. Replace all pair terms by the
negative scalar kernel on each centered-order coordinate, which
can only lower (2.5) by Cauchy's inequality. Reflected terms have
bounded kernel on the compact reciprocal interval. For the rest
use the [square-difference identity](a2-ray24-spectra-pivots.md#the-large-order-estimate)
there. Its diagonal potential is bounded below and its other
term is nonnegative. This proves (1) from (2), (10) and the
integral of $A$.

## Equality in the leading term

On each odd band within $I$ use just the two layers $T,\ell$
in that order, i.e. orders $(2,1,1,0)$. Take their pullbacks by
$g^{-1}$ at every label. Use zero orders in the gaps, a common
bounded envelope and fixed pieces. Each first-layer score is
$2A(u)L+O(1)$ by the product and dual descriptions above.

There is no derivative loss for this pair. In the normalized
tensor basis used for (6), the first kernel has only its last
coordinate free at evaluation. The last entry of the line row
is a product of two discrepancies vanishing at evaluation.
Therefore its first derivative on that free coordinate vanishes.
The other three coordinates of an input in the kernel are divisible
by the slot parameter, so the normalized second image is exactly
integral, with a unit supplied by the parameter times a coordinate
column. This argument also works in each ramified component for
an isolated slot, using its parameter and integral lifts through
its evaluation. Other slots only increase the minima and the
scalar and different terms cost $O(1)$ as above. Thus (10) is
attained up to bounded error after integration. This proves the
claimed equality.

The [verifier](../checks/ray24/spectra_agent_both.py) checks the
coordinate and field identities, the tensor minors and derivative
signs, the algebra generating strict stability, the layer counts,
and the integral normalization. The uniform estimates and the
arbitrary-order argument for each fixed order bound are proved
above.
