# The tensor comparison in all bidegrees

The [rank-four calculation](a2-ray24-spectra-both.md) has a
generalization. The organizing index for a request is its jet index
plus the number of complementary coordinates in its tensor row.
The matrix on each such level is a tensor product of triangular
two-by-two matrices. Their off-diagonal terms involve just first
derivatives. In particular a shared prime does not automatically give
a single loss across all the factors.

Use the same two harmonic coordinates, weights, fixed Galois field,
compact frequency interval $I$ and deficit $\mathcal D$ as there.
The proof compares the terms of Chen (2.6) without assuming the
global inequality. Write $U_B,U_C$ for the two target spaces.

**Theorem.** For fixed positive $a,b$ use
$$
 V=\operatorname{Sym}^a U_B\otimes\operatorname{Sym}^b U_C,\quad
 r=(a+1)(b+1),\quad
 J=\frac r6\big(a(a+2)+b(b+2)\big).
$$
Use the induced finite filtrations, so the weights in the tensor
basis are $(a/2-i)w_{B,v}+(b/2-j)w_{C,v}$ for $0\le i\le a$,
$0\le j\le b$. Assume at least one of $k,J_0$ is squarefree. With arbitrary
bounded orders and arbitrary slot filtrations, all admissible
envelopes and classes, and all compatible Hermitian metrics,
$$
     \boxed{\displaystyle
        \mathcal D\ \ge\
             J L\left(\log 2-\int_I A(u)\frac{du}{u^2}\right)-o(L).}
                                                                    \tag{1}
$$
Here $A(u)=\max_{m\ge1\ {\rm odd}}(1-2|u-m|)_+$, and $L=\log z$.
These data are strictly stable for large $L$. The coefficient of
$L$ is positive and sharp if orders up to $a+b$ are allowed.

On Theorem 10.2 of the absolute spectral height preprint the
squarefreeness hypothesis can be removed altogether, as shown
in the final section. The squarefree case uses only the definitions
and local rules.

More generally take any fixed product of symmetric powers of
either coordinate, allowing repetitions. For powers $a_i$ replace
$r,J$ by $\prod_i(a_i+1)$ and $r\sum_i a_i(a_i+2)/6$. Then
(1) and the leading equality hold in the natural tensor metric,
also for metrics with log distortion $o(L)$. Repetitions can
introduce invariant summands, so strict stability is asserted only
in the two-factor theorem. All statements are asymptotic along
putative solutions, with no assertion of existence.

## Flag cost and stability

Take ordinary monomial bases in the symmetric powers. Use the
induced Euclidean metrics, so the norm of the $i$-th monomial
in an orthonormal pair is $\binom{a}{i}^{-1/2}$. An integral
unimodular pair induces an integral unimodular basis. At infinity
orthogonalizing a target pair gives lengths $\|t\|,1/\|t\|$
because its determinant has modulus one. On its $a$-th symmetric
power the log lengths are therefore
$$
              (a-2i)\log\|t\|-\tfrac12\log\binom ai .
$$
Indeed the change to the orthogonal basis is triangular with
respect to the weight filtration. Terms from the binomial factor
cancel in the weighted sum by symmetry. The contributions from
different tensor factors separate because each weight list has
sum zero. Since $\sum_{i=0}^a(a-2i)^2=(a+1)a(a+2)/3$, the
finite flags cost $J L\log 2+O(1)$ by (2) of the
[harmonic calculation](a2-ray24-spectra-both-harmonic.md).
The unweighted log volume of the standard ambient basis is bounded
and has bounded effect on the slots.

For two factors the Hermitian weight matrices are the images under
the differential of the representation of
$\mathrm{SL}_2\times\mathrm{SL}_2$ of the matrix pairs in the
[rank-four stability argument](a2-ray24-spectra-both.md#finite-flags-and-stability).
Their normalized sum is $O(1)$ before division by $L$. The same
three positive-mass patterns force an invariant subspace to be
invariant under both copies of $\mathfrak{sl}_2$, since the
differential preserves commutators. Their two diagonal generators
have one-dimensional joint weight spaces. The raising and lowering
operators connect every monomial to every other by paths of
nonzero coefficients. Thus the representation is irreducible.
The compactness and convexity proof there now gives strict
stability and allows arbitrary metrics in (1). For repetitions
the moment sum remains $O(1)$, so convexity at zero gives the
same lower bound up to $o(L)$ for the stated range of metrics.

## A tensor bound for the gaps

For a nonzero tensor define its log score to be the sum of
normalized minimum entry valuations after the prescribed finite
shifts minus the mean archimedean log norm. At a finite place
the maps on each two-dimensional space have determinant of
absolute value one. The coefficient field can be enlarged and
the transformations pulled back to every place. Estimates of
scores are unchanged up to $O(1)$ under fixed choices of integral
models and norms, also for exterior and symmetric powers.

We give an elementary fact used only in gaps. Suppose on each
two-dimensional factor, separately, **every** nonzero algebraic
vector has score at most $\epsilon$, where $\epsilon\ge0$.
Then on any fixed tensor product of symmetric powers of these
spaces the score is bounded by $O(1+\epsilon)$. This holds also
for exterior vectors embedded in tensor powers. Constants depend
only on the fixed degrees and dimensions.

Here is a proof to account for tensor vectors that do not split.
Group copies on which the same two-dimensional transformations
act. Within a group it suffices to treat a single symmetric power,
using determinant contractions and symmetrization. Explicitly,
for ordinary tensor powers, if not symmetric some difference under
an adjacent transposition is nonzero. Antisymmetrizing this pair
and identifying its exterior square with the scalar field removes
two copies by a bounded equivariant map. The symmetric case
identifies with a binary form. These operations and the inclusions
of symmetric or exterior tensors have fixed coefficients. It is
enough to bound from above the score of any one nonzero image
because its norms are bounded by the input norms times fixed local
constants of bounded total log cost.

Proceed by induction on the number of groups. For one group factor
a binary form into linear forms. Locally its norm is the product
of their norms up to bounded archimedean factors, by Gauss's
lemma at finite places and compactness at infinity. For the
induction step let $F\in\operatorname{Sym}^d U\otimes W$ and
regard it as a list of binary forms, where $W$ uses the other
groups.

If a linear form $v$ divides the entire list to maximal common
multiplicity $s>d/2$, write $F=v^s Q$. Pair every remaining
$U$-factor of $Q$ with $v$ by the determinant to obtain
$0\ne Z\in W$ over an algebraic extension. Nonvanishing follows
from maximality. Local multiplication by $v^s$ has norm bounded
below by a constant times $\|v\|^s$ on the transformed $Q$, as
in the one-group case. The contractions cost at most a constant
times $\|v\|^{d-s}$. Consequently the score of $F$ is at most
$(2s-d)$ times the score of $v$ plus the score of $Z$ and $O(1)$.

Otherwise a generic linear combination of the list has no root
of multiplicity greater than $d/2$. Indeed after removing the
common binary gcd, the generic combination is primitive and linear
in the independent coefficient variables, hence irreducible over
the polynomial ring. Its nonconstant binary part over the rational
function field is separable in characteristic zero and misses
the common roots. The scalar case after removal of the gcd is
immediate.

For a binary form $\prod_{i=1}^d v_i$ with no such high multiplicity,
some permutation $\pi$ satisfies $\prod_i\det(v_i,v_{\pi(i)})\ne0$.
Group the equal projective factors consecutively and rotate by
$\lfloor d/2\rfloor$. A power sum of these products over all
permutations is nonzero for some power $h\le d!$ by Newton's
identities. It is an $\mathrm{SL}_2$ invariant polynomial of
degree $2h$ in the binary form coefficients. Indeed it is symmetric
in the linear factors, of degree $2h$ in each. Pullback of the
degree-$2h$ coefficient polynomials to this space is an isomorphism,
by factorization and the common dimension $\binom{d+2h}{d}$.
Apply such an invariant to the generic combination. The result is
a nonzero tensor in $\operatorname{Sym}^{2h} W$, with norm bounded
above locally by a fixed constant times the corresponding power
of the norm of $F$. It transforms by the remaining groups only.
Embedding into a tensor power of $W$ proves the assertion by
induction.

Apply this fact to the [gap estimate](a2-ray24-spectra-both-harmonic.md#the-gaps-by-interpolation)
with $\epsilon=o(L)$ uniformly. Every isolated first layer,
including an arbitrary subspace measured by its Plücker vector,
has score at most $o(L)$ there. The bound by a sum of isolated
first layers follows by multiplying columns by the corresponding
powers of the parameter, with the bounded overlap errors in the
rank-four proof. Thus it remains to consider an odd band.

## A grading on the requests

We give the argument for a list of factors of degrees $a_i$.
At a fixed label use the evaluated filtration. In each factor
choose a global determinant-one pair $x_i,x_i'$ with $x_i$
representing the distinguished point $P_m(B)$ or $P_m(C)$ on the
current band. In the tensor basis write $E_d$ for the span of
monomials with a total of $d$ copies of the companions $x_i'$,
and $V_{\le d}=\bigoplus_{j\le d} E_j$. Put $D=\sum_i a_i$.
Use zero-based layer indices $j\ge0$. Choose rows simultaneously
adapted to the nested requested subspaces $W_j$ and to $V_{\le d}$
by lifting bases of their successive intersections. For each
$j,d$ let
$$
       W_{j,d}=\operatorname{im}(W_j\cap V_{\le d}\longrightarrow E_d).
$$
These are the top components of the chosen rows of degree $d$
at layer $j$. The rows themselves can have components of smaller
degree. Group requests by $k=j+d$, and put
$$
       Z_k=\bigoplus_{d\le\min(k,D)}W_{k-d,d}.
$$

At a finite place work first on the isolated slot. Normalize each
shifted $x_i$ by a pivot of least valuation with evaluation $t_i$.
Use an integral lift of its remaining normalized entry in forming
the input basis, as in [the two-factor derivative calculation](a2-ray24-spectra-both.md#what-the-next-layer-costs).
In this basis the evaluated normalized row is $(1,0)$, the first
derivative in the second coordinate is $d_i$, and the second
coordinate of the shifted companion at evaluation is $t_i^{-1}$.
Choose the signs of the basis to have determinant one. At ramified
places the same construction uses the component parameter of the
slot, an integral lift through its evaluation, and division in the
thickening after inverting the prime. We do not need any estimate
on $d_i$ at these places.

For a column of degree $d'\le k$ multiply its input by
$\xi^{k-d'}$. Here $\xi$ denotes the slot parameter. A row of
degree $d$ in that column has order at least $(d'-d)_+$,
since each extra complementary entry comes from a positive-order
term in a distinguished factor. Hence the test column kills all
requests of smaller index $k$. On requests of index $k$ the
matrix of leading entries is exactly the restriction to $Z_k$
of the representation of the local maps
$$
             M_i=\begin{pmatrix}t_i&t_i d_i\\0&t_i^{-1}\end{pmatrix}
                                                                    \tag{2}
$$
followed by projection onto $V_{\le k}$. Indeed, to go from $d$
to $d'\ge d$ in order $d'-d$, every original companion must retain
its second coordinate and each added one must come from a first
derivative. Lower row components cannot contribute. The binomial
coefficients are exactly those in the symmetric powers of (2).
The diagonal blocks are invertible on $E_d$, so this matrix
has full row rank. All test columns are integral. Its least
maximal-minor valuation therefore bounds the joint pivot sum
**above**, by the image determinant rule. Processing in increasing
$k$ respects the required order of each row.

At infinity use the diagonal matrices with entries
$\|x_i\|,\|x_i\|^{-1}$ in place of (2). The log exterior norm
of the chosen rows at a fixed layer is at least the sum of the
log exterior norms of its top graded parts up to $O(1)$.
In fact orthogonalization sends a companion to a multiple of the
first coordinate plus a second component of length $\|x_i\|^{-1}$.
The top total degree in the exterior product therefore gives
the stated bound by orthogonal projection. This justifies adding
the archimedean terms to the same groups $k$. At the finite places
we are using unsaturated rows, so the corrections to the exterior
heights cancel as in Chen (2.3)–(2.4).

## A bound for each full graded subspace

Keep the maps (2) at finite places, with the diagonal maps just
specified at infinity. In each factor the first axis has score
$$
       A(u)L-\sum_v n_v\max(0,-\nu_v(d_i))+O(1)
                            \le o(L)                         \tag{3}
$$
by the separate contributions in (9) of the rank-four calculation.
Indeed, if $J_0$ is squarefree, its axis contacts alone supply
$(1-|u-m|)L-O(1)$ in derivative depths. If $k$ is squarefree,
its sign contacts alone supply $(1-2|u-m|)L-o(L)$, allowing
overlaps with $816z^2-31$. The second axis has score
$-A(u)L+O(1)$. In particular both are bounded above by $o(L)$,
uniformly in the band. The diagonal score before the derivative
of the first axis is $A(u)L+O(1)$.

**Claim.** Every graded subspace $Z=\bigoplus Z_d$, $Z_d\subset E_d$,
has score at most $o(L)$ under these full maps. This assertion
does not require independence of the $d_i$ at any prime.

Take its exterior vector $w$ in the monomial basis. The diagonal
tori on the two-dimensional factors give integer weights
$\gamma=(\gamma_i)$, with each coordinate the number of first
entries minus the number of second entries in the wedge monomial.
All weights in $w$ have the same total $\sum_i\gamma_i$ because
the subspace is graded. Choose $\beta$ nearest zero in their
convex hull. Thus $\beta\cdot\gamma\ge\|\beta\|^2$ throughout
the support, with equality on a face having $\beta$ as a convex
combination of its weights.

At each finite place, for $\beta_i>0$, use an integral unimodular
change of output coordinates sending the image of the first axis
to the first axis. The resulting matrix in row convention is lower
triangular. For $\beta_i<0$ keep (2), already preserving the
second axis. For $\beta_i=0$ also keep (2). Every nondiagonal
transition for a nonzero $\beta_i$ now strictly **increases**
the dot product with $\beta$. On the minimum face the remaining
nondiagonal transitions all strictly decrease the total weight.
Thus each original nonzero coefficient of $w$ on the face persists
multiplied just by the diagonal entries with its weight exponents.
One can take the changes of coordinates with determinant one,
and the diagonal entry on the preserved axis has its full image
norm. At infinity everything is diagonal already.

Use each of these coefficients as a lower bound for local norms,
then sum over places, cancelling the coefficient by the product
formula. Average the resulting score bounds by a convex combination
giving $\beta$. The result is at most the sum over $\beta_i>0$
of $\beta_i$ times the first-axis score, plus the sum over
$\beta_i<0$ of $|\beta_i|$ times the second-axis score, up to
$O(1)$ from the fixed norms. When $\beta_i=0$ its diagonal
contribution cancels. The weights are bounded in the fixed
representation. This proves the claim.

## Completion and the sharp constant

For $k<D$ append all monomials of degrees greater than $k$ to
$Z_k$. This is a full graded subspace in the sense of the claim.
The appended rows form a triangular block under (2), with no
entries in degrees $\le k$. Therefore its score is the projected
score of $Z_k$ plus the diagonal scores of the appended rows,
up to a fixed archimedean constant. For $k\ge D$ there is no
projection and the claim applies directly. The sum of all diagonal
scores is zero using determinant-one matrices. Each individual
monomial of degree $d$ has diagonal score
$(D-2d) A(u)L+O(1)$. The gain after slot heights is bounded above by
$$
 \begin{aligned}
  \sum_{k=0}^{D-1}\sum_{d\le k}\dim(E_d)(D-2d) A(u)L+o(L)
    &= A(u)L\sum_d (D-d)(D-2d)\dim(E_d)+o(L)\\
    &= J A(u)L+o(L).                                         \tag{4}
 \end{aligned}
$$
The last identity follows by taking $d$ as the sum of independent
uniform integers from $0$ through $a_i$, of total variance
$\sum_i a_i(a_i+2)/12$. The bounded contact errors, lower bound
on the archimedean form and integration are as in the
[rank-four summation](a2-ray24-spectra-both.md#summing-the-layers).
This proves (1).

For sharpness use order $D-d$ on the monomials of degree $d$ in
the chosen global bases in the bands, and no orders in the gaps.
Use the corresponding pullbacks at all labels. For every
$0\le k<D$ the projected leading matrix now includes **all** rows
of $V_{\le k}$ and is square triangular by degree. Its determinant
computes the isolated pivot sum exactly. To see surjectivity onto
the stated image, induct on $k$. Vanishing of all smaller readings
forces input coordinates of degree $d'$ to be divisible by
$\xi^{(k-d')_+}$ since the preceding leading matrices are invertible
over the fraction field of the evaluation ring. The evaluation
kernel is generated by $\xi$, so these are exactly the inputs
used in the calculation. Other slots can only increase the minima.
With fixed pieces the archimedean and finite corrections are bounded.
This proves equality in the leading term, with error $O_I(1)$
in the natural metric for each fixed representation.

The [exact checks](../checks/ray24/spectra_agent_both_powers.py)
test the leading matrices including their binomial factors and
the weight sum in (4). The argument above applies to every fixed
degree, without a numerical cutoff on the bidegree.

## Conditional reduction to one factor

This section alone assumes Theorem 10.2 of
[*Absolute spectral height inequalities on the projective line*](https://raw.githubusercontent.com/openai/math/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf).
We show that its one-factor tests force (3) for arbitrary
multiplicities. This explains why passing to all symmetric powers
together cannot amplify the leading term here.

For either harmonic coordinate let $D_m(u)$ be the sum of the
derivative depths in (3) outside a fixed finite set of primes
including the ramified and bad reduction primes for that band.
When the weight is zero the row can be normalized integrally,
giving zero depth. Otherwise write the weight as $e_0\log p$.
The computation of (8) in the rank-four proof, retaining the
order of $m e_0$, gives
$$
 D_m(u)=\sum_v n_v\big(1-v_p(m e_0)-|u-m|e_0\big)_+\log p
$$
over the retained positive-weight places. Thus $D_m/L$ is
uniformly Lipschitz, by the sum of the weights.

At one slot the first isolated layer of the distinguished line
scores $A(u)L+O(1)$. A second layer of the same line contributes
$A(u)L-D_m(u)+O(1)$ after the height term. Indeed for a normalized
row $(1,\psi)$ the first kernel is generated by the parameter
times the first column and $(-\widehat\psi,1)^t$. The second
image is the sum of the integral ring and the principal ideal
of the discrepancy derivative. At an excluded prime use the
full coefficient field. The relative entry has valuation $e'\log p$
for some nonnegative rational $e'$. Writing it as
$p^{\lfloor e'\rfloor}$ times an integral coefficient and expanding the
integer power modulo the square of the parameter shows a loss
of at most $2\log p$ from the least shifted entry valuation.
For clarity, terms modulo the square retain at least
$(\lfloor e'\rfloor-1)_+$ brackets for $p$ since $p-[p]$
is divisible by the parameter. The other entry has an exact
bracket shift. Both entries thus share a bracket factor with
valuation at most $2\log p$ below the isolated first minimum.
Division on the first kernel preserves this factor since its
evaluation is nonzero. This proves the needed lower bound even
at ramified primes.

If $A(u)L-D_m(u)$ exceeds $\epsilon L$ along a sequence at
frequencies in a fixed band, pass to a subsequence and use
Lipschitz continuity to obtain a fixed subinterval of that band
with excess at least $\epsilon L/2$. Use this second layer there
only. Use the first layer on every odd band up to a fixed index,
always with the corresponding distinguished point, and take
all labels with the same evaluated marks. The targets are rational.
Each carries mass $L+O(1)$ out of $4L+O(1)$ and the total
slot mass is bounded, so stability holds. One may take the orders
as envelopes, one class per piece and label, and the Euclidean
metric. The archimedean and scalar corrections are bounded for
each such fixed test, since overlap is confined to finitely many
primes and imposing extra slots only increases the isolated pivots.
The flag cost for one factor is $L\log2+O(1)$.

By (6) of the harmonic calculation choose the last band so that
the missing first-layer integral is less than half the extra
normalized gain on the chosen subinterval. This contradicts
Theorem 10.2. Thus (3) follows conditionally with no restriction
on the multiplicities. All other steps of (1), including the
strict stability proof for the two-factor representation, are
unchanged.
